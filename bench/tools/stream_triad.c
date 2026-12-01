/* STREAM-style triad a[i] = b[i] + s*c[i], pthreads, best of 10 passes.
 * Counts 3 x 8 bytes per element (no write-allocate), as STREAM does.
 * Usage: stream_triad <threads> [elements]   Prints best_triad_gbps=<GB/s, 1e9>. */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static double *a, *b, *c;
static size_t n;
static int nth;

static double now(void) {
  struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t);
  return t.tv_sec + t.tv_nsec * 1e-9;
}

static void *triad(void *arg) {
  size_t id = (size_t)arg, lo = n * id / nth, hi = n * (id + 1) / nth;
  for (size_t i = lo; i < hi; i++) a[i] = b[i] + 3.0 * c[i];
  return NULL;
}

static void *init(void *arg) {  /* first touch from the same thread layout */
  size_t id = (size_t)arg, lo = n * id / nth, hi = n * (id + 1) / nth;
  for (size_t i = lo; i < hi; i++) { a[i] = 0.0; b[i] = 1.0; c[i] = 2.0; }
  return NULL;
}

static void run(void *(*fn)(void *)) {
  pthread_t t[256];
  for (int i = 0; i < nth; i++) pthread_create(&t[i], NULL, fn, (void *)(size_t)i);
  for (int i = 0; i < nth; i++) pthread_join(t[i], NULL);
}

int main(int argc, char **argv) {
  nth = argc > 1 ? atoi(argv[1]) : 1;
  if (nth < 1) nth = 1;
  if (nth > 256) nth = 256;
  n = argc > 2 ? strtoull(argv[2], NULL, 10) : (size_t)40 * 1000 * 1000; /* 3 x 320 MB */
  a = malloc(n * sizeof *a); b = malloc(n * sizeof *b); c = malloc(n * sizeof *c);
  if (!a || !b || !c) { fprintf(stderr, "alloc failed\n"); return 1; }
  run(init);
  double best = 0;
  for (int k = 0; k < 10; k++) {
    double t0 = now(); run(triad); double dt = now() - t0;
    double gbps = 3.0 * sizeof(double) * n / dt / 1e9;
    if (gbps > best) best = gbps;
  }
  printf("threads=%d elements=%zu check=%.1f best_triad_gbps=%.2f\n", nth, n, a[n / 2], best);
  return 0;
}
