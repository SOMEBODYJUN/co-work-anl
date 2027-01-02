#!/usr/bin/env python3
"""Check a curated research/design bundle; never extracts, browses, or runs it.

This is an offline protocol pilot, not an LLM reader or a Minecraft constructor.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re

REPO = Path(__file__).resolve().parents[2]
BASE = REPO / 'minecraft/design/research-expansion'
CLAIM_TYPES = {'observed_implementation', 'archaeological_observation',
               'historical_interpretation', 'literary_setting', 'user_requirement', 'original_game_rule'}
CLAIM_STATES = {'candidate', 'reviewed', 'needs_evidence', 'conflicted', 'rejected'}
SPEC_STATES = {'draft', 'reviewed_for_blockout'}  # Later promotion is deliberately unsupported.
HISTORICAL_SOURCES = {'archaeological_report', 'museum_catalog', 'institutional_summary', 'historical_primary'}
SOURCE_KINDS = HISTORICAL_SOURCES | {'fiction_text', 'local_test', 'local_code', 'user_requirement', 'original_design'}

class InvalidBundle(ValueError):
    pass

def need(ok, message):
    if not ok:
        raise InvalidBundle(message)

def within_repo(name):
    need(isinstance(name, str) and name and not Path(name).is_absolute(), 'Use a repository-relative path')
    path = (REPO / name).resolve()
    need(path.is_relative_to(REPO) and not {'.state', '.git'}.intersection(path.relative_to(REPO).parts),
         'Public design records cannot address private state or leave the repository')
    return path

def check(data):
    need(isinstance(data, dict) and data.get('schema') == 1, 'Unknown bundle schema')
    protocol = json.loads((BASE / 'protocol-v1.json').read_text())
    maps, used = {}, set()
    for group, required in protocol['requiredFields'].items():
        rows = data.get(group)
        need(isinstance(rows, list), 'Missing list: ' + group)
        maps[group] = {}
        for row in rows:
            need(isinstance(row, dict) and all(k in row for k in required), 'Missing fields in ' + group)
            ident = row['id']
            need(isinstance(ident, str) and re.fullmatch(r'[A-Za-z0-9_.:-]{1,100}', ident), 'Invalid record id')
            need(ident not in used, 'Duplicate id: ' + ident)
            used.add(ident); maps[group][ident] = row
    def ref(group, ident):
        need(isinstance(ident, str) and ident in maps[group], 'Missing ' + group + ' reference: ' + str(ident))
        return maps[group][ident]
    for source in maps['sources'].values():
        need(source['kind'] in SOURCE_KINDS, 'Unknown source kind')
        need(isinstance(source['scope'], str) and source['scope'].strip(), 'Source needs visible scope')
        need(source['storage'] == 'metadata_and_original_summary', 'Raw books are outside this public pilot')
        if 'repositoryPath' in source:
            path = within_repo(source['repositoryPath'])
            need(path.is_file(), 'Local source missing')
            need(source.get('sha256') == hashlib.sha256(path.read_bytes()).hexdigest(), 'Local source changed; re-review dependants')
        else:
            need(isinstance(source.get('url'), str) and source['url'].startswith('https://'), 'Source needs URL or local reference')
    for unit in maps['units'].values():
        ref('sources', unit['source'])
        need(isinstance(unit['locator'], str) and unit['locator'].strip(), 'Unit needs exact locator')
        need(isinstance(unit['summary'], str) and 0 < len(unit['summary']) <= 8000, 'Unit summary outside pilot budget')
    for claim in maps['claims'].values():
        need(claim['type'] in CLAIM_TYPES and claim['status'] in CLAIM_STATES, 'Unknown claim type or state')
        need(claim['units'] and isinstance(claim['units'], list), 'Claim has no supporting units')
        sources = [ref('sources', ref('units', u)['source']) for u in claim['units']]
        if claim['type'] in {'archaeological_observation', 'historical_interpretation'}:
            need(all(s['kind'] in HISTORICAL_SOURCES for s in sources), 'Historical claim needs historical evidence, not fiction or a game rule')
        if claim['type'] == 'observed_implementation':
            need(all(s['kind'] in {'local_code', 'local_test'} for s in sources), 'Implementation claim needs code or runtime evidence')
        if claim['type'] == 'literary_setting':
            need(all(s['kind'] == 'fiction_text' for s in sources), 'Literary setting needs fiction sources')
        if claim['type'] == 'user_requirement':
            need(all(s['kind'] == 'user_requirement' for s in sources), 'User requirement needs the user requirement source')
        if claim['status'] == 'reviewed':
            need(isinstance(claim.get('review'), dict) and claim['review'].get('by') and claim['review'].get('scope'), 'Reviewed claim needs a scoped review record')
    for proposal in maps['proposals'].values():
        need(proposal['claims'] and isinstance(proposal['claims'], list), 'Proposal has no evidence chain')
        for c in proposal['claims']: ref('claims', c)
        for key in ['whyBuild', 'playerDecision', 'soloFallback', 'adaptation']:
            need(isinstance(proposal[key], str) and proposal[key].strip(), 'Proposal lacks ' + key)
    requirements = {r['id'] for r in json.loads((BASE / 'requirements.json').read_text())['requirements']}
    for spec in maps['specs'].values():
        ref('proposals', spec['proposal'])
        need(spec['kind'] in {'item', 'structure', 'encounter', 'system', 'npc', 'audio'}, 'Unknown spec kind')
        need(spec['status'] in SPEC_STATES, 'Unknown spec status')
        need(spec['requirements'] and set(spec['requirements']) <= requirements, 'Unknown or missing requirement')
        need(isinstance(spec['mechanics'], dict) and spec['mechanics'], 'Spec lacks mechanics')
        need(isinstance(spec['acceptance'], list) and spec['acceptance'], 'Spec lacks acceptance cases')
        if spec['status'] == 'reviewed_for_blockout':
            proposal = ref('proposals', spec['proposal'])
            need(all(ref('claims', c)['status'] == 'reviewed' for c in proposal['claims']), 'Unreviewed evidence blocks blockout review')
            need(spec.get('review', {}).get('by') and spec['review'].get('scope'), 'Blockout review needs a scoped record')
    for ticket in maps['buildTickets'].values():
        ref('specs', ticket['spec'])
        need(ticket['status'] in {'planned', 'blocked'}, 'Pilot cannot promote tickets to ready or done')
        need(ticket['outputs'] and isinstance(ticket['outputs'], list), 'Ticket lacks outputs')
        for p in ticket['outputs']: within_repo(p)
    freeze = json.loads((BASE / 'model-freeze.json').read_text())
    for name, sha in freeze['files'].items():
        need(hashlib.sha256(within_repo(name).read_bytes()).hexdigest() == sha, 'User-approved Boluo model changed')
    return {**{k: len(v) for k, v in maps.items()}, 'readyBuildTickets': 0,
            'gameFeaturesImplementedByThisValidation': 0, 'frozenModelUnchanged': True}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bundle', type=Path)
    args = parser.parse_args()
    try:
        need(args.bundle.stat().st_size <= 5_000_000, 'Bundle exceeds pilot limit')
        report = check(json.loads(args.bundle.read_text()))
        print(json.dumps({'valid': True, **report}, ensure_ascii=False, indent=2))
    except (InvalidBundle, KeyError, TypeError, OSError, json.JSONDecodeError) as exc:
        parser.exit(1, 'Design bundle: ' + str(exc) + '\n')

if __name__ == '__main__':
    main()
