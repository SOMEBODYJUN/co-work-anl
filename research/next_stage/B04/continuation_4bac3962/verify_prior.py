"""Re-execute the frozen B04 consumers into temporary directories, never in place."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OLD = ROOT / "research/B/20261213_quant_study"
B04 = HERE.parent


def digest_tree(folder):
    return {str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(folder.rglob('*')) if p.is_file()}


def run():
    jobs = [
        (OLD / 'final_conditions', 'evaluate', 'check'),
        (OLD / 'final_decision', 'evaluate', None),
        (OLD / 'continuation/gate_requirements', 'replay', 'carry'),
        (OLD / 'continuation/options_joint_next', 'run', 'check'),
        (B04, 'replay', None),
        (B04 / 'count_queries', 'run', 'independent'),
        (B04 / 'eligibility_overlap', 'replay', None),
        (B04 / 'window_decisions', 'replay', None),
    ]
    status = {}
    with TemporaryDirectory() as tmp:
        for i, (src, script, test) in enumerate(jobs):
            def invoke(name, *args):
                return subprocess.check_output(
                    [sys.executable, '-B', src / f'{name}.py', *args], cwd=ROOT)
            dst = Path(tmp) / str(i)
            invoke(script, dst)
            if test == 'check':
                invoke(test, dst)
            elif test == 'independent':
                (dst / 'independent.txt').write_bytes(invoke(test))
            elif test == 'carry':
                invoke(test)
            current = digest_tree(dst)
            expected = digest_tree(src / 'results')
            if not current or current != expected:
                raise ValueError(src, sorted(k for k in current.keys() | expected.keys()
                                            if current.get(k) != expected.get(k)))
            status[str(src.relative_to(ROOT))] = {
                'run': script + '.py', 'extra_check': test and test + '.py',
                'identical_files': len(current),
                'tree_sha256': hashlib.sha256(json.dumps(current, sort_keys=True).encode()).hexdigest()}
    return status


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
