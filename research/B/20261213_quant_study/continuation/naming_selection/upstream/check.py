"""Replay the numerical doc example and installed SciPy upstream tests at 1.17.0."""
import ast
import hashlib
from importlib.metadata import distribution
import json
from pathlib import Path

import numpy as np
from numpy import typecodes
from numpy.testing import assert_, assert_allclose, assert_almost_equal
import scipy
from scipy import stats

HERE = Path(__file__).resolve().parent
source = distribution("scipy")
example = json.loads((HERE / "example.json").read_text(encoding="utf-8"))
assert scipy.__version__ == example["version"]

M, n, N = 20, 7, 12
rv = stats.hypergeom(M, n, N)
x = np.arange(0, n + 1)
pmf_dogs = rv.pmf(x)
assert_allclose(pmf_dogs, example["example"]["pmf_dogs"], rtol=1e-14)
assert_almost_equal(pmf_dogs.sum(), 1)

test_file = source.locate_file("scipy/stats/tests/test_distributions.py")
module_file = source.locate_file("scipy/stats/_discrete_distns.py")
assert hashlib.sha256(test_file.read_bytes()).hexdigest() == example["tests_sha256"]
assert hashlib.sha256(module_file.read_bytes()).hexdigest() == example["implementation_sha256"]

# Selected methods have no pytest decorators or fixture arguments.
suite = next(node for node in ast.parse(test_file.read_text(encoding="utf-8")).body
             if isinstance(node, ast.ClassDef) and node.name == "TestHypergeom")
methods = ("test_rvs", "test_precision", "test_args", "test_cdf_above_one", "test_precision2")
suite.body = [method for method in suite.body
              if isinstance(method, ast.FunctionDef) and method.name in (*methods, "setup_method")]
context = dict(stats=stats, np=np, typecodes=typecodes, assert_=assert_,
               assert_allclose=assert_allclose, assert_almost_equal=assert_almost_equal)
exec(compile(ast.Module(body=[suite], type_ignores=[]), str(test_file), "exec"), context)
for name in methods:
    instance = context["TestHypergeom"]()
    instance.setup_method()
    getattr(instance, name)()
print(json.dumps(dict(scipy=scipy.__version__, doc_example="passed", upstream_tests=list(methods))))
