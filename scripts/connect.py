#!/usr/bin/env python3
"""Generate a stdio MCP entry, preserving unrelated host configuration."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import subprocess
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import RegistryError, atomic_json, locked
from workstation import Problem, check_private_output, no_links
ROOT = Path(__file__).resolve().parents[1]


def entry(python=None, root=ROOT):
    return {'command': str(Path(python or sys.executable).absolute()),
            'args': ['-I', '-X', 'utf8', str((root / 'adapters/pp_mcp.py').resolve()), '--root', str(root.resolve())]}


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise RegistryError('Duplicate JSON keys in host configuration. Resolve them before merging.')
    return result


def merge(config, server, apply=False):
    no_links(config.absolute())
    if config.exists() and not config.is_file():
        raise RegistryError('Config must be a regular file')

    def prepare():
        raw = config.read_text(encoding='utf-8-sig') if config.exists() else ''
        data = json.loads(raw, object_pairs_hook=unique_object) if raw.strip() else {}
        if not isinstance(data, dict) or not isinstance(data.get('mcpServers', {}), dict):
            raise RegistryError('Expected a JSON object with mcpServers')
        servers = data.setdefault('mcpServers', {})
        exists = 'personal-proxy' in servers
        if exists and servers['personal-proxy'] != server:
            raise RegistryError('personal-proxy already has a different entry; inspect it before replacing')
        servers['personal-proxy'] = server
        if apply and not exists:
            atomic_json(config, data)
        return {'status': 'written' if apply else 'planned', 'config': str(config), 'server_names': sorted(servers), 'entry': server}

    if not apply:
        return prepare()
    check_private_output(config)
    with locked(config):
        return prepare()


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
    except (Problem, ValueError, OSError, RecursionError) as exc:
        print(json.dumps({'error':str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2

if __name__ == '__main__':
    raise SystemExit(main())
