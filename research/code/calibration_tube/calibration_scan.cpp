// Optional optimized CPU kernels. All oracles use exactly the same outer Newton driver.
// g++ -O3 -march=native -fopenmp-simd -fPIC -std=c++17 -shared calibration_scan.cpp -o calibration_scan.so
#include <algorithm>
#include <cmath>
#include <cstdint>
#if defined(__AVX512F__) && defined(__AVX512VL__)
#include <immintrin.h>
#endif

namespace {
constexpr int dim = 14;
constexpr int chunk = 512;
constexpr double offset[3] = {0.5, 1., 2.};

inline double dot(const double *a, const double *b) {
    double s = 0.;
    #pragma omp simd reduction(+:s)
    for (int j = 0; j < dim; ++j) s += a[j] * b[j];
    return s;
}

inline void change(const double *a, double score, int8_t &old, double *H, double *c, int64_t &nchange) {
    int next = int(score >= -0.5) + int(score > 1.);
    if (old == next) return;
    double dc = offset[next] - offset[int(old)];
    double dh = double(next == 1) - double(old == 1);
    for (int j = 0; j < dim; ++j) {
        c[j] += dc * a[j];
        double d = dh * a[j];
        #pragma omp simd
        for (int k = 0; k < dim; ++k) H[j * dim + k] += d * a[k];
    }
    old = int8_t(next);
    ++nchange;
}

// Vectorizable short scalar checks with a compact list for the next stage.
inline int select(const double *deadlines, double clock, int begin, int end, int *out) {
    int count = 0;
#if defined(__AVX512F__) && defined(__AVX512VL__)
    const __m512d time = _mm512_set1_pd(clock);
    const __m256i seq = _mm256_setr_epi32(0,1,2,3,4,5,6,7);
    for (; begin + 8 <= end; begin += 8) {
        __mmask8 mask = _mm512_cmp_pd_mask(_mm512_loadu_pd(deadlines + begin), time, _CMP_LE_OQ);
        if (mask) {
            _mm256_mask_compressstoreu_epi32(out + count, mask, _mm256_add_epi32(seq, _mm256_set1_epi32(begin)));
            count += __builtin_popcount(mask);
        }
    }
#endif
    for (int k = begin; k < end; k += 8) {
        int limit = std::min(k + 8, end);
        unsigned mask = 0;
        #pragma omp simd reduction(|:mask)
        for (int j = k; j < limit; ++j) mask |= unsigned(deadlines[j] <= clock) << unsigned(j - k);
        while (mask) {
            out[count++] = k + __builtin_ctz(mask);
            mask &= mask - 1;
        }
    }
    return count;
}
}

extern "C" void scan_scores(int n, const double *A, const double *y, int8_t *code,
                            double *H, double *c, int64_t *stats) {
    for (int i = 0; i < n; ++i) {
        const double *a = A + i * dim;
        change(a, dot(a, y), code[i], H, c, stats[1]);
    }
    stats[0] += n;
}

extern "C" void scan_deadlines(int n, const double *A, const double *y, int8_t *code,
                               double *H, double *c, int64_t *stats, double clock,
                               double pad, double *deadlines, const double *inverse_norm) {
    int ids[chunk];
    for (int lo = 0; lo < n; lo += chunk) {
        int count = select(deadlines, clock, lo, std::min(n, lo + chunk), ids);
        for (int k = 0; k < count; ++k) {
            int i = ids[k];
            const double *a = A + i * dim;
            double s = dot(a, y);
            deadlines[i] = clock + (std::min(std::abs(s + .5), std::abs(s - 1.)) * inverse_norm[i] - pad);
            change(a, s, code[i], H, c, stats[1]);
        }
        stats[0] += count;
    }
}
