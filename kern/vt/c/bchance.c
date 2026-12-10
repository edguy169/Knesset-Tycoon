/* Laufzeit (Bericht v30, Schritt 3). Dieselbe Rechnung wie block3.bchance in Python, mit denselben Zufallszahlen in derselben
   Reihenfolge (Zahlen aus random.Random(7), als Feld übergeben) und denselben Rechenschritten in derselben Reihenfolge. */
#include <math.h>
int bchance(int n, int nl, const double *g, const double *s, const int *np_, const double *pe, const double *eig,
            const double *ges, double hu, const double *rnd, long nrnd) {
    long k = 0; int hit = 0; double nxt = 0.0; int hat_nxt = 0;
    const double TWOPI = 2.0 * M_PI;
    double st[512];
    if (nl > 512) return -1;
    for (int it = 0; it < n; it++) {
        for (int i = 0; i < nl; i++) {
            double z;
            if (hat_nxt) { z = nxt; hat_nxt = 0; }
            else {
                if (k + 2 > nrnd) return -2;
                double x2pi = rnd[k++] * TWOPI; double g2rad = sqrt(-2.0 * log(1.0 - rnd[k++]));
                z = cos(x2pi) * g2rad; nxt = sin(x2pi) * g2rad; hat_nxt = 1;
            }
            double v = g[i] + (0.0 + z * s[i]);
            st[i] = v > 0.0 ? v : 0.0;
        }
        /* sum() in Python ab 3.12 summiert Gleitkommazahlen nach Neumaier, hier genauso */
        double tot = 0.0, c = 0.0;
        for (int i = 0; i < nl; i++) if (st[i] >= hu) {
            double x = st[i], t = tot + x;
            if (fabs(tot) >= fabs(x)) c += (tot - t) + x; else c += (x - t) + tot;
            tot = t;
        }
        if (c != 0.0 && isfinite(c)) tot += c;
        double sz = 0.0; int j0 = 0;
        for (int i = 0; i < nl; i++) {
            int m = np_[i];
            if (st[i] >= hu) {
                double seats = 120.0 * st[i] / tot;
                for (int j = 0; j < m; j++) {
                    if (k + 1 > nrnd) return -2;
                    if (rnd[k++] < pe[j0 + j]) sz += seats * eig[j0 + j] / ges[i];
                }
            }
            j0 += m;
        }
        if (sz >= 61) hit++;
    }
    return hit;
}
