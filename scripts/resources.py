#!/usr/bin/env python3
"""On-demand read-only account queries through already authorized local CLIs."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import RegistryError, atomic_json
from workstation import Problem, check_private_output, no_links
ROOT = Path(__file__).resolve().parents[1]


def query_argv(provider, remote=None):
    commands = {
        'projects':['gcloud','projects','list','--format=json','--quiet'],
        'billing-accounts':['gcloud','billing','accounts','list','--format=json','--quiet'],
        'antigravity':['agy','usage','--json'],
        'colab':['colab','usage'],
    }
    if provider == 'drive':
        if not remote or not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_-]*:', remote):
            raise RegistryError('Use an existing rclone remote name such as drive:')
        return ['rclone','about',remote,'--json']
    if provider not in commands:
        raise RegistryError('Unknown provider')
    return commands[provider]


def refresh(provider, output, remote=None):
    if provider == 'colab' and sys.platform == 'win32':
        raise RegistryError('The official Colab CLI supports Linux/macOS. Run colab usage inside your configured WSL2 environment, or use the official Colab page.')
    no_links(output.absolute())
    check_private_output(output)
    argv = query_argv(provider, remote)
    executable = shutil.which(argv[0])
    if not executable:
        raise RegistryError('Required CLI is not installed: ' + argv[0])
    result = subprocess.run([executable,*argv[1:]], capture_output=True, text=True, encoding='utf-8', timeout=60, check=False)
    if result.returncode:
        raise RegistryError('CLI query failed; check the official client login and usage command locally. No account data was written.')
    try:
        data = json.loads(result.stdout)
        kind = 'json'
    except ValueError:
        if provider != 'colab':
            raise RegistryError('CLI returned non-JSON output; inspect its current official interface')
        data, kind = result.stdout, 'text'
    snapshot = {'schema_version':1,'provider':provider,'observed_at':datetime.now(timezone.utc).isoformat(),'format':kind,'data':data,
                'limits':'Billing account metadata is not a credit balance. Subscription, API, trial credit, Flow and third-party agent quotas are separate.'}
    atomic_json(output, snapshot)
    return {'status':'saved','provider':provider,'path':str(output),'observed_at':snapshot['observed_at'],'private':True}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('provider',choices=['projects','billing-accounts','drive','antigravity','colab'])
    p.add_argument('--remote');p.add_argument('--output',type=Path);p.add_argument('--refresh',action='store_true')
    args=p.parse_args(argv)
    try:
        output=args.output or ROOT/'.local/resources'/f'{args.provider}.json'
        if args.refresh:
            result=refresh(args.provider,output,args.remote)
        else:
            result={'argv':query_argv(args.provider,args.remote),'output':str(output),'note':'Add --refresh to run this one-off read-only query. No timer or background polling is created.'}
        print(json.dumps(result,ensure_ascii=False,indent=2));return 0
    except (Problem,ValueError,OSError,subprocess.TimeoutExpired,RecursionError) as exc:
        print(json.dumps({'error':str(exc)},ensure_ascii=False),file=sys.stderr);return 2

if __name__=='__main__':
    raise SystemExit(main())
