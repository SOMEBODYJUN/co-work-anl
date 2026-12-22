// Independent diagnostics; no reference information is passed to solve().
#define SYNC_NO_MAIN
#include "sync.cpp"
void check(bool ok,const string& msg){if(!ok)throw runtime_error(msg);}
void invariance(const string& family){
    Graph a=synthetic(family,800,73),b=a;
    V rot(a.n),p(a.n);
    for(int i=0;i<a.n;++i){
        p[i]=cos(i*.87);rot[i]=2*sin(.5*i);
        b.x0[i]+=rot[i]+1.2;b.truth[i]+=rot[i];
    }
    for(auto& e:b.e){
        C c=polar(1.,rot[e.j]-rot[e.i])*C(e.wr,e.wi);
        e.wr=c.real();e.wi=c.imag();
    }
    center(p);
    State s(a.n),l(a.n),r(a.n);
    s.x=l.x=r.x=a.x0;
    const double eps=1.e-5;
    add(l.x,-eps,p);add(r.x,eps,p);
    s.eval(a);l.eval(a);r.eval(a);
    double fp=(r.loss-l.loss)/(2*eps);
    double fpp=(dot(r.g,p)-dot(l.g,p))/(2*eps);
    check(abs(sum(s.g))<1e-11*a.wsum,"gauge not null");
    check(abs(fp-dot(s.g,p))<1e-8*a.wsum,"gradient mismatch");
    check(abs(fpp-s.curvature(a,p))<1e-8*a.wsum,"Hessian mismatch");
    for(auto& m:methods){
        // Fixed short trajectory, before chaotic divergence or near-tolerance resets.
        Result u=solve(a,m,4,1e-12),v=solve(b,m,4,1e-12);
        add(v.x,-1,rot);
        check(err(u.x,v.x)<1e-8,"equivariance mismatch "+family+" "+m.name);
    }
    for(auto name:{"Profile","ProfileCG","DiagCG"}){
        Result u=solve(a,{name},1000,1e-7),v=solve(b,{name},1000,1e-7);
        add(v.x,-1,rot);
        check(err(u.x,v.x)<1e-5,"final mismatch "+family+" "+name);
    }
}
// First accepted direction and three comparison steps, all evaluated offline.
// A + tau B = <z_ref, z + tau i z p>; ||z||^2 = n.
void probe(const string& family,int n,int seed){
    Graph a=synthetic(family,n,seed);
    auto ref=solve(a,{"DiagCG"},3000,1e-10);
    check(ref.status=="ok","probe reference failed");
    State s(n);s.x=a.x0;s.eval(a);
    V p(n);
    for(int i=0;i<n;++i)p[i]=atan2(-s.g[i],s.r[i]+a.d[i]);
    double raw_mean=sum(p)/n;
    center(p);
    auto u=solve(a,{"Profile"},1,1e-12);
    V test=s.x;add(test,u.alpha_sum,p);check(err(test,u.x)<1e-10,"replay failed");
    C A=0.,B=0.;
    for(int i=0;i<n;++i){
        C q=polar(1.,s.x[i]-ref.x[i]);
        A+=q;B+=C(0,p[i])*q;
    }
    double d=dot(p,p),ab=real(conj(A)*B),hprime=-2*ab/(abs(A)*d);
    double initial=pow(err(s.x,ref.x),2)*n;
    auto dh=[&](double tau){
        return -2*tau*(2*ab+tau*norm(B))/((abs(A+tau*B)+abs(A))*d);
    };
    check(dh(1)>=dh(2)*.5-1e-9,"affine H is not concave");
    check(abs(hprime-(dh(1e-4)-dh(-1e-4))/2e-4)<1e-7,"affine H derivative");
    for(double tau:{1.,2.,2.5,u.alpha_sum}){
        V y=s.x;add(y,tau,p);
        C align=0.;for(double pi_:p)align+=polar(1.,tau*pi_);
        double chord=pow(err(y,ref.x),2)*n;
        double affine=initial+(tau*tau+dh(tau))*d;
        cout<<family<<','<<n<<','<<seed<<','<<ref.res<<','<<u.alpha_sum<<','
            <<hprime<<','<<tau<<','<<dh(tau)<<','<<affine/initial<<','<<chord/initial<<','<<raw_mean<<','<<arg(align)<<','<<atan2(tau*sum(p),double(n))<<'\n';
    }
}
int main(){
    cout<<setprecision(14)<<"family,n,seed,proxy_residual,step,hprime0,tau,h_delta,affine_d2_ratio,manifold_d2_ratio,raw_mean,manifold_phase,affine_phase\n";
    for(string family:{"random","outliers","bipartite","loop","corridor"}){
        invariance(family);
        for(int seed:{11,29,47,71,97})probe(family,10000,seed);
    }
    cerr<<"Directional derivatives, equivariance, affine H and replay checks passed.\n";
}
