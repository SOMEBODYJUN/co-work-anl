"""Run the unmodified docstring examples shipped in scikit-learn 1.8.0."""
import doctest
from hashlib import sha256
import importlib.metadata as md
import inspect
import json
from pathlib import Path
import sys

from sklearn.decomposition import FactorAnalysis
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold

HERE = Path(__file__).resolve().parent


def run():
    versions = {}
    for dep in (HERE / "requirements.txt").read_text().splitlines():
        name, expected = dep.split("==")
        versions[name] = md.version(name)
        if versions[name] != expected:
            raise RuntimeError(f"{name} expected {expected}, installed {versions[name]}")
    package = md.distribution("scikit-learn")
    license_file = next(p for p in package.files if str(p).endswith("/licenses/COPYING"))
    tests = {}
    for obj in (FactorAnalysis, GroupKFold, TfidfVectorizer, Ridge):
        runner = doctest.DocTestRunner(optionflags=doctest.ELLIPSIS)
        test = doctest.DocTestParser().get_doctest(
            inspect.getdoc(obj), {}, obj.__name__, obj.__module__, 0)
        results = runner.run(test)
        if results.failed or not results.attempted:
            raise AssertionError(results)
        source = Path(inspect.getsourcefile(obj))
        tests[obj.__name__] = dict(examples_passed=results.attempted,
                                   file=obj.__module__.replace(".", "/") + ".py",
                                   sha256=sha256(source.read_bytes()).hexdigest())
    return dict(python=sys.version.split()[0], versions=versions,
                license=package.metadata["License-Expression"],
                license_sha256=sha256(license_file.read_binary()).hexdigest(),
                tests=tests)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
