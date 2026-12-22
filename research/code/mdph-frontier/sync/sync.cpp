// Sparse U(1) synchronization. g++ -O3 -march=native -std=c++17 sync.cpp -o sync
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cmath>
#include <complex>
#include <deque>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
using V=vector<double>;
using C=complex<double>;
using Clock=chrono::steady_clock;
const double pi=acos(-1.);
double sum(const V& a){return accumulate(a.begin(),a.end(),0.);}
double dot(const V& a,const V& b){
    return inner_product(a.begin(),a.end(),b.begin(),0.);
}
void center(V& x){
    double m=sum(x)/x.size();
    for(double& a:x)a-=m;
}
void add(V& a,double t,const V& b){
    for(size_t i=0;i<a.size();++i)a[i]+=t*b[i];
}
struct Edge {int i,j; double wr,wi;}; // w exp(i theta_ij)
struct Graph{
    int n;
    V d, x0, truth;
    vector<Edge> e;
    double wsum=0;
    explicit Graph(int n_):n(n_),d(n),x0(n),truth(n){}
    void edge(int i,int j,double angle,double w=1){
        if(i>j){swap(i,j);angle=-angle;}
        if(i<0||j>=n||i==j||!(w>0)||!isfinite(w+angle))throw runtime_error("invalid edge");
        e.push_back({i,j,w*cos(angle),w*sin(angle)});
        d[i]+=w;d[j]+=w;wsum+=w;
    }
    void finish(){
        if(n<2||*min_element(d.begin(),d.end())<=0)throw runtime_error("isolated vertex");
        sort(e.begin(),e.end(),[](Edge a,Edge b){return tie(a.i,a.j)<tie(b.i,b.j);});
        vector<int> par(n);
        iota(par.begin(),par.end(),0);
        auto root=[&](int a){while(a!=par[a])a=par[a]=par[par[a]];return a;};
        for(Edge a:e)par[root(a.i)]=root(a.j);
        for(int i=1;i<n;++i)if(root(i)!=root(0))throw runtime_error("disconnected graph");
    }
};
Graph load(const string& path){
    int n,m; ifstream f(path);
    if(!(f>>n>>m)||n<2||m<n-1)throw runtime_error("bad external header");
    Graph a(n);
    for(int i=0;i<n;++i)
        if(!(f>>a.x0[i]>>a.truth[i])||!isfinite(a.x0[i]+a.truth[i]))throw runtime_error("bad angle");
    for(int k=0;k<m;++k){
        int i,j;double t,w;
        if(!(f>>i>>j>>t>>w))throw runtime_error("missing edge");
        a.edge(i,j,t,w);
    }
    a.finish();return a;
}
Graph synthetic(const string& type,int n,int seed){
    if(n<200)throw runtime_error("n >= 200 required");
    mt19937_64 rng(seed);
    uniform_real_distribution<double> U(0,1);
    normal_distribution<double> N(0,1);
    Graph a(n);
    set<pair<int,int>> unique;
    bool slam=type=="corridor"||type=="loop";
    bool bip=type=="bipartite";
    if(!slam&&!bip&&type!="random"&&type!="outliers")throw runtime_error("unknown family");
    if(bip&&n%2)throw runtime_error("bipartite requires even n");
    for(int i=0;i<n;++i){
        a.truth[i]=2*pi*U(rng)-pi;
        a.x0[i]=slam ? a.truth[i]+.32*N(rng)+.38*sin(12*pi*i/n):0.;
    }
    auto observe=[&](int i,int j,double sigma,double prob){
        if(i==j||!unique.emplace(min(i,j),max(i,j)).second)return false;
        double err=U(rng)<prob?2*pi*U(rng)-pi:sigma*N(rng);
        a.edge(i,j,a.truth[j]-a.truth[i]+err);
        return true;
    };
    if(slam){
        for(int i=0;i<n;++i){
            for(int k=1;k<=6 && i+k<n;++k)observe(i,i+k,.02+.006*k,k==1?0:.02);
            for(int k=0;k<2;++k){
                int j=i+7+int(56*U(rng)); if(j<n)observe(i,j,.075,.06);
            }
            if(i%(type=="corridor"?80:8)==0)observe(i,int(U(rng)*n),.065,.08);
        }
    }else{
        bool hard=type=="outliers";
        double sigma=hard?.30:.12, out=hard?.32:.10;
        for(int i=0;i<n;++i)observe(i,(i+1)%n,sigma,out);
        while(a.e.size()<size_t((hard?20:12)*n)){
            int i=int(U(rng)*n),j=int(U(rng)*n);
            if(!bip||(i+j)%2)observe(i,j,sigma,out);
        }
    }
    a.finish();
    if(!slam){
        // Degree-normalized power initializer. Shift by 0.3 to break bipartite symmetry.
        vector<C> z(n,1.),v(n);
        for(int it=0;it<24;++it){
            fill(v.begin(),v.end(),0.);
            for(auto [i,j,re,im]:a.e){
                C r(re,im);v[i]+=conj(r)*z[j];v[j]+=r*z[i];
            }
            double norm2=0;
            for(int i=0;i<n;++i){z[i]=v[i]/a.d[i]+.3*z[i];norm2+=norm(z[i]);}
            double f=sqrt(n/norm2); for(auto& x:z)x*=f;
        }
        for(int i=0;i<n;++i)a.x0[i]=arg(z[i]);
    }
    return a;
}
struct State{
    V x,g,r,u,v;
    double loss=0,res=0;
    explicit State(int n):x(n),g(n),r(n),u(n),v(n){}
    // One undirected sparse matvec, fused objective and gradient.
    void eval(const Graph& a){
        int n=a.n;
        for(int i=0;i<n;++i){u[i]=cos(x[i]);v[i]=sin(x[i]);r[i]=g[i]=0;}
        for(auto [i,j,re,im]:a.e){
            // z_i exp(i theta) conj(z_j)
            double b=re*u[i]-im*v[i],c=im*u[i]+re*v[i];
            double h=b*u[j]+c*v[j],q=c*u[j]-b*v[j];
            r[i]+=h;r[j]+=h;g[i]+=q;g[j]-=q;
        }
        loss=a.wsum-.5*sum(r);
        double s=0;
        for(int i=0;i<n;++i)s+=g[i]*g[i]/a.d[i];
        res=sqrt(s/(2*a.wsum));
    }
    double curvature(const Graph& a,const V& p)const{
        double h=0;
        for(auto [i,j,re,im]:a.e){
            double w=(re*u[i]-im*v[i])*u[j]+(im*u[i]+re*v[i])*v[j];
            double t=p[i]-p[j];
            h+=w*t*t;
        }
        return h;
    }
};
// Aligned chordal RMSE, independent of any common phase shift.
double err(const V& x,const V& t){
    C m=0;
    for(size_t i=0;i<x.size();++i)m+=polar(1.,x[i]-t[i]);
    C b=polar(1.,arg(m));double s=0;
    for(size_t i=0;i<x.size();++i)s+=norm(polar(1.,x[i]-t[i])-b);
    return sqrt(s/x.size());
}
struct Hist {V s,y; double sy;};
// Anderson type II with differences of fixed point residuals. Tiny 5x5 regularized Gram system.
void anderson(V& p,const deque<Hist>& hist){
    int m=hist.size();if(!m)return;
    double B[5][6]={},trace=0;
    for(int i=0;i<m;++i){
        for(int j=0;j<=i;++j)B[i][j]=B[j][i]=dot(hist[i].y,hist[j].y);
        trace+=B[i][i];B[i][m]=dot(hist[i].y,p);
    }
    if(trace==0)return;
    for(int i=0;i<m;++i)B[i][i]+=1e-10*trace;
    for(int i=0;i<m;++i)for(int j=i+1;j<m;++j){
        double c=B[j][i]/B[i][i];
        for(int k=i;k<=m;++k)B[j][k]-=c*B[i][k];
    }
    for(int i=m-1;i>=0;--i){
        double c=B[i][m]/B[i][i];
        add(p,-c,hist[i].s);add(p,-c,hist[i].y);
        for(int j=0;j<i;++j)B[j][m]-=c*B[j][i];
    }
}
void lbfgs(V& p,const Graph& a,const deque<Hist>& hist){
    int m=hist.size();double alpha[8]={};
    for(int j=m-1;j>=0;--j){
        alpha[j]=dot(hist[j].s,p)/hist[j].sy;add(p,-alpha[j],hist[j].y);
    }
    double scale=1;
    if(m){
        const auto& h=hist.back();double t=0;
        for(int i=0;i<a.n;++i)t+=h.y[i]*h.y[i]/a.d[i];
        scale=clamp(h.sy/t,.25,100.);
    }
    for(int i=0;i<a.n;++i)p[i]*=scale/a.d[i];
    for(int j=0;j<m;++j)add(p,alpha[j]-dot(hist[j].y,p)/hist[j].sy,hist[j].s);
}
struct Method {string name;double fixed=0;};
const vector<Method> methods={
    {"GPM0",1.},{"GPM1",1.},{"GPM18",1.8},{"GPM22",2.2},{"GPM25",2.5},
    {"Gate25"},{"BB"},{"AA5"},{"LBFGS8"},{"Profile2"},{"Profile"},{"ProfileCG"},{"DiagCG"}
};
struct Result{
    int it=0,evals=1,curvs=0,reject=0,large=0,proposed=0,restart=0;
    double init_loss=0,loss=0,res=0,seconds=0,alpha_sum=0;
    string status="cap";
    V x;
};
Result solve(const Graph& a,const Method& m,int cap,double tol){
    const string& name=m.name;
    bool aa=name=="AA5",lb=name=="LBFGS8",bb=name=="BB",cg=name=="ProfileCG"||name=="DiagCG";
    bool model=name=="Profile"||name=="Profile2"||cg;
    int n=a.n; Result out;
    auto start=Clock::now();
    State s(n),t(n);
    s.x=a.x0;s.eval(a);
    out.init_loss=s.loss;
    V p(n),oldp(n),base(n),delta(n);
    double prev=0,bb_step=2;
    deque<Hist> h;
    while(out.it<cap&&s.res>tol){
        if(lb){
            for(int i=0;i<n;++i)p[i]=-s.g[i];
            lbfgs(p,a,h);center(p);
        }else if(name=="DiagCG"){
            for(int i=0;i<n;++i)p[i]=-s.g[i]/a.d[i];
            center(p);
        }else{
            bool unshifted=name=="GPM0";
            for(int i=0;i<n;++i)p[i]=atan2(-s.g[i],s.r[i]+(unshifted?0:a.d[i]));
            center(p);
        }
        double slope=dot(s.g,p);
        if(aa){
            if(out.it){
                V y=p;add(y,-1,oldp);
                if(h.size()==5)h.pop_front();
                h.push_back({delta,move(y),0.});
            }
            oldp=p;
            anderson(p,h);
            slope=dot(s.g,p);
            if(slope>=0){p=oldp;slope=dot(s.g,p);h.clear();++out.restart;}
        }
        if(cg){
            double current=-slope;
            if(prev>0){
                double beta=current/prev;
                base=p;add(p,beta,oldp);
                double trial=dot(s.g,p);
                if(trial<-.05*current)slope=trial;
                else {p=base;++out.restart;}
            }
            prev=current;oldp=p;
        }
        double alpha=m.fixed;
        if(model){
            double q=s.curvature(a,p);++out.curvs;
            alpha=q>0?clamp(-slope/q,.05,128.):1.;
            if(name=="Profile2")alpha=min(alpha,2.);
        }else if(bb)alpha=bb_step;
        else if(aa||lb)alpha=1.;
        else if(!m.fixed)alpha=2.5;
        if(alpha>2)++out.proposed;
        bool accepted=false;
        for(int k=0;k<=20;++k){
            for(int i=0;i<n;++i)t.x[i]=s.x[i]+alpha*p[i];
            t.eval(a);++out.evals;
            // Roundoff slack in total loss near a stationary point.
            if(m.fixed||t.loss<=s.loss+1.e-4*alpha*slope+5e-14*a.wsum){
                accepted=true;break;
            }
            ++out.reject;alpha*=.5;
        }
        if(!accepted){out.status="line_fail";break;}
        ++out.it;
        if(alpha>2)++out.large;
        out.alpha_sum+=alpha;
        if(bb||lb||aa)
            for(int i=0;i<n;++i)delta[i]=alpha*p[i];
        if(bb||lb){
            V y=t.g;add(y,-1,s.g);
            double sy=dot(delta,y);
            if(lb&&sy>1e-14*sqrt(dot(delta,delta)*dot(y,y))){
                if(h.size()==8)h.pop_front();
                h.push_back({delta,move(y),sy});
            }
            if(bb){
                double dd=0;
                for(int i=0;i<n;++i)dd+=delta[i]*delta[i]*(a.d[i]+t.r[i]);
                bb_step=sy>0?clamp(dd/sy,.05,128.):2.;
            }
        }
        swap(s,t);
    }
    out.loss=s.loss;out.res=s.res;out.x=move(s.x);
    out.seconds=chrono::duration<double>(Clock::now()-start).count();
    if(out.res<=tol)out.status="ok";
    return out;
}
void report(const Graph& a,const string& tag,int seed,int cap,double tol,int reps){
    double initerr=err(a.x0,a.truth);
    vector<Method> order=methods;
    mt19937 rng(seed);
    for(int rep=0;rep<reps;++rep){
        shuffle(order.begin(),order.end(),rng);
        for(auto m:order){
            auto r=solve(a,m,cap,tol);
            cout<<tag<<','<<a.n<<','<<a.e.size()<<','<<seed<<','<<rep<<','<<m.name
                <<','<<cap<<','<<tol<<','<<r.status<<','<<r.it<<','<<r.evals<<','<<r.curvs
                <<','<<r.reject<<','<<r.proposed<<','<<r.large<<','<<r.restart<<','
                <<r.alpha_sum/max(1,r.it)<<','<<r.res<<','<<r.init_loss/a.wsum<<','<<r.loss/a.wsum
                <<','<<initerr<<','<<err(r.x,a.truth)<<','<<r.seconds<<','<<1e6*r.seconds/max(1,r.it)<<'\n'<<flush;
        }
    }
}
#ifndef SYNC_NO_MAIN
int main(int argc,char**argv){
    if(argc<4){
        cerr<<"usage: sync {random|bipartite|outliers|loop|corridor} N SEED [CAP [TOL [REPS]]]\n"
              "       sync --external PATH TAG [CAP [TOL [REPS]]]\n";
        return 2;
    }
    string type=argv[1];int cap=argc>4?stoi(argv[4]):1200;
    double tol=argc>5?stod(argv[5]):1e-7;int reps=argc>6?stoi(argv[6]):1;
    cout<<setprecision(15)<<"family,n,m,seed,rep,method,cap,tol,status,steps,evals,curvs,reject,proposed_gt2,accepted_gt2,restarts,avg_tau,residual,init_loss,loss,init_rmse,rmse,sec,us_per_step\n";
    if(type=="--external")report(load(argv[2]),argv[3],0,cap,tol,reps);
    else report(synthetic(type,stoi(argv[2]),stoi(argv[3])),type,stoi(argv[3]),cap,tol,reps);
}
#endif
