"""Inspect A's assignment boundary without writing its knowledge database."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package-root', type=Path,
                        default=here.parent / 'A_Run_20261229_K134')
    parser.add_argument('--out', type=Path, default=here / 'preparation_probe.json')
    args = parser.parse_args()
    package = args.package_root.resolve()
    program = package / 'research/A_rolling/knowledge.py'
    db = package / 'research/A_rolling/state/knowledge.sqlite'
    spec = importlib.util.spec_from_file_location('observed_a_knowledge', program)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    before = digest(db)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='read_only_probe_', dir=args.out.parent) as work:
        connection = module.connect(db)  # The observed implementation uses mode=ro.
        try:
            first = module.prepare_round(connection, Path(work) / 'worker_a')
            second = module.prepare_round(connection, Path(work) / 'worker_b')
        finally:
            connection.close()
    keys = ('seq', 'thread', 'kind', 'revisit_of')
    result = {
        'scope': 'read-only preparation probe, not an agent-quality or speed benchmark',
        'observed_db_last_round': first['base'],
        'first': {key: first.get(key) for key in keys},
        'second': {key: second.get(key) for key in keys},
        'same_assignment': (first['seq'], first['thread']) == (second['seq'], second['thread']),
        'source_db_unchanged': digest(db) == before,
        'source_db_sha256': before,
        'program_sha256': digest(program),
    }
    if not result['source_db_unchanged']:
        raise RuntimeError('The observed database changed during the probe')
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
