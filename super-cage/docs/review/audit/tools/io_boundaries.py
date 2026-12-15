"""Extract I/O review candidates from immutable Git blobs; never claim coverage."""

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[5]
FAMILIES = {
    "file_mutation": {"write", "writeFile", "writeFileSync", "write_text", "write_bytes", "Write", "WriteFile", "WriteString", "OpenFile", "Create", "CreateTemp", "NamedTemporaryFile", "mkstemp", "dump", "rename", "Rename", "replace", "Replace", "unlink", "remove", "Remove", "RemoveAll", "rmtree", "copyfile", "copy2", "move"},
    "durability": {"fsync", "fdatasync", "Sync", "Flush", "flush", "commit", "Commit", "Begin", "BeginTx", "execute", "executemany"},
    "process_lifecycle": {"Command", "CommandContext", "Popen", "spawn", "exec", "execFile", "Start", "Wait", "Kill", "kill", "killpg", "terminate", "send_signal", "setsid"},
    "network": {"Dial", "DialContext", "DialTimeout", "Listen", "ListenPacket", "ListenUnix", "socket", "connect", "accept", "create_connection", "Serve", "ServeHTTP", "RoundTrip", "urlopen", "fetch", "shutdown", "CloseIdleConnections"},
    "ipc_serialization": {"Marshal", "Unmarshal", "Encode", "Decode", "ReadMessage", "WriteMessage", "ReadJSON", "WriteJSON", "SetReadLimit", "MaxBytesReader", "LimitReader", "loads", "dumps", "JSONEncoder", "JSONDecoder", "postMessage"},
    "authorization_state": {"Authorize", "Revoke", "Pause", "Resume", "Check", "Enable", "Disable", "Allow", "Deny"},
}
EXCLUDED = ("super-cage/third_party/", "super-cage/ui/vendor/", "super-cage/ui/dist/", "super-cage/docs/", "super-cage/tests/")
EXTENSIONS = {".py", ".go", ".js", ".mjs", ".jsx", ".ts", ".tsx", ".cs", ".ps1", ".sh", ".swift", ".c", ".m"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def source_blobs(ref):
    paths = git("ls-tree", "-r", "--name-only", "-z", ref, "--", "super-cage").decode().split("\0")
    selected, excluded = [], []
    for path in filter(None, paths):
        if Path(path).suffix not in EXTENSIONS:
            continue
        if path.startswith(EXCLUDED) or re.search(r"(?:_test\.go|[.-](?:test|tests|fixture)\.|/testdata/|/tests/)", path):
            excluded.append(path)
        else:
            selected.append(path)
    if any("\n" in p for p in selected):
        raise ValueError("newline in source path is unsupported")
    data = subprocess.check_output(["git", "cat-file", "--batch"], cwd=ROOT,
                                   input="".join(f"{ref}:{p}\n" for p in selected).encode())
    offset, blobs = 0, []
    for path in selected:
        end = data.index(b"\n", offset)
        _, kind, length = data[offset:end].split()
        if kind != b"blob":
            raise ValueError(f"missing source blob: {path}")
        length = int(length)
        blob = data[end + 1:end + 1 + length]
        offset = end + length + 2
        blobs.append((path, blob))
    return blobs, excluded


def mask_comments_and_strings(text):
    # Position-preserving lexical scan, deliberately not a language parser.
    # C#/JS template interpolation and shell expansion require manual review.
    pattern = r"//[^\n]*|/\*[\s\S]*?\*/|\#[^\n]*|`[^`]*`|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'"
    return re.sub(pattern, lambda m: re.sub(r"[^\n]", " ", m[0]), text)


def families(name):
    return [family for family, names in FAMILIES.items() if name in names]


def scan(path, text):
    functions, calls, limitations = [], [], []
    if path.endswith(".py"):
        try:
            tree = ast.parse(text, filename=path)
        except SyntaxError as error:
            return [], [], [f"Python parse failed: {error}"]

        class Visitor(ast.NodeVisitor):
            def __init__(self):
                self.scope = []

            def visit_ClassDef(self, node):
                self.scope.append(node.name)
                self.generic_visit(node)
                self.scope.pop()

            def visit_FunctionDef(self, node):
                self.scope.append(node.name)
                functions.append({"name": ".".join(self.scope), "line": node.lineno,
                                  "end_line": node.end_lineno,
                                  "signature": f"{node.name}({ast.unparse(node.args)})"})
                self.generic_visit(node)
                self.scope.pop()

            visit_AsyncFunctionDef = visit_FunctionDef

            def visit_Call(self, node):
                name = ast.unparse(node.func)
                calls.append({"line": node.lineno, "callee": name, "base_name": name.rsplit(".", 1)[-1],
                              "owner": ".".join(self.scope) or "<module>", "column": node.col_offset + 1})
                self.generic_visit(node)

        Visitor().visit(tree)
        method = "python_ast"
    else:
        masked = mask_comments_and_strings(text)
        if path.endswith(".go"):
            for match in re.finditer(r"(?m)^func\s+(?:\([^\n]*?\)\s*)?([A-Za-z_]\w*)\s*\(", masked):
                start = masked.find("{", match.end())
                if start < 0:
                    continue
                depth, end = 1, start + 1
                while end < len(masked) and depth:
                    depth += (masked[end] == "{") - (masked[end] == "}")
                    end += 1
                functions.append({"name": match[1], "line": text.count("\n", 0, match.start()) + 1,
                                  "end_line": text.count("\n", 0, end) + 1,
                                  "signature": " ".join(text[match.start():start].split())})
        # Match member calls only to avoid treating declarations as calls.
        for match in re.finditer(r"\b([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+)\s*\(", masked):
            line = text.count("\n", 0, match.start()) + 1
            owners = [f for f in functions if f["line"] <= line <= f["end_line"]]
            owner = min(owners, key=lambda f: f["end_line"] - f["line"])["name"] if owners else "<unresolved>"
            calls.append({"line": line, "callee": match[1], "base_name": match[1].rsplit(".", 1)[-1], "owner": owner})
        method = "lexical_candidate"
        limitations.append("Lexical scan: unresolved receivers, local function calls, interpolation, native APIs and embedded scripts need manual tracing.")
    for function in functions:
        function["extractor"] = method
    for call in calls:
        call["extractor"] = method
    return functions, calls, limitations


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD")
    args = parser.parse_args()
    ref = git("rev-parse", "--verify", "--end-of-options", f"{args.ref}^{{commit}}").decode().strip()
    blobs, excluded = source_blobs(ref)
    records, all_calls, source_records = [], [], []
    for path, blob in blobs:
        text = blob.decode("utf-8", errors="replace")
        functions, calls, limitations = scan(path, text)
        source_records.append({"file": path, "sha256": hashlib.sha256(blob).hexdigest(), "limitations": limitations})
        for call in calls:
            call["file"] = path
        all_calls.extend(calls)
        by_owner = {}
        for call in calls:
            kind = families(call["base_name"])
            if kind:
                by_owner.setdefault(call["owner"], []).append({**call, "families": kind})
        for owner, sites in by_owner.items():
            candidates = [f for f in functions if f["name"] == owner]
            records.append({"file": path, "owner": owner,
                            "declaration": candidates[0] if len(candidates) == 1 else None,
                            "sites": sites, "review_status": "UNVERIFIED", "coverage_credit": 0})
    # These are matching call names, NOT a resolved call graph.
    by_name = {}
    for call in all_calls:
        by_name.setdefault(call["base_name"], []).append({key: call[key] for key in ("file", "line", "owner", "callee", "extractor")})
    for record in records:
        record["caller_candidate_key"] = record["owner"].rsplit(".", 1)[-1]
    names = {record["caller_candidate_key"] for record in records}
    by_name = {name: calls for name, calls in by_name.items() if name in names}
    output = {"schema_version": 1, "revision": ref, "method": "Python AST + position-preserving lexical candidates",
              "claim": "Candidates only; no verified call graph, execution, completeness or acceptance credit.",
              "sources": source_records, "excluded_dependency_test_or_review_files": excluded,
              "callsite_candidates_by_name": by_name,
              "summary": {"source_files": len(blobs), "owners_with_boundary_candidates": len(records),
                          "sites": sum(len(r["sites"]) for r in records), "accepted": 0}, "boundaries": records}
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
