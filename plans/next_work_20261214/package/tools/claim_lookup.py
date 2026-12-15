"""Locate current candidates through evidence and prior versions in the recorded demo.
This is a small known-data adapter, not a production semantic search engine.
Usage: python3 -B claim_lookup.py claim_versions.json QUERY_OR_EVIDENCE_KEY
"""
from argparse import ArgumentParser
from pathlib import Path
import hashlib
import json


def lookup(path, query):
    raw = path.read_bytes()
    data = json.loads(raw)
    versions = {row["id"]: row for row in data["claim_versions"]}
    if len(versions) != len(data["claim_versions"]):
        raise ValueError("Duplicate version IDs")
    referenced = {row["prior"] for row in versions.values() if row.get("prior")}
    if not referenced <= versions.keys():
        raise ValueError("A prior version is missing")
    # This frozen three-version demo has no withdrawn branches or explicit status.
    # A production adapter must respect the project's actual effective-version field.
    heads = sorted(set(versions) - referenced)
    evidence = [e["key"] for e in data["evidence"]
                if query == e["key"] or query in e["quote"]]
    matches = []
    for head in heads:
        chain, seen, node = [], set(), head
        while node:
            if node in seen:
                raise ValueError("Cycle in prior versions")
            seen.add(node)
            chain.append(node)
            node = versions[node].get("prior")
        routes = [{"matched_version": node,
                   "matched_evidence": sorted(set(evidence) & set(versions[node]["evidence"])),
                   "route_to_current": list(reversed(chain[:chain.index(node) + 1]))}
                  for node in chain if set(evidence) & set(versions[node]["evidence"])]
        literal = query in versions[head]["claim"]
        if literal or routes:
            matches.append({"current": head, "literal_in_current_statement": literal,
                            "routes": routes, "statement": versions[head]["claim"],
                            "consumer": versions[head].get("consumer")})
    return {"input_sha256": hashlib.sha256(raw).hexdigest(), "query": query,
            "matching_evidence": evidence, "candidate_current_versions": matches,
            "scope": "Known three-version example; candidate lookup only. Old evidence is not automatic support for a revised claim."}


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("query")
    args = p.parse_args()
    print(json.dumps(lookup(args.input, args.query), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
