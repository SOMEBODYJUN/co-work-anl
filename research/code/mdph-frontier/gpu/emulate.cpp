// Test only. Recompile the kernel as C++20. Execute one block at a time.
// The barrier emulates block synchronization, not GPU throughput or warps.
#include <barrier>
#include <cmath>
#include <thread>
#include <vector>
using std::isfinite;
struct Dim { int x; };
thread_local Dim threadIdx;
Dim blockIdx, blockDim;
std::barrier<>* sync_point;
#define __global__
#define __device__
#define __shared__ static
#define __syncthreads() sync_point->arrive_and_wait()
#include "batch.cu"

extern "C" void emulate(const double* A,const double* W,const double* c,
    const double* b,double* impulse,double* stats,int n,int budget,
    double tol,int bb,int count){
    blockDim.x=n<=96?32:64;
    std::barrier<> gate(blockDim.x);
    sync_point=&gate;
    for(blockIdx.x=0;blockIdx.x<count;++blockIdx.x){
        std::vector<std::jthread> group;
        for(int t=0;t<blockDim.x;t++) group.emplace_back([=](){
            threadIdx.x=t;
            solve_batch(A,W,c,b,impulse,stats,n,budget,tol,bb);
        });
    }
}
