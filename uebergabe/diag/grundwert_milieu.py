"""Messskript zum Bericht v23 (8. Dezember 2026, Folgeauftrag von 22:39 Uhr, Punkt 3). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/grundwert_milieu.py [mit]
Grundwert der Parteien am Starttag, also die Wahlabsicht ohne Ausgangswert und ohne Bonus für das Amt (mit dem Wort mit das Bild
mit Ausgangswert). Im Land, je Milieu und je Flügel, dazu woher die Stimmen von Shas, Kulanu und Likud kommen. Nur lesen."""
import sys, os, json; sys.path.insert(0, ".")
import numpy as np
from kern import waehler as W, modell as MM
from kern import spiel as _spiel
_s = _spiel.neues_spiel(0)
mit = "mit" in sys.argv
alt = dict(W.ASC_VERSATZ); akt = W.AMT_AKTIV[0]
if not mit:
    for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
W.AMT_AKTIV[0] = 0
a, _ = W.anteile_land(asc=(W.ASC_START if mit else {L: 0.0 for L in W.LN}))
R = W.M.R; D = W.M.D; reg = D["regionen"]; P = list(W.PARTEIEN); G = list(MM.GRUPPEN)
gw = np.array([sum(r["wb"] * r["anteile"][m] for r in reg.values()) * D["anteile"][m].get(an, 0.0) * D["beteiligung"][m].get(an, 1.0) for m, an in G])
sh = R["share_P"]; st = gw[:, None] * sh; tot = st.sum()
land = {p: 100 * st[:, j].sum() / tot for j, p in enumerate(P)}
print("Land (%s):" % ("mit Ausgangswert" if mit else "ohne Ausgangswert, ohne Bonus"), " ".join("%s %.1f" % (p[:9], v) for p, v in sorted(land.items(), key=lambda z: -z[1]) if v >= 0.5))
ZEIG = ["Likud", "Kulanu", "Shas", "Yisrael Beiteinu", "Jüdisches Heim", "Yesh Atid", "Awoda", "UTJ", "Yachad"]
print("Je Milieu, Anteil an den Stimmen des Milieus:")
for m in MM.MIL:
    gi = [g for g, (mm, an) in enumerate(G) if mm == m]; t = st[gi].sum()
    print("  %-20s Anteil an allen Stimmen %4.1f | " % (m, 100 * t / tot) + " ".join("%s %4.1f" % (p[:7], 100 * st[gi][:, P.index(p)].sum() / t) for p in ZEIG))
print("Je Milieu und Flügel (Anteil des Flügels am Milieu), Stimmenanteile im Flügel:")
spf = R.get("share_PF")
for m in MM.MIL:
    fl = D["fluegel"][m]
    if len(fl) < 2 or spf is None: continue
    gi = [g for g, (mm, an) in enumerate(G) if mm == m]; fg = W.fl_gewicht(m)   # (Anteile, Flügel)
    for f, F in enumerate(fl):
        w = np.array([gw[g] * fg[i, f] / fg[i].sum() for i, g in enumerate(gi)])
        t = sum(w[i] * spf[g, f, :].sum() for i, g in enumerate(gi)) or 1.0
        print("  %-20s %-24s %4.0f %% | " % (m, F["name"][:24], 100 * w.sum() / sum(gw[g] for g in gi)) + " ".join("%s %4.1f" % (p[:7], 100 * sum(w[i] * spf[g, f, P.index(p)] for i, g in enumerate(gi)) / t) for p in ZEIG))
print("Woher die Stimmen kommen (Anteil an den Stimmen der Partei):")
for p in ("Shas", "Kulanu", "Likud", "Yisrael Beiteinu"):
    j = P.index(p); tp = st[:, j].sum()
    print("  %-18s" % p + " ".join("%s %.0f" % (m[:12], 100 * sum(st[g, j] for g, (mm, an) in enumerate(G) if mm == m) / tp) for m in MM.MIL))
W.ASC_VERSATZ.clear(); W.ASC_VERSATZ.update(alt); W.AMT_AKTIV[0] = akt
