// A block solves one environment. Launch 32 or 64 threads, one per contact,
// padding the last warp. A and W are column-major and shared by this batch.
struct V { double n, a, b; };
__device__ V operator+(V p,V q){ return {p.n+q.n,p.a+q.a,p.b+q.b}; }
__device__ V operator-(V p,V q){ return {p.n-q.n,p.a-q.a,p.b-q.b}; }
__device__ V operator*(double t,V p){ return {t*p.n,t*p.a,t*p.b}; }
__device__ double dot(V p,V q){ return p.n*q.n+p.a*q.a+p.b*q.b; }
__device__ double tangent(V p){ return sqrt(p.a*p.a+p.b*p.b); }
__device__ V graph(V p){
    if(p.n<=0) return {};
    double r=tangent(p);
    if(r<=p.n) return p;
    return {p.n,p.a*(p.n/r),p.b*(p.n/r)};
}
__device__ V cone(V p){
    double r=tangent(p);
    if(r<=p.n) return p;
    if(r<=-p.n) return {};
    double h=(p.n+r)*.5;
    return {h,p.a*(h/r),p.b*(h/r)};
}
__device__ V load3(const double* p){ return {p[0],p[1],p[2]}; }
__device__ void store3(double* p,V v){ p[0]=v.n; p[1]=v.a; p[2]=v.b; }

__device__ V apply(const double* M,const double* x,int i,int n,V rhs){
    for(int j=0;j<n;j++) rhs=rhs+x[j]*load3(M+j*n+i);
    return rhs;
}

// Reduce either the largest physical defect or three secant statistics.
// The barrier after reading s[0] permits immediate reuse of the scratch.
__device__ V reduce(V* s,V v,bool maximum){
    int t=threadIdx.x;
    s[t]=v;
    __syncthreads();
    for(int h=blockDim.x/2;h;h/=2){
        if(t<h){
            if(maximum) s[t].n=fmax(s[t].n,s[t+h].n);
            else s[t]=s[t]+s[t+h];
        }
        __syncthreads();
    }
    V out=s[0];
    __syncthreads();
    return out;
}

extern "C" __global__ void solve_batch(
    const double* A,const double* W,const double* bias,const double* b,
    double* impulses,double* stats,int n,int budget,double tol,int bb){
    __shared__ double Z[120],X[120];
    __shared__ V scratch[64];
    int i=3*threadIdx.x;
    int offset=blockIdx.x*n;
    bool active=i<n;
    V z={},prev={},c={},freev={};
    double alpha=1,prior=0,dn=0;
    int high=0,restarts=0;
    if(active){
        c=load3(bias+offset+i);
        freev=load3(b+offset+i);
        dn=1./W[i*n+i];
        store3(Z+i,z);
    }
    __syncthreads();
    for(int k=1;k<=budget;k++){
        V y=active?apply(A,Z,i,n,c):V{};
        V x=graph(2.*y-z);
        V r=x-y;
        // No Z writer may race an outstanding matvec, even in fixed IDR.
        if(active) store3(X+i,x);
        __syncthreads();
        if(k%10==0 || k==budget){
            double defect=0;
            if(active){
                V u=apply(W,X,i,n,freev);
                V f={u.n+tangent(u),u.a,u.b};
                V e=cone(x-dn*f)-x;
                defect=sqrt(dot(e,e))/dn;
                if(!isfinite(defect+dot(u,u)+dot(x,x)+dot(r,r))) defect=1e100;
            }
            double error=reduce(scratch,{defect,0,0},true).n;
            if(error<=tol || error>1e12 || k==budget){
                if(active) store3(impulses+offset+i,x);
                if(!i){
                    double* row=stats+4*blockIdx.x;
                    row[0]=k; row[1]=high; row[2]=restarts; row[3]=error;
                }
                return;
            }
        }
        if(bb){
            V d=prev-r;
            V sums=reduce(scratch,{dot(prev,d),dot(d,d),dot(r,r)},false);
            if(alpha>1.8 && sums.b>4.*prior){
                z=z+(1.-alpha)*prev;
                alpha=1;
                ++restarts;
            }else{
                alpha=(k>1 && sums.a>0)?fmin(16.,fmax(.5,alpha*sums.n/sums.a)):1.;
                prior=sums.b;
                prev=r;
                high+=alpha>2.;
                z=z+alpha*r;
            }
        }else z=z+r;
        if(active) store3(Z+i,z);
        __syncthreads();
    }
}
