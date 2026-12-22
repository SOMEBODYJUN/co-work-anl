// One step of rigid 3D Coulomb contact. No compliance, bias, or restitution.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <stdexcept>
#include <vector>
using namespace std;
struct Vec {double n=0,a=0,b=0;};
inline Vec operator+(Vec x,Vec y){return {x.n+y.n,x.a+y.a,x.b+y.b};}
inline Vec operator-(Vec x,Vec y){return {x.n-y.n,x.a-y.a,x.b-y.b};}
inline Vec operator*(double t,Vec x){return {t*x.n,t*x.a,t*x.b};}
inline double dot(Vec x,Vec y){return x.n*y.n+x.a*y.a+x.b*y.b;}
inline double norm(Vec x){return sqrt(dot(x,x));}
inline double tang(Vec x){return sqrt(x.a*x.a+x.b*x.b);}
inline Vec cone(Vec x){
    double t=tang(x);
    if(t<=x.n)return x;
    if(t<=-x.n)return {};
    double h=.5*(t+x.n);
    return {h,x.a*(h/t),x.b*(h/t)};
}
// Implicit de Saxce graph resolvent: clip normal first, then clamp tangential radius.
inline Vec graph(Vec x){
    if(x.n<=0)return {};
    if(x.a*x.a+x.b*x.b<=x.n*x.n)return x;
    double w=x.n/tang(x);
    return {x.n,w*x.a,w*x.b};
}
using State=vector<Vec>;
using Real=vector<double>;
// Padded capacity also supports dense whitened small multibody inputs.
struct Row {
    int i[64],len=0;
    double w[64];
    void put(int id,double v){
        if(id<0||v==0)return;
        if(len>=64)throw runtime_error("J row exceeds 64 nonzero terms");
        i[len]=id;w[len++]=v;
    }
    inline double get(const Real& v) const{
        double sum=0;
        for(int j=0;j<len;++j)sum+=w[j]*v[i[j]];
        return sum;
    }
    inline void add(Real& v,double f) const{
        for(int j=0;j<len;++j)v[i[j]]+=w[j]*f;
    }
    void body(int id,int k,array<double,3> arm,double s){
        // Component k of v + omega cross arm. id=-1 denotes the floor.
        int u=(k+1)%3,t=(k+2)%3;
        put(6*id+k,s);put(6*id+3+u,s*arm[t]);put(6*id+3+t,-s*arm[u]);
    }
};
double pairdot(const Row& x,const Row& y){
    double z=0;
    for(int p=0;p<x.len;p++)for(int q=0;q<y.len;q++)if(x.i[p]==y.i[q])z+=x.w[p]*y.w[q];
    return z;
}
struct Contact {
    Row r[3],dr[3]; // J and J M^-1
    double dn,dt,an,bn;
    inline Vec get(const Real& v) const{return {r[0].get(v),r[1].get(v),r[2].get(v)};}
    inline void add(Real& v,Vec p) const{r[0].add(v,p.n);r[1].add(v,p.a);r[2].add(v,p.b);}
    inline void kick(Real& v,Vec p) const{dr[0].add(v,p.n);dr[1].add(v,p.a);dr[2].add(v,p.b);}
};
struct Scene {
    vector<Contact> C;
    Real mass,freev;
    int bw=0;
    void cube(double m,array<double,6> v){
        for(int i=0;i<6;i++){mass.push_back(i<3?m:m*.04/6);freev.push_back(v[i]);}
    }
    void append(Contact& c){
        for(int j=0;j<3;j++){
            Row& t=c.r[j];
            c.dr[j]=t;
            for(int l=0;l<t.len;l++){
                c.dr[j].w[l]/=mass[t.i[l]];
                for(int k=0;k<t.len;k++)bw=max(bw,t.i[l]-t.i[k]);
            }
        }
        auto A=[&](int i,int j){return pairdot(c.r[i],c.dr[j]);};
        if(!(A(0,0)>0&&A(1,1)>0&&A(2,2)>0))throw runtime_error("degenerate row");
        c.dn=1/A(0,0);
        c.dt=2/(A(1,1)+A(2,2)+hypot(A(1,1)-A(2,2),2*A(1,2)));
        c.an=A(1,0);c.bn=A(2,0);
        C.push_back(c);
    }
    void face(int left,int right,int k,double radius){
        for(double a:{-radius,radius})for(double b:{-radius,radius}){
            array<double,3> r{};
            r[(k+1)%3]=a;r[(k+2)%3]=b;
            Contact c{};
            for(int j=0;j<3;j++){
                Row& t=c.r[j];r[k]=.1;t.body(left,(k+j)%3,r,-1);
                r[k]=-.1;t.body(right,(k+j)%3,r,1);
            }
            append(c);
        }
    }
};
Scene generate(string name,int seed){
    mt19937 engine(seed);
    auto noise=[&](){return 2.*engine()/mt19937::max()-1.;};
    Scene s;
    if(name=="grasp"||name=="slip"){
        for(int i=-1;i<=1;i++){
            double vz=i?.05*noise():-(seed%2?.5:4.)+.1*noise();
            s.cube(i?100:1,{name=="slip"?-i*.011+.003*noise():-i*.08+.02*noise(),.08*noise(),vz,
                .4*noise(),.4*noise(),.4*noise()});
        }
        s.face(0,1,0,.065);s.face(1,2,0,.065);
    }else if(name=="stack"){
        for(int i=0;i<10;i++){
            s.cube(i%2?100:1,{.04*noise()+(i==9?(seed%2?.16:.75):0),.04*noise(),
                   -9.81/60+.02*noise(),.12*noise(),.12*noise(),.12*noise()});
            s.face(i-1,i,2,.098);
        }
    }else if(name=="jam"){
        for(int j=0;j<3;j++)for(int i=0;i<4;i++){
            int h=4*j+i;
            s.cube(i==0||i==3?100:1,{(i==0?.12:i==3?-.12:0)+.015*noise(),
                   .065*noise()+(h==9?(seed%2?.25:1.5):0),-9.81/60+.03*noise(),
                   .25*noise(),.25*noise(),.25*noise()});
            s.face(max(-1,h-4),h,2,.093);
            if(i)s.face(h-1,h,0,.093);
        }
    }else if(name=="import"){
        int n,m; cin>>n>>m;
        if(!cin||n<=0||m<=0)throw runtime_error("invalid input size");
        s.mass.resize(n);s.freev.resize(n);
        for(double& d:s.mass){cin>>d;if(!(d>0))throw runtime_error("invalid mass");}
        for(double& d:s.freev)cin>>d;
        for(int h=0;h<m;h++){
            Contact c{};
            for(Row& r:c.r)for(int j=0;j<n;j++){
                double x;if(!(cin>>x))throw runtime_error("missing J");r.put(j,x);
            }
            s.append(c);
        }
    }else throw runtime_error("unknown scene");
    return s;
}
void dump(const Scene& s){
    for(auto& c:s.C)for(auto& r:c.r){
        for(auto& d:s.C)for(auto& t:d.dr)printf("%.17g ",pairdot(r,t));
        printf("%.17g\n",r.get(s.freev));
    }
}
#ifdef EXPORT_ONLY
int main(int, char** argv){dump(generate(argv[2],atoi(argv[3])));}
#else
// SPD band factor. All diagonal entries store 1/L_ii.
struct Band {
    int n,w;
    Real a;
    double& entry(int i,int j){return a[i*(w+1)+i-j];}
    Band(const Scene& s,double tau):n(s.mass.size()),w(s.bw),a(n*(w+1)){
        for(int i=0;i<n;i++)entry(i,i)=s.mass[i];
        for(const auto& c:s.C)for(auto& r:c.r)
            for(int p=0;p<r.len;p++)for(int q=0;q<r.len;q++)if(r.i[p]>=r.i[q])
                entry(r.i[p],r.i[q])+=tau*r.w[p]*r.w[q];
        for(int i=0;i<n;i++)for(int j=max(i-w,0);j<=i;j++){
            double v=entry(i,j);
            for(int k=max(i-w,0);k<j;k++)v-=entry(i,k)*entry(j,k);
            entry(i,j)=i==j?1./sqrt(v):v*entry(j,j);
        }
    }
    void solve(Real& b){
        for(int i=0;i<n;i++){
            double v=b[i];
            for(int j=max(i-w,0);j<i;j++)v-=entry(i,j)*b[j];
            b[i]=v*entry(i,i);
        }
        for(int i=n-1;i>=0;i--){
            b[i]*=entry(i,i);
            for(int j=max(i-w,0);j<i;j++)b[j]-=entry(i,j)*b[i];
        }
    }
};
struct Score {
    double natural=0,penetration=0,comp=0,friction=0,infeasible=0;
    int sliding=0,open=0;
};
Score score(const Scene& s,const State& x){
    Real v=s.freev;
    for(size_t j=0;j<x.size();j++)s.C[j].kick(v,x[j]);
    Score out;
    double normal=0;
    for(size_t j=0;j<x.size();j++){
        const auto& c=s.C[j];
        Vec p=x[j],u=c.get(v);
        double t=tang(u);
        Vec y=cone(p-c.dn*Vec{u.n+t,u.a,u.b});
        out.natural=max(out.natural,norm(y-p)/c.dn);
        out.penetration=max(out.penetration,-u.n);
        out.sliding+=p.n>1e-4 && t>1e-4;
        out.open+=u.n>1e-4;
        out.infeasible=max(out.infeasible,tang(p)-p.n);
        out.comp+=abs(p.n*u.n);
        out.friction+=abs(p.n*t+p.a*u.a+p.b*u.b);
        normal+=p.n;
        if(!isfinite(norm(p)+norm(u)))out.natural=1e100;
    }
    out.comp/=max(1e-30,normal);
    out.friction/=max(1e-30,normal);
    return out;
}
void sweep(const Scene& s,State& x,Real& v,double omega){
    for(size_t j=0;j<x.size();j++){
        auto& c=s.C[j];Vec p=x[j],u=c.get(v);
        double h=max(0.,p.n-omega*c.dn*u.n);
        Vec y={h,p.a-omega*c.dt*(u.a+c.an*(h-p.n)),
                p.b-omega*c.dt*(u.b+c.bn*(h-p.n))};
        double t=tang(y);
        if(t>h){y.a*=h/t;y.b*=h/t;}
        c.kick(v,y-p);
        x[j]=y;
    }
}
static double inner(const State& a,const State& b){
    double sum=0;
    for(size_t i=0;i<a.size();i++)sum+=dot(a[i],b[i]);
    return sum;
}
// Type-II AA with rolling secants and relative Tikhonov regularization.
struct Anderson {
    State D[5],R[5],px,pr;
    int k=0;
    double gram[5][5]{};
    double next(State& z,const State& r,double cap,bool adapt){
        double omega=adapt?1.:cap;
        if(k){
            int h=(k-1)%5;
            D[h].resize(z.size());R[h].resize(z.size());
            for(size_t i=0;i<z.size();i++){D[h][i]=z[i]-px[i];R[h][i]=r[i]-pr[i];}
            for(int j=0;j<min(k,5);j++)gram[h][j]=gram[j][h]=inner(R[h],R[j]);
        }
        if(adapt&&k){
            int h=(k-1)%5;
            omega=clamp(-inner(D[h],R[h])/(inner(R[h],R[h])+1e-30),1.,cap);
        }
        int m=min(k++,5);
        px=z;pr=r;
        double G[5][6]{},tr=0;
        for(int i=0;i<m;i++){
            for(int j=i;j<m;j++)G[i][j]=G[j][i]=gram[i][j];
            tr+=G[i][i];G[i][m]=inner(R[i],r);
        }
        for(int j=0;j<m;j++){
            G[j][j]+=1e-9*tr+1e-30;
            for(int i=j+1;i<m;i++){
                double q=G[i][j]/G[j][j];
                for(int h=j+1;h<=m;h++)G[i][h]-=q*G[j][h];
            }
        }
        for(int i=m-1;i>=0;i--){
            for(int j=i+1;j<m;j++)G[i][m]-=G[i][j]*G[j][m];
            G[i][m]/=G[i][i];
        }
        for(size_t j=0;j<z.size();j++){
            z[j]=z[j]+omega*r[j];
            for(int i=0;i<m;i++)z[j]=z[j]-G[i][m]*(D[i][j]+omega*R[i][j]);
        }
        return omega;
    }
};
struct Method {string name; double omega; bool pgs=false,aa=false,adaptive=false,guard=false,implicit=false; int period=1;};
struct Result{
    double us=0;
    Score h;
    int it=0,high=0,restart=0;
    double b50=-1,b200=-1,b1000=-1;
};
using Clock=chrono::steady_clock;
Result solve(const Scene& s,const Method& meth,double tau,int budget,double tol,State* witness=nullptr){
    auto t0=Clock::now();
    Result out;
    int m=s.C.size();
    State x(m),r(meth.pgs?0:m),z(r.size()),prev(meth.adaptive&&!meth.aa?m:0);
    Real v=s.freev,p=meth.pgs?Real{}:v;
    for(size_t i=0;i<p.size();i++)p[i]*=s.mass[i];
    Anderson aa;
    double alpha=1,prior=0;
    vector<Band> B;
    if(!meth.pgs)B.emplace_back(s,tau);
    for(int k=1;k<=budget;k++){
        if(meth.pgs)sweep(s,x,v,meth.omega);
        else{
            v=p;
            for(int i=0;i<m;i++)s.C[i].add(v,z[i]);
            B[0].solve(v);
            for(int i=0;i<m;i++){
                Vec q=tau*s.C[i].get(v),y=z[i]-q;
                x[i]=meth.implicit?graph(y-q):cone(y-q-Vec{tang(q),0,0});
                r[i]=x[i]-y;
            }
        }
        if(k%10==0||k==budget){
            out.h=score(s,x);
            out.it=k;
            if(k<=50)out.b50=out.h.natural;
            if(k<=200)out.b200=out.h.natural;
            if(k<=1000)out.b1000=out.h.natural;
            if(out.h.natural<=tol||out.h.natural>1e12||k==budget)break;
        }
        if(meth.pgs)continue;
        if(meth.aa&&(meth.period==1||(k>=10&&(k-10)%meth.period==0))){
            double a=aa.next(z,r,meth.omega,meth.adaptive);
            out.high+=a>2;
            if(meth.guard&&a>2){prior=inner(r,r);alpha=a;}
            continue;
        }
        if(meth.aa&&meth.guard&&alpha>2&&inner(r,r)>16*prior){
            for(int i=0;i<m;i++)z[i]=aa.px[i]+aa.pr[i];
            aa.k=0;alpha=1;out.restart++;continue;
        }
        if(meth.aa)alpha=1;else if(meth.adaptive){
            double num=0,den=0,res=0;
            for(int i=0;i<m;i++){
                Vec diff=prev[i]-r[i];
                num+=dot(prev[i],diff);den+=dot(diff,diff);
                res+=dot(r[i],r[i]);
            }
            if(meth.guard&&alpha>1.8&&res>4*prior){
                for(int i=0;i<m;i++)z[i]=z[i]+(1-alpha)*prev[i];
                alpha=1;out.restart++;continue;
            }
            alpha=den>0?clamp(alpha*num/den,.5,meth.omega):1.;
            prior=res;prev=r;
        }else alpha=meth.omega;
        out.high+=(alpha>2);
        for(int i=0;i<m;i++)z[i]=z[i]+alpha*r[i];
    }
    out.us=chrono::duration<double,micro>(Clock::now()-t0).count();
    if(witness)*witness=x;
    return out;
}
vector<Method> methods={
    {"PGS",1,true},{"SOR14",1.4,true},{"SOR17",1.7,true},{"SOR19",1.9,true},
    {"DR",1},{"DR18",1.8},{"DR22",2.2},{"AA5",1,false,true},
    {"BB2cap",1.99,false,false,true},{"BBfree",16,false,false,true},
    {"BBguard",16,false,false,true,true},
    {"IDR",1,false,false,false,false,true},
    {"IAA5",1,false,true,false,false,true},
    {"IDR22",2.2,false,false,false,false,true},
    {"PIAA1",1,false,true,false,false,true,3},
    {"PIAA2",1.99,false,true,true,false,true,3},
    {"PIAA35",3.5,false,true,true,false,true,3},
    {"Safe",3.5,false,true,true,true,true,3},
    {"SafeExplicit",3.5,false,true,true,true,false,3},
    {"PIAA22",2.2,false,true,false,false,true,3},
    {"PIAA18",1.8,false,true,false,false,true,3}
};
int main(int argc,char** argv){
    if(argc==6&&string(argv[1])=="--witness"){
        Scene s=generate(argv[2],atoi(argv[3]));
        for(auto& m:methods)if(m.name==argv[4]){
            State x;solve(s,m,atof(argv[5]),2000,1e-5,&x);
            for(auto p:x)printf("%.17g %.17g %.17g\n",p.n,p.a,p.b);
            return 0;
        }
        return 2;
    }
    if(argc==4&&string(argv[1])=="--batch"){
        int n=atoi(argv[2]),runs=atoi(argv[3]);
        if(n<1||runs<1)return 2;
        vector<Scene> scenes;
        for(int i=0;i<n;i++)scenes.push_back(generate("stack",6+i%24));
        for(auto& m:methods)if(m.name=="Safe"||m.name=="AA5"||m.name=="IAA5"){
            for(int rep=0;rep<runs;rep++){
                int ok=0,steps=0;
                auto t=Clock::now();
#ifdef _OPENMP
                #pragma omp parallel for schedule(static) reduction(+:ok,steps)
#endif
                for(int i=0;i<n;i++){
                    auto a=solve(scenes[i],m,1600,2000,1e-5);
                    ok+=a.h.natural<=1e-5;steps+=a.it;
                }
                printf("%s,%d,%d,%d,%.3f\n",m.name.c_str(),rep,ok,steps,
                       chrono::duration<double,milli>(Clock::now()-t).count());
            }
        }
        return 0;
    }
    if(argc==4&&string(argv[1])=="--export"){dump(generate(argv[2],atoi(argv[3])));return 0;}
    if(argc<2){cerr<<"usage: ./contact grasp|slip|stack|jam|--import [seeds tau budget repeats tol start]\n";return 2;}
    string name=argv[1];
    if(name=="--import")name="import";
    int count=argc>2?atoi(argv[2]):1;
    double tau=argc>3?atof(argv[3]):25;
    int budget=argc>4?atoi(argv[4]):2000,reps=argc>5?atoi(argv[5]):1;
    double tol=argc>6?atof(argv[6]):1e-5;
    int start=argc>7?atoi(argv[7]):0;
    if(count<=0||!(tau>0)||budget<=0||reps<=0||!(tol>0))return 2;
    puts("scene,seed,method,tau,it,ok,us,high,restart,r50,r200,r1000,natural,penetration,complementarity,dissipation,cone,sliding,open");
    for(int seed=start;seed<start+count;seed++){
        Scene s=generate(name,seed);
        mt19937 engine(358+seed);
        vector<int> order(methods.size());iota(order.begin(),order.end(),0);
        vector<vector<Result>> trials(methods.size());
        for(int rep=0;rep<reps;rep++){
            shuffle(order.begin(),order.end(),engine);
            for(int j:order)trials[j].push_back(solve(s,methods[j],tau,budget,tol));
        }
        for(size_t j=0;j<methods.size();j++){
            auto& batch=trials[j];
            sort(batch.begin(),batch.end(),[](auto a,auto b){return a.us<b.us;});
            auto o=batch[reps/2];auto h=o.h;
            printf("%s,%d,%s,%g,%d,%d,%.3f,%d,%d,%.5g,%.5g,%.5g,%.5g,%.5g,%.5g,%.5g,%.4g,%d,%d\n",
                name.c_str(),seed,methods[j].name.c_str(),tau,o.it,h.natural<=tol,o.us,o.high,o.restart,
                o.b50,o.b200,o.b1000,h.natural,h.penetration,h.comp,h.friction,h.infeasible,h.sliding,h.open);
        }
    }
}
#endif
