"""Independent conditional likelihood for the review branch only.
Elementary symmetric polynomial, with a reverse accumulation for the gradient.
This module provides no statsmodels runtime or original upstream verification."""
import numpy as np
class ReviewConditional:
    def __init__(self,y,x,groups):
        self.y=y
        self.x=x
        self.parts=[np.where(groups==g)[0] for g in np.unique(groups)]
    def loglike(self, beta):
        vals=np.exp(self.x@beta)
        ll=self.y@(self.x@beta)
        diff=self.y.copy().astype(float)
        for idx in self.parts:
            a=vals[idx]
            k=int(self.y[idx].sum())
            mat=np.zeros((len(idx)+1,k+1))
            mat[0,0]=1.
            for i,e in enumerate(a):
                mat[i+1,:]=mat[i,:]
                mat[i+1,1:]+=e*mat[i,:-1]
            denom=mat[-1,k]
            ll-=np.log(denom)
            d=np.zeros(k+1); d[k]=1./denom
            for i in range(len(a)-1,-1,-1):
                diff[idx[i]]-=a[i]*(d[1:]@mat[i,:-1])
                d[:-1]+=a[i]*d[1:]
        self.gradient=self.x.T@diff
        self.last=beta.copy()
        return ll
    def score(self,beta):
        if not np.array_equal(self.last,beta): self.loglike(beta)
        return self.gradient
