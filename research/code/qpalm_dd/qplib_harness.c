/* QPLIB harness for the separately built, upstream LGPL-licensed QPALM and LADEL. */
#include <math.h>
#include <qpalm.h>
#include <stdio.h>
#include <stdlib.h>

int dd_probe;
int dd_newton_steps;
int dd_guard_fallbacks;
int dd_admits_early;
double dd_m, dd_M;

int main(int argc, char **argv) {
    if (argc != 5) return 2;
    dd_probe = atoi(argv[1]);
    FILE *source = fopen(argv[2], "r");
    if (!source) return 3;
    size_t n, nz;
    double c;
    if (fscanf(source, "%zu%zu%lf%lf%lf", &n, &nz, &dd_m, &dd_M, &c) != 5) return 4;
    QPALMSettings settings;
    qpalm_set_default_settings(&settings);
    settings.verbose = FALSE;
    settings.scaling = 0;
    settings.nonconvex = FALSE;
    settings.proximal = TRUE;
    settings.gamma_init = settings.gamma_max = strtod(argv[3], NULL);
    settings.sigma_init = settings.sigma_max = strtod(argv[4], NULL);
    settings.eps_abs = 1e-8;
    settings.eps_rel = 0;
    settings.max_iter = 10000;
    settings.inner_max_iter = 1000;
    settings.time_limit = 20;
    QPALMData data = {
        .n = n, .m = n, .c = c,
        .A = ladel_sparse_alloc(n, n, n, UNSYMMETRIC, TRUE, FALSE),
        .Q = ladel_sparse_alloc(n, n, nz, UPPER, TRUE, FALSE),
        .q = calloc(n, sizeof(c_float)),
        .bmin = calloc(n, sizeof(c_float)),
        .bmax = calloc(n, sizeof(c_float)),
    };
    c_int token = 0;
    for (size_t j = 0; j < n; ++j) {
        data.A->p[j] = j;
        data.A->i[j] = j;
        data.A->x[j] = 1;
        data.Q->p[j] = token;
        size_t count;
        if (fscanf(source, "%zu", &count) != 1) return 4;
        for (size_t k=0; k<count; ++k) {
            if(fscanf(source, "%lld%lf", &data.Q->i[token], &data.Q->x[token]) != 2) return 4;
            ++token;
        }
    }
    data.A->p[n] = n; data.Q->p[n] = token;
    for(size_t j = 0; j<n; ++j)
        if(fscanf(source,"%lf%lf%lf", &data.q[j], &data.bmin[j], &data.bmax[j]) != 3) return 4;
    fclose(source);
    double squared_dist = 0;
    for(size_t j=0; j<n; ++j) {
        double projection = fmin(fmax(0, data.bmin[j]), data.bmax[j]);
        squared_dist += projection * projection;
    }
    settings.sigma_init *= fmax(1, .5 * squared_dist);
    QPALMWorkspace *work = qpalm_setup(&data, &settings);
    if (!work) return 5;
    qpalm_solve(work);
    double kkt = 0, objective = c;
    c_float *x = work->solution->x, *y = work->solution->y;
    double *qx = calloc(n, sizeof(double));
    if (!qx) return 6;
    for (size_t j=0; j<n; ++j) {
        for(c_int k=data.Q->p[j]; k<data.Q->p[j+1]; ++k) {
            c_int i = data.Q->i[k];
            qx[i] += data.Q->x[k] * x[j];
            if(i != j) qx[j] += data.Q->x[k] * x[i];
        }
    }
    for(size_t j=0; j<n; ++j) {
        if (!isfinite(x[j]) || !isfinite(y[j])) return 6;
        double projection = fmin(fmax(x[j] + y[j], data.bmin[j]), data.bmax[j]);
        kkt = fmax(kkt, fmax(fabs(x[j] - projection), fabs(qx[j] + data.q[j] + y[j])));
        objective += (.5*qx[j] + data.q[j]) * x[j];
    }
    double sig_min = work->sigma[0], sig_max = work->sigma[0];
    for(size_t i=1;i<n;++i) {
        sig_min = fmin(sig_min, work->sigma[i]);
        sig_max = fmax(sig_max, work->sigma[i]);
    }
    if (sig_min != settings.sigma_max || sig_max != settings.sigma_max) return 7;
    printf("%s n=%zu m=%.7g gamma=%g sigma=(%g,%g) status=%lld newton=%d outer=%lld "
           "fallback=%d early=%d KKT=%.5g objective=%.10g setup=%.6g elapsed=%.6g\n",
           dd_probe ? "dd " : "base", n, dd_m, work->gamma, sig_min, sig_max,
           work->info->status_val, dd_newton_steps, work->info->iter_out, dd_guard_fallbacks,
           dd_admits_early, kkt, objective, work->info->setup_time, work->info->solve_time);
    free(qx); qpalm_cleanup(work);
    ladel_sparse_free(data.A); ladel_sparse_free(data.Q);
    free(data.q); free(data.bmin); free(data.bmax);
    return 0;
}
