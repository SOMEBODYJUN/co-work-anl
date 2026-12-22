// Feed the MAKS 2021 method explicitly zeroed edge arrays (upstream readG2O uses +=).
#include <iostream>
#include <fstream>
#include <chrono>
#include <sys/resource.h>
#include "io.hpp"
#include "ravg.hpp"
#include "linalg.hpp"
int main(int argc,char** argv){
    if(argc!=3 && argc!=4) return 2;
    std::ifstream input(argv[1]);
    std::string line; int edges=0;
    while(std::getline(input,line)) if(line.rfind("EDGE_SE3:QUAT ",0)==0) ++edges;
    if(!edges) return 3;
    Eigen::VectorXi i=Eigen::VectorXi::Zero(edges), j=i;
    Eigen::MatrixXd q=Eigen::MatrixXd::Zero(3,3*edges);
    int m=0;
    readG2O(argv[1],i,j,q,m);
    if(m!=edges || i.minCoeff()<0 || j.minCoeff()<0) return 4;
    int n=1+std::max(i.maxCoeff(),j.maxCoeff());
    Eigen::SparseMatrix<double> A(n,n), H(3*n,3*n);
    using clock=std::chrono::steady_clock;
    auto begin=clock::now();
    alg::adjacency(i,j,m,true,A);
    alg::sparseBlocks(i,j,q,3,3,m,true,H);
    Eigen::MatrixXd R(3*n,3);
    double dual=0;
    primalDualSO3(H,A,R,n,50,dual,argc==4 ? std::stod(argv[3]) : 5e-14,-1e-6);
    double ms=std::chrono::duration<double,std::milli>(clock::now()-begin).count();
    struct rusage res{};getrusage(RUSAGE_SELF,&res);
    printf("MEASURED %.8f %.8f\n",ms,res.ru_maxrss/1024.);
    std::ofstream out(argv[2],std::ios::binary);
    out.write(reinterpret_cast<char*>(R.data()), R.size()*sizeof(double));
    return !R.allFinite();
}
