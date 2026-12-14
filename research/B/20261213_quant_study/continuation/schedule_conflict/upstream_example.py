"""Run the fixed SciPy module's published examples in their source order."""
import doctest
from hashlib import sha256
import inspect
from pathlib import Path

import scipy
from scipy.optimize import milp

EXPECTED = "f8ae2ea0cfe2f698fd19fcd5bd2e70e17fc4a1acc3117054f52cab584e7b0683"


def main():
    path = Path(inspect.getfile(milp))
    fingerprint = sha256(path.read_bytes()).hexdigest()
    if scipy.__version__ != "1.17.0" or fingerprint != EXPECTED:
        raise SystemExit(f"Expected unmodified SciPy 1.17.0 _milp.py, got {scipy.__version__} {fingerprint}")
    namespace = {}
    numerical_results = []
    for example in doctest.DocTestParser().get_examples(inspect.getdoc(milp)):
        if not example.want:
            exec(example.source, namespace)
            continue
        result = eval(example.source, namespace)
        expected = eval(example.want, namespace)
        if not namespace["np"].allclose(result, expected, rtol=0, atol=1e-12):
            raise ValueError((result, expected))
        numerical_results.append(result.tolist())
    if len(numerical_results) != 2:
        raise ValueError(numerical_results)
    print(f"SciPy {scipy.__version__} SHA-256 {fingerprint}")
    print(f"Original integer and relaxed examples: {numerical_results}")


if __name__ == "__main__":
    main()
