/* Exact count of NBC sets, by size, of the matroid of degree-two feature vectors
 * phi(x) = (1, x_i, x_i x_j) of the points x of {-1,1}^n. Their total is T_n, the
 * number of regions of the central arrangement with these normals (Zaslavsky and
 * Whitney), which is the number of Boolean functions sign(p(x)) with p multilinear
 * of degree <= 2 and nonzero on the cube.
 *
 * Recursion over the points in a fixed order: f(i, S) = 0 if some point j >= i
 * lies in span(S); f(N, S) = 1; otherwise f(i, S) = f(i+1, S) + f(i+1, S + {i}).
 * The leaves are the sets S that are independent and contain no set C \ max C
 * (C a circuit), i.e. NBC sets for the reversed order. Their number by size is
 * the sequence of unsigned Whitney numbers, which does not depend on the order;
 * an optional seed shuffles the order as a consistency check.
 *
 * Arithmetic is modulo p = 2^61 - 1. The vectors have entries +-1 and length
 * m <= 16 for n <= 5, so every minor is at most 16^8 = 2^32 < p in absolute
 * value (Hadamard) and ranks mod p equal ranks over Q.
 *
 * Usage: count_regions n [d job [seed]]
 *   With d and job, only the subtree whose first d include/exclude decisions are
 *   the bits of job (most significant first) is counted; summing jobs 0..2^d-1
 *   gives the total. Output: job total f_0 f_1 ... f_m.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static const u64 P = (((u64)1) << 61) - 1;
static inline u64 mulm(u64 a, u64 b) { u128 z = (u128)a * b; u64 s = (u64)(z & P) + (u64)(z >> 61); return s >= P ? s - P : s; }
static inline u64 subm(u64 a, u64 b) { return a >= b ? a - b : a + P - b; }
static u64 powm(u64 a, u64 e) { u64 r = 1; while (e) { if (e & 1) r = mulm(r, a); a = mulm(a, a); e >>= 1; } return r; }
#define MAXN 32
#define MAXM 16
static int N, M;
typedef struct { u64 v[MAXN][MAXM]; } Res;   /* residuals of the undecided points */
static u64 hist[MAXM + 2];

/* Residuals after adding point i to the basis; returns 0 if some later point
 * becomes dependent (zero residual), else 1. */
static int include(const Res *R, Res *R2, int i) {
  const u64 *b = R->v[i]; int piv = -1;
  for (int c = 0; c < M; c++) if (b[c]) { piv = c; break; }
  u64 inv = powm(b[piv], P - 2), bn[MAXM];
  for (int c = 0; c < M; c++) bn[c] = mulm(b[c], inv);
  for (int j = i + 1; j < N; j++) {
    const u64 *r = R->v[j]; u64 *o = R2->v[j], f = r[piv]; int nz = 0;
    for (int c = 0; c < M; c++) { o[c] = f ? subm(r[c], mulm(f, bn[c])) : r[c]; nz |= (o[c] != 0); }
    if (!nz) return 0;
  }
  return 1;
}

static u64 rec(int i, const Res *R, int size) {
  if (i == N) { hist[size]++; return 1; }
  u64 tot = rec(i + 1, R, size);
  Res *R2 = (Res *)malloc(sizeof(Res));
  if (include(R, R2, i)) tot += rec(i + 1, R2, size + 1);
  free(R2);
  return tot;
}

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage: %s n [d job [seed]]\n", argv[0]); return 2; }
  int n = atoi(argv[1]);
  int d = argc > 2 ? atoi(argv[2]) : 0; long job = argc > 3 ? atol(argv[3]) : 0;
  unsigned seed = argc > 4 ? (unsigned)atoi(argv[4]) : 0;
  N = 1 << n; M = 1 + n + n * (n - 1) / 2;
  if (n < 1 || n > 5) { fprintf(stderr, "n must be 1..5\n"); return 2; }
  Res *R = (Res *)calloc(1, sizeof(Res));
  for (int t = 0; t < N; t++) {
    int x[8], c = 0;
    for (int k = 0; k < n; k++) x[k] = ((t >> k) & 1) ? -1 : 1;
    R->v[t][c++] = 1;
    for (int k = 0; k < n; k++) R->v[t][c++] = x[k] == 1 ? 1 : P - 1;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) R->v[t][c++] = x[a] * x[b] == 1 ? 1 : P - 1;
  }
  if (seed) {  /* Fisher-Yates shuffle of the order, from a simple LCG */
    u64 s = seed;
    for (int t = N - 1; t > 0; t--) {
      s = s * 6364136223846793005ULL + 1442695040888963407ULL;
      int u = (int)((s >> 33) % (u64)(t + 1));
      for (int c = 0; c < M; c++) { u64 z = R->v[t][c]; R->v[t][c] = R->v[u][c]; R->v[u][c] = z; }
    }
  }
  int i = 0, size = 0; Res *cur = R;
  for (; i < d; i++) {
    if (!((job >> (d - 1 - i)) & 1)) continue;
    Res *R2 = (Res *)malloc(sizeof(Res));
    if (!include(cur, R2, i)) { printf("%ld 0\n", job); return 0; }
    cur = R2; size++;
  }
  u64 t = rec(i, cur, size);
  printf("%ld %llu", job, (unsigned long long)t);
  for (int k = 0; k <= M; k++) printf(" %llu", (unsigned long long)hist[k]);
  printf("\n");
  return 0;
}
