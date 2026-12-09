"""Zehut im April 2019 je Ort (Folgeauftrag 2 zu v24, Punkt 3, Größe der Flügel aus den Ortsdaten). Jüdische Orte (arabische Listen unter
20 %). Regression des Anteils von Zehut auf den Anteil der nationalreligiösen Listen (Union der Rechten und Neue Rechte), der
Haredim (Shas, UTJ) und von Yisrael Beiteinu, gewichtet nach Stimmen. Aufruf: python3 -I uebergabe/diag/echt/zehut_orte.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wahl_echt_lesen import lade, K19, _D
import numpy as np
k19, d19 = lade(os.path.join(_D, 'knesset_21_2019_settlements.csv'))
X, y, w, namen = [], [], [], []
for o, d in d19.items():
    t = d.get('כשרים', 0)
    if t < 300: continue
    s = {}
    for k, p in K19.items(): s[p] = s.get(p, 0) + d.get(k, 0)
    a = {p: v / t for p, v in s.items()}
    if a['arabisch'] > 0.2: continue
    X.append([1.0, a['Union der Rechten'] + a['Neue Rechte'], a['Shas'] + a['UTJ'], a['Yisrael Beiteinu']]); y.append(a['Zehut']); w.append(t); namen.append(o)
X, y, w = np.array(X), np.array(y), np.array(w, float)
W = np.sqrt(w)
b = np.linalg.lstsq(X * W[:, None], y * W, rcond=None)[0]
print('Orte', len(y), 'Stimmen', int(w.sum()), 'Zehut gewogen %.2f %%' % (100 * (y * w).sum() / w.sum()))
print('Zehut je Wähler, Grundrate (übrige Jüdische) %.2f %%, Nationalreligiöse Listen %.2f %%, Haredim %.2f %%, Yisrael Beiteinu %.2f %%' % tuple(100 * (b[0] + np.array([0, b[1], b[2], b[3]]))))
for lo, hi in ((0, .05), (.05, .15), (.15, .3), (.3, 1)):
    m = (X[:, 1] >= lo) & (X[:, 1] < hi)
    print('Anteil Nationalreligiöse %3.0f bis %3.0f %%: Orte %4d, Zehut %.2f %%' % (100 * lo, 100 * hi, m.sum(), 100 * (y[m] * w[m]).sum() / max(1, w[m].sum())))
for lo, hi in ((0, .05), (.05, .1), (.1, .2), (.2, 1)):
    m = (X[:, 3] >= lo) & (X[:, 3] < hi) & (X[:, 1] < .15)
    print('Anteil Yisrael Beiteinu %3.0f bis %3.0f %% (ohne nationalreligiöse Orte): Orte %4d, Zehut %.2f %%' % (100 * lo, 100 * hi, m.sum(), 100 * (y[m] * w[m]).sum() / max(1, w[m].sum())))
