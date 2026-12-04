/* Native QPALM replay harness. QPALM and LADEL are built from their
 * upstream LGPL-licensed sources. See those repositories for attribution
 * and license terms. The upstream solver source is not redistributed here.
 */
#include <qpalm.h>
#include <math.h>
#include <string.h>
#include <stdio.h>

#ifdef DD_EXPERIMENT
static c_float dd_schur_inverse, dd_transpose_inverse, dd_hessian_inverse;
static c_float dd_kappa;
static c_int dd_enabled;
static c_int dd_new_acceptances, dd_attempts, dd_positive_margin;
static c_float dd_min_ratio, dd_max_delta;

c_int qpalm_try_dd(QPALMWorkspace *work) {
    if (!dd_enabled || !work->settings->proximal || work->settings->nonconvex || work->settings->scaling)
        return 0;
    c_float smin = INFINITY;
    c_float E2=0., s2=0.;
    const c_float gamma = work->gamma;
    if (!isfinite(gamma) || gamma <= 0.) return 0;
    for (c_int i=0;i<work->data->m;i++) {
        c_float sigma = work->sigma[i];
        if (!isfinite(sigma) || sigma <= 0.) return 0;
        smin = fmin(smin,sigma);
        s2 += sigma*work->pri_res[i]*work->pri_res[i];
    }
    const c_float bb = dd_schur_inverse/smin;
    const c_float ab = dd_schur_inverse*dd_transpose_inverse/sqrt(gamma*smin);
    const c_float aa = (dd_hessian_inverse + dd_schur_inverse*dd_transpose_inverse*dd_transpose_inverse)/gamma;
    const c_float ell = 0.5*(aa+bb + hypot(aa-bb,2*ab));
    const c_float delta = hypot(1.,ell)-ell/dd_kappa;
    dd_attempts++;
    if (!isfinite(delta) || delta <= 0.) return 0;
    dd_positive_margin++;
    dd_max_delta = fmax(dd_max_delta,delta);
    for (c_int i=0;i<work->data->n;i++) {
        const c_float d = work->dphi[i];
        const c_float kkt = d-(work->x[i]-work->x0[i])/gamma;
        E2 += gamma*d*d;
        s2 += gamma*kkt*kkt;
    }
    if (!isfinite(E2) || !isfinite(s2)) return 0;
    if (s2 > 0.) dd_min_ratio = fmin(dd_min_ratio,sqrt(E2/s2));
    if (E2 <= delta*delta*s2) {
        dd_new_acceptances++;
        return 1;
    }
    return 0;
}
#endif

static solver_sparse *from_csc(
    c_int m, c_int n, c_int nz, const c_int *indptr, const c_int *indices,
    const c_float *values, c_int sym)
{
    solver_sparse *X=ladel_sparse_alloc(m,n,nz,sym,TRUE,FALSE);
    memcpy(X->p,indptr,(n+1)*sizeof(c_int));
    memcpy(X->i,indices,nz*sizeof(c_int));
    memcpy(X->x,values,nz*sizeof(c_float));
    return X;
}

int run_native(
    c_int n, c_int m, const c_int *Pp, const c_int *Pi, const c_float *Px,
    const c_int *Ap, const c_int *Ai, const c_float *Ax,
    const c_float *q,const c_float *l,const c_float *u,
    const c_float *x0,const c_float *y0,
    c_float hinv,c_float ainv,c_float sinv,c_float kappa,
    c_float *x,c_float *y,c_float *out
) {
    QPALMSettings settings;
    qpalm_set_default_settings(&settings);
    settings.verbose=0; settings.scaling=0; settings.warm_start=1;
    settings.eps_abs=1.e-7; settings.eps_rel=0.;
    settings.max_iter=50000;
#ifdef DD_EXPERIMENT
    dd_hessian_inverse=hinv; dd_transpose_inverse=ainv; dd_schur_inverse=sinv;
    dd_kappa=kappa; dd_enabled=kappa>0; dd_new_acceptances=0;
    dd_attempts=dd_positive_margin=0; dd_min_ratio=INFINITY; dd_max_delta=0.;
#endif
    QPALMData data = {0};
    data.n=n; data.m=m; data.q=(c_float*)q; data.bmin=(c_float*)l; data.bmax=(c_float*)u;
    data.Q=from_csc(n,n,Pp[n],Pp,Pi,Px,UPPER);
    data.A=from_csc(m,n,Ap[n],Ap,Ai,Ax,UNSYMMETRIC);
    QPALMWorkspace *work=qpalm_setup(&data,&settings);
    if (!work) return -1000;
    qpalm_warm_start(work,x0,y0);
    qpalm_solve(work);
    memcpy(x,work->solution->x,n*sizeof(c_float));
    memcpy(y,work->solution->y,m*sizeof(c_float));
    out[0]=work->info->iter;
    out[1]=work->info->iter_out;
    out[2]=work->info->pri_res_norm;
    out[3]=work->info->dua_res_norm;
    out[4]=work->info->solve_time;
    out[5]=work->info->objective;
    out[6]=work->gamma;
    out[7]=work->sigma[0];
#ifdef DD_EXPERIMENT
    out[8]=dd_new_acceptances;
    out[9]=dd_attempts;
    out[10]=dd_positive_margin;
    out[11]=dd_min_ratio;
    out[12]=dd_max_delta;
#endif
    int status=work->info->status_val;
    qpalm_cleanup(work);
    ladel_sparse_free(data.Q);
    ladel_sparse_free(data.A);
    return status;
}
