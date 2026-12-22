// Rank-deficient semismooth Newton ablation. Input order per contact is n,t1,t2.
#include <Eigen/Dense>
#include <chrono>
#include <limits>
#include <cmath>
using namespace Eigen;

struct ContactSystem {
    const MatrixXd& W;
    const VectorXd& b;
    const double* mu;
    VectorXd d;

    ContactSystem(const MatrixXd& W, const VectorXd& b, const double* mu):
        W(W), b(b), mu(mu), d(b.size()/3) {
        for(int j=0;j<d.size();++j) d(j)=1./W(3*j,3*j);
    }

    // G(v) first clips v_n, then projects the tangent onto the Coulomb disk.
    double eval(const VectorXd& x, VectorXd& F, MatrixXd* J) const {
        VectorXd u = W*x+b;
        double worst = 0;
        for(int j=0;j<d.size();++j) {
            const int i=3*j;
            const double friction=mu[j];
            const Vector3d z=x.segment<3>(i)-d(j)*u.segment<3>(i);
            Vector3d projected=Vector3d::Zero();
            Matrix3d G=Matrix3d::Zero();
            if(z[0]>0) {
                projected=z;
                G.setIdentity();
                double norm=z.tail<2>().norm();
                if(norm>friction*z[0]) {
                    Vector2d unit=z.tail<2>()/norm;
                    projected.tail<2>()=friction*z[0]*unit;
                    G.bottomLeftCorner<2,1>()=friction*unit;
                    G.bottomRightCorner<2,2>()=
                        friction*z[0]/norm*(Matrix2d::Identity()-unit*unit.transpose());
                }
            }
            F.segment<3>(i)=x.segment<3>(i)-projected;
            if(J) {
                J->middleRows<3>(i).noalias()=d(j)*G*W.middleRows<3>(i);
                J->block<3,3>(i,i)+=Matrix3d::Identity()-G;
            }
            // Common De Saxce natural residual, with true cone projection.
            Vector3d trial=z;
            trial[0]-=d(j)*friction*u.segment<2>(i+1).norm();
            const double a=trial.tail<2>().norm();
            if(trial[0]+friction*a<=0) trial.setZero();
            else if(a>friction*trial[0]) {
                trial[0]=(trial[0]+friction*a)/(1+friction*friction);
                trial.tail<2>()*=friction*trial[0]/a;
            }
            worst=std::max(worst,(x.segment<3>(i)-trial).norm()/d(j));
        }
        return x.allFinite() && u.allFinite() && F.allFinite() ? worst : INFINITY;
    }

    void sweep(VectorXd& x) const {
        for(int j=0;j<d.size();++j) {
            const int i=3*j;
            double normal=std::max(0.,x[i]-d(j)*(W.row(i).dot(x)+b[i]));
            x[i]=normal;
            double denom=W(i+1,i+1)+W(i+2,i+2)+std::hypot(
                W(i+1,i+1)-W(i+2,i+2),2*W(i+1,i+2));
            Vector2d y=x.segment<2>(i+1)-(2/denom)*(W.middleRows<2>(i+1)*x+b.segment<2>(i+1));
            if(y.norm()>mu[j]*normal) y*=mu[j]*normal/y.norm();
            x.segment<2>(i+1)=y;
        }
    }
};

extern "C" double polish(int n,const double* matrix,const double* velocity,
                         const double* mu,int budget,int mode,double* answer,double* stats) {
    using Clock=std::chrono::steady_clock;
    auto t=Clock::now();
    const MatrixXd W=Map<const MatrixXd>(matrix,n,n);
    const VectorXd b=Map<const VectorXd>(velocity,n);
    ContactSystem sys(W,b,mu);
    VectorXd x=VectorXd::Zero(n), F(n), next_F(n), best=x;
    MatrixXd J(n,n);
    double record=INFINITY;
    int used=0, steps=0, singular=0, accepted=0, rejects=0;
    while(used<budget) {
        double res=sys.eval(x,F,&J);
        ++used;
        if(res<record) {record=res; best=x;}
        if(res<=1e-5 || used==budget) break;
        if(mode==2 || (steps==0 && x.isZero(0))) {
            sys.sweep(x);
            ++used;
            continue;
        }
        CompleteOrthogonalDecomposition<MatrixXd> cod;
        cod.setThreshold(1e-10);
        cod.compute(J);
        ++steps;
        singular+=cod.rank()<n;
        // Solve in the same least-squares fiber. Mode 1 projects the current
        // impulse. Mode 0 projects zero. Both use identical linear algebra.
        VectorXd rhs=-F;
        if(mode==0) rhs.noalias()+=J*x;
        VectorXd direction=cod.solve(rhs);
        if(mode==0) direction-=x;
        bool improved=false;
        for(double a=1.;a>=.25 && used<budget;a*=.5) {
            VectorXd trial=x+a*direction;
            double value=sys.eval(trial,next_F,nullptr);
            ++used;
            if(value<res) {
                x=trial; improved=true; ++accepted;
                if(value<record) {record=value;best=x;}
                break;
            }
            ++rejects;
        }
        if(record<=1e-5) break;
        if(!improved && used<budget) {
            sys.sweep(x);
            ++used;
        }
    }
    Map<VectorXd>(answer,n)=best;
    stats[0]=record; stats[1]=used; stats[2]=steps;
    stats[3]=singular;stats[4]=accepted;stats[5]=rejects;
    return std::chrono::duration<double,std::micro>(Clock::now()-t).count();
}
