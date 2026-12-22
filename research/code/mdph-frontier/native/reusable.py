"""PARDISO variant. Same tree, directions and acceptance test, new backend for the graph Laplacian."""
import ctypes as ct
from pathlib import Path
from scipy import sparse
import numpy as np

_lib=ct.CDLL(str(Path(__file__).with_name('libcheck.so')))
_ip=np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS')
_dp=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
_mat=np.ctypeslib.ndpointer(np.float64,ndim=2,flags='F_CONTIGUOUS')
_lib.make_factor.argtypes=[ct.c_int,_ip,_ip,_dp]
_lib.make_factor.restype=ct.c_void_p
_lib.apply_factor.argtypes=[ct.c_void_p,ct.c_int,_mat,_mat]
_lib.drop_factor.argtypes=[ct.c_void_p]
_lib.drop_factor.restype=None

class Factor:
    def __init__(self,lap):
        self.a=sparse.triu(lap,format='csr')
        self.a.sum_duplicates()
        self.a.sort_indices()
        self.ptr=_lib.make_factor(lap.shape[0],self.a.indptr,self.a.indices,self.a.data)
        if not self.ptr:raise ValueError('expected SPD Laplacian minor')

    def solve(self,rhs):
        b=np.array(rhs,order='F',dtype=float,copy=True)
        if b.ndim!=2 or b.shape[0]!=self.a.shape[0] or b.shape[1]<1:raise ValueError('bad RHS')
        answer=np.empty_like(b,order='F')
        if _lib.apply_factor(self.ptr,b.shape[1],b,answer):raise ArithmeticError('factor solve failed')
        return answer

    def __del__(self):
        if getattr(self,'ptr',None):_lib.drop_factor(self.ptr)

def solve_sparse(edges):
    m=len(edges)
    inc=sparse.coo_matrix((np.tile([1.,-1.],m),(np.repeat(np.arange(m),2),edges.ravel())),
                          shape=(m,int(edges.max()+1))).tocsr()
    lap=(inc.T@inc).tocsc()
    return inc,lap,Factor(lap[1:,1:])
