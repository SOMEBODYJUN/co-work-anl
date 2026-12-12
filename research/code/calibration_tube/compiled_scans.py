"""Optional compiled versions of the two fast NumPy scans. Build with the command in calibration_scan.cpp."""

import ctypes
from pathlib import Path

import numpy as np

from calibration_common import ActiveScan, FlatExpiryScan, EPS

_LIB = ctypes.CDLL(str(Path(__file__).with_name('calibration_scan.so').resolve()))
_F64 = np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')
_COMMON = [ctypes.c_int, _F64, _F64, np.ctypeslib.ndpointer(np.int8, flags='C_CONTIGUOUS'),
           _F64, _F64, np.ctypeslib.ndpointer(np.int64, flags='C_CONTIGUOUS')]
_LIB.scan_scores.argtypes = _COMMON
_LIB.scan_scores.restype = None
_LIB.scan_deadlines.argtypes = _COMMON + [ctypes.c_double, ctypes.c_double, _F64, _F64]
_LIB.scan_deadlines.restype = None


class CompiledScan(ActiveScan):
    def evaluate(self, y):
        if self.A.shape[1] != 14 or np.shape(y) != (14,) or self.n >= 2**27:
            raise ValueError('Compiled calibration kernels require 14 features and n < 2^27')
        if self.code is None:
            return super().evaluate(y)
        self.calls += 1
        stats = np.zeros(2, dtype=np.int64)
        _LIB.scan_scores(self.n, self.A, np.ascontiguousarray(y), self.code, self.H, self.c, stats)
        self.rows += int(stats[0])
        self.changed += int(stats[1])
        return self._result(y)


class CompiledExpiry(FlatExpiryScan):
    def evaluate(self, y):
        if self.A.shape[1] != 14 or np.shape(y) != (14,) or self.n >= 2**27:
            raise ValueError('Compiled calibration kernels require 14 features and n < 2^27')
        if self.code is None:
            return super().evaluate(y)
        self.calls += 1
        self.clock += np.linalg.norm(y - self.last)
        pad = 64. * EPS * (1. + np.linalg.norm(y) + self.clock)
        stats = np.zeros(2, dtype=np.int64)
        _LIB.scan_deadlines(self.n, self.A, np.ascontiguousarray(y), self.code, self.H, self.c,
                            stats, self.clock, pad, self.deadline, self.inverse_norm)
        self.rows += int(stats[0])
        self.changed += int(stats[1])
        self.last = y.copy()
        return self._result(y)
