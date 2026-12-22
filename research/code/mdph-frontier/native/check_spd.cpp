// One real symmetric positive-definite factorization, LP64, upper CSR, zero-based.
#include <mkl.h>
#include <vector>
extern "C" int check_spd(int n,int* p,int* j,double* x){
    void* pt[64]={};
    int kind=2,ip[64]={},one=1,zero=0,phase=12,err=0;
    pardisoinit(pt,&kind,ip);
    ip[0]=1; ip[1]=2; ip[34]=1;
    double d=0;
    pardiso(pt,&one,&one,&kind,&phase,&n,x,p,j,&zero,&one,ip,&zero,&d,&d,&err);
    int result=err ? err : (ip[13] ? -99:0);
    phase=-1;
    pardiso(pt,&one,&one,&kind,&phase,&n,x,p,j,&zero,&one,ip,&zero,&d,&d,&err);
    return result;
}

// Reusable positive-definite factor; CSR buffers are owned by the Python wrapper.
struct Factor{
    void* pt[64]={};
    int ip[64]={};
    int n, *p, *j;
    double* x;
    int run(int phase,int cols,double* b,double* ans){
        int one=1,zero=0,kind=2,err=0;
        pardiso(pt,&one,&one,&kind,&phase,&n,x,p,j,&zero,&cols,ip,&zero,b,ans,&err);
        return err;
    }
    Factor(int n,int* p,int* j,double* x):n(n),p(p),j(j),x(x){
        int kind=2;
        pardisoinit(pt,&kind,ip);
        ip[0]=1;ip[1]=2;ip[34]=1;
    }
    ~Factor(){double d=0;run(-1,1,&d,&d);}
};
extern "C" void* make_factor(int n,int* p,int* j,double* x){
    auto f=new Factor(n,p,j,x);
    double d=0;
    if(f->run(12,1,&d,&d) || f->ip[13]){delete f;return nullptr;}
    return f;
}
extern "C" int apply_factor(Factor* f,int count,double* b,double* ans){
    return f->run(33,count,b,ans);
}
extern "C" void drop_factor(Factor* f){delete f;}
