/* Sweep harness for the separately built, upstream LGPL-licensed QPALM and LADEL. */
#include <math.h>
#include <qpalm.h>
#include <stdio.h>
#include <stdlib.h>

int dd_probe;
int dd_newton_steps;
int dd_guard_fallbacks;
int dd_admits_early;
double dd_beta;

int main(int argc, char **argv) {
    if (argc != 8) return 2;
    dd_probe = atoi(argv[1]);
    c_int n = atoi(argv[2]);
    dd_beta = strtod(argv[3], NULL);
    double amplitude = strtod(argv[4], NULL);
    double gamma = strtod(argv[5], NULL);
    double sigma = strtod(argv[6], NULL);
    unsigned int seed = (unsigned int)atoi(argv[7]);
    QPALMSettings settings;
    qpalm_set_default_settings(&settings);
    settings.verbose = FALSE;
    settings.scaling = 0;
    settings.nonconvex = FALSE;
    settings.proximal = TRUE;
    settings.gamma_init = settings.gamma_max = gamma;
    settings.sigma_init = settings.sigma_max = sigma;
    settings.eps_abs = 1e-8;
    settings.eps_rel = 0;
    settings.max_iter = 10000;
    settings.inner_max_iter = 1000;

    QPALMData data = {
        .n = n, .m = n,
        .A = ladel_sparse_alloc(n, n, n, UNSYMMETRIC, TRUE, FALSE),
        .Q = ladel_sparse_alloc(n, n, 2*n - 1, UPPER, TRUE, FALSE),
        .q = calloc(n, sizeof(c_float)),
        .bmin = calloc(n, sizeof(c_float)),
        .bmax = calloc(n, sizeof(c_float)),
    };
    c_int index = 0;
    for (c_int j = 0; j < n; ++j) {
        data.A->p[j] = j;
        data.A->i[j] = j;
        data.A->x[j] = 1;
        data.Q->p[j] = index;
        if (j > 0) {
            data.Q->i[index] = j - 1;
            data.Q->x[index++] = -dd_beta;
        }
        data.Q->i[index] = j;
        data.Q->x[index++] = 1 + (j == 0 || j == n-1 ? dd_beta : 2*dd_beta);
        double noise = (double)rand_r(&seed) / RAND_MAX - 0.5;
        data.q[j] = -amplitude * (sin(0.03*j)+0.8*sin(0.11*j+0.3)+0.5*noise);
        data.bmin[j] = -1;
        data.bmax[j] = 1;
    }
    data.A->p[n] = n;
    data.Q->p[n] = index;
    QPALMWorkspace *work = qpalm_setup(&data, &settings);
    if (!work) return 3;
    qpalm_solve(work);
    double kkt = 0;
    c_float *x = work->solution->x, *y = work->solution->y;
    for(c_int j = 0; j < n; ++j) {
        double proj = fmin(fmax(x[j] + y[j], -1), 1);
        double stat = data.q[j] + data.Q->x[data.Q->p[j+1]-1] * x[j] + y[j];
        if(j > 0) stat -= dd_beta * x[j-1];
        if(j+1 < n) stat -= dd_beta * x[j+1];
        kkt = fmax(kkt, fmax(fabs(x[j] - proj), fabs(stat)));
    }
    printf("%s n=%lld beta=%.3g amplitude=%.3g gamma=%.3g sigma=%.3g status=%lld newton=%d "
           "outer=%lld fallback=%d early=%d KKT=%.5g elapsed=%.7g\n",
           dd_probe ? "dd " : "base", n, dd_beta, amplitude, gamma, sigma,
           work->info->status_val, dd_newton_steps, work->info->iter_out, dd_guard_fallbacks,
           dd_admits_early, kkt, work->info->solve_time);
    qpalm_cleanup(work);
    ladel_sparse_free(data.A);
    ladel_sparse_free(data.Q);
    free(data.q);
    free(data.bmin);
    free(data.bmax);
    return 0;
}
