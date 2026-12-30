#!/usr/bin/env python3
"""Personal Proxy: newline-framed stdio MCP, local read-only discovery."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from registry import RegistryError, load_registry, read_json, regular_path, search_cards

PROTOCOLS = {"2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"}
LATEST = "2025-11-25"
MAX_MESSAGE = 1024 * 1024


class RpcError(Exception):
    def __init__(self, code, message):
        self.code, self.message = code, message


def tool(name, description, properties, required=()):
    return {"name": name, "description": description,
            "inputSchema": {"type": "object", "properties": properties, "required": list(required), "additionalProperties": False},
            "annotations": {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False}}


TOOLS = [
    tool("find_skills", "按关键词、中文用途或类型查本地目录。宿主模型负责把自然语言任务拆成查询；本工具是确定性的关键词检索。", {"query": {"type": "string"}, "type": {"type": "string"}, "category": {"type": "string"}}),
    tool("get_skill", "读取一个已登记卡片及其本地说明，保留子动作和人工入口。", {"id": {"type": "string"}}, ["id"]),
    tool("list_stations", "查看已选工作站的入口、安装状态与本机验收条件。", {}),
    tool("workflow_template", "读取工作流模板；此工具不会执行任务。", {"id": {"type": "string"}}, ["id"]),
]


class Server:
    def __init__(self, root=ROOT):
        self.root = Path(root).resolve()
        self.initialized = False
        self.ready = False

    def catalogue(self):
        return load_registry(self.root / "catalogs/capabilities.json")

    def bounded_text(self, relative):
        regular_path(self.root / relative)
        path = (self.root / relative).resolve()
        if not path.is_relative_to(self.root) or not path.is_file() or path.stat().st_size > 2 * MAX_MESSAGE:
            raise RegistryError("Registered local document is unavailable")
        return path.read_text(encoding="utf-8-sig")

    def skill(self, identifier):
        for card in self.catalogue()["capabilities"]:
            if card["id"] == identifier:
                result = {"card": card}
                if card.get("path"):
                    result["instructions"] = self.bounded_text(card["path"])
                return result
        raise RegistryError("Unknown skill id")

    def call_tool(self, name, arguments):
        spec = next((item for item in TOOLS if item["name"] == name), None)
        if spec is None:
            raise RpcError(-32602, "Unknown tool")
        if not isinstance(arguments, dict):
            raise RpcError(-32602, "arguments must be an object")
        schema = spec["inputSchema"]
        if set(arguments) - set(schema["properties"]) or any(key not in arguments for key in schema["required"]):
            raise RpcError(-32602, "Invalid tool arguments")
        if any(not isinstance(value, str) for value in arguments.values()):
            raise RpcError(-32602, "Tool arguments must be strings")
        try:
            if name == "find_skills":
                result = search_cards(self.catalogue(), arguments.get("query", ""), arguments.get("type"), arguments.get("category"))
            elif name == "get_skill":
                result = self.skill(arguments["id"])
            elif name == "list_stations":
                result = read_json(self.root / "catalogs/stations.json")
            else:
                identifier = arguments["id"]
                from registry import IDENTIFIER
                if not IDENTIFIER.fullmatch(identifier):
                    raise RegistryError("Invalid workflow id")
                result = json.loads(self.bounded_text(f"workflows/{identifier}.json"))
                if not isinstance(result, dict) or result.get("id") != identifier or not isinstance(result.get("steps"), list):
                    raise RegistryError("Invalid workflow template")
            return {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False)}], "isError": False}
        except (RegistryError, OSError, ValueError, RecursionError):
            return {"content": [{"type": "text", "text": "Local resource unavailable or invalid; run workstation validate and inspect the selected id."}], "isError": True}

    def dispatch(self, method, params):
        if not isinstance(params, dict):
            raise RpcError(-32602, "params must be an object")
        if method == "initialize":
            version = params.get("protocolVersion")
            if self.initialized or not isinstance(version, str) or not isinstance(params.get("capabilities"), dict) or not isinstance(params.get("clientInfo"), dict):
                raise RpcError(-32602, "Invalid initialization")
            self.initialized = True
            return {"protocolVersion": version if version in PROTOCOLS else LATEST,
                    "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
                    "serverInfo": {"name": "personal-proxy", "version": "1.0.0"},
                    "instructions": "Find local Skills first. Read their instructions before acting. This server only reads the workstation catalogue; external actions use the host's authorized tools."}
        if method == "ping":
            return {}
        if not self.initialized:
            raise RpcError(-32002, "Initialize first")
        if method == "notifications/initialized":
            self.ready = True
            return None
        if method.startswith("notifications/"):
            return None
        if not self.ready:
            raise RpcError(-32002, "Send notifications/initialized first")
        if method == "tools/list":
            return {"tools": TOOLS}
        if method == "tools/call":
            return self.call_tool(params.get("name"), params.get("arguments", {}))
        if method == "resources/list":
            return {"resources": [{"uri": "pp://catalog", "name": "共享 Skills 目录", "mimeType": "application/json"}, {"uri": "pp://stations", "name": "工作站", "mimeType": "application/json"}]}
        if method == "resources/templates/list":
            return {"resourceTemplates": [{"uriTemplate": "pp://skill/{id}", "name": "本地 Skill", "mimeType": "application/json"}]}
        if method == "resources/read":
            uri = params.get("uri")
            if uri == "pp://catalog":
                value = self.catalogue()
            elif uri == "pp://stations":
                value = read_json(self.root / "catalogs/stations.json")
            elif isinstance(uri, str) and uri.startswith("pp://skill/"):
                value = self.skill(uri[len("pp://skill/"):])
            else:
                raise RpcError(-32602, "Unknown resource")
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(value, ensure_ascii=False)}]}
        if method == "prompts/list":
            return {"prompts": [{"name": f"{card['id']}.{action['id']}", "description": action["label"], "arguments": [{"name": "request", "description": "用户的原话", "required": False}]} for card in self.catalogue()["capabilities"] for action in card.get("actions", [])]}
        if method == "prompts/get":
            arguments = params.get("arguments", {})
            if not isinstance(arguments, dict) or any(not isinstance(v, str) for v in arguments.values()):
                raise RpcError(-32602, "Prompt arguments must be strings")
            for card in self.catalogue()["capabilities"]:
                for action in card.get("actions", []):
                    if params.get("name") == f"{card['id']}.{action['id']}":
                        content = action["prompt"]
                        if card.get("path"):
                            content += "\n\n技能说明：\n" + self.bounded_text(card["path"])
                        if arguments.get("request"):
                            content += "\n\n用户原话（保持原意）：\n" + arguments["request"]
                        return {"description": action["label"], "messages": [{"role": "user", "content": {"type": "text", "text": content}}]}
            raise RpcError(-32602, "Unknown prompt")
        raise RpcError(-32601, "Method not found")

    def handle(self, message):
        request_id = message.get("id") if isinstance(message, dict) else None
        try:
            if not isinstance(message, dict) or message.get("jsonrpc") != "2.0" or not isinstance(message.get("method"), str):
                raise RpcError(-32600, "Invalid request")
            if "id" in message and (isinstance(request_id, bool) or not isinstance(request_id, (str, int))):
                request_id = None
                raise RpcError(-32600, "Invalid id")
            if "id" not in message and not message["method"].startswith("notifications/"):
                return None
            if "id" in message and message["method"].startswith("notifications/"):
                raise RpcError(-32600, "Notifications must not carry an id")
            result = self.dispatch(message["method"], message.get("params", {}))
            if "id" not in message:
                return None
            return {"jsonrpc": "2.0", "id": request_id, "result": result}
        except RpcError as exc:
            error = {"code": exc.code, "message": exc.message}
        except (RegistryError, OSError, ValueError, TypeError, RecursionError):
            error = {"code": -32603, "message": "Local configuration unavailable; run workstation validate"}
        if isinstance(message, dict) and "id" not in message and message.get("jsonrpc") == "2.0" and isinstance(message.get("method"), str):
            return None
        return {"jsonrpc": "2.0", "id": request_id, "error": error}


def invalid_constant(_):
    raise ValueError("Non-JSON numeric constant")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    server = Server(args.root)
    while True:
        raw = sys.stdin.buffer.readline(MAX_MESSAGE + 1)
        if not raw:
            return 0
        if len(raw) > MAX_MESSAGE:
            print(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Message exceeds limit"}}), flush=True)
            return 2
        try:
            message = json.loads(raw.decode("utf-8"), parse_constant=invalid_constant)
        except (ValueError, RecursionError):
            result = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Invalid JSON"}}
        else:
            result = server.handle(message)
        if result is not None:
            print(json.dumps(result, ensure_ascii=False, allow_nan=False), flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
