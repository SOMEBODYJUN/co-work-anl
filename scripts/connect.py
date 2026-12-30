#!/usr/bin/env python3
"""Generate a stdio MCP entry, preserving unrelated host configuration."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import subprocess
import sys
from registry import RegistryError, atomic_json, locked
ROOT = Path(__file__).resolve().parents[1]


def entry(python=None, root=ROOT):
    return {'command': str(Path(python or sys.executable).resolve()), 'args': [str((root / 'adapters/pp_mcp.py').resolve()), '--root', str(root.resolve())]}


def merge(config, server, apply=False):
    if config.is_symlink():
        raise RegistryError('Config must be a regular file')
    with locked(config):
        raw = config.read_text(encoding='utf-8-sig') if config.exists() else ''
        data = json.loads(raw) if raw.strip() else {}
        if not isinstance(data, dict) or not isinstance(data.get('mcpServers', {}), dict):
            raise RegistryError('Expected a JSON object with mcpServers')
        servers = data.setdefault('mcpServers', {})
        existing = servers.get('personal-proxy')
        if existing is not None and existing != server:
            raise RegistryError('personal-proxy already has a different entry; inspect it before replacing')
        servers['personal-proxy'] = server
        if apply:
            atomic_json(config, data)
        return {'status': 'written' if apply else 'planned', 'config': str(config), 'server_names': sorted(servers), 'entry': server}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--host', choices=['antigravity','hermes','generic'], default='generic')
    p.add_argument('--config', type=Path)
    p.add_argument('--python', type=Path)
    p.add_argument('--apply', action='store_true')
    args = p.parse_args(argv)
    server = entry(args.python)
    try:
        if args.host == 'hermes':
            if args.config:
                raise RegistryError('Hermes uses its own YAML configuration; use the native mcp add command')
            command = ['hermes','mcp','add','personal-proxy','--command',server['command'],'--args',*server['args']]
            if args.apply:
                return subprocess.run(command, check=False).returncode
            result = {'host':'hermes','argv':command,'note':'Run this command in your logged-in Hermes terminal; its native tool selection writes config.yaml.'}
        elif args.config:
            result = merge(args.config, server, args.apply)
        elif args.apply:
            raise RegistryError('--apply requires --config for a JSON host')
        else:
            result = {'mcpServers':{'personal-proxy':server}}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError) as exc:
        print(json.dumps({'error':str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2

if __name__ == '__main__':
    raise SystemExit(main())
