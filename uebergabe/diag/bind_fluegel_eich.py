"""Startbindung je Gruppe und Flügel (Folgeauftrag zu v7, Punkt 2, Entscheidung offen).
Das Doc (Parteiidentifikation) eicht je Milieu und Partei einen Wert gegen 2015 im Land, in 10 Städten und 5 Sektoren, die Hauptpartei
des Milieus fest auf der Obergrenze, die übrigen höchstens ein Viertel neben der Wahlgeschichte. Das bleibt. Neu ist die Verteilung
dieses Werts auf die Zellen des Milieus (Anteil mal Flügel), dafür gibt es keine Wahlgeschichte und keine Daten:
1. Je Anteil sammelt sich der Wert in dem Flügel, dem die Partei am nächsten steht. Faktor je Flügel exp(K mal mittlere Nähe),
   geteilt durch das nach Anteil der Flügel gewogene Mittel, K = 10 (S, wie bisher im Spiel). Wert der Zelle = Wert des Milieus mal
   Faktor, höchstens 1. Über die Anteile hinweg wird nicht verteilt (gemessen, K = 10 über alle Zellen gäbe dem Likud bei den
   pragmatischen Traditionellen 0,007 und machte die Arbeitspartei dort zur Hauptpartei).
2. In jeder Zelle steht die Partei mit dem höchsten Wert auf der Obergrenze (Hauptpartei je Zelle statt je Milieu). Mehrere können
   dort stehen. Geprüft und verworfen: genau eine je Zelle (die nächste, die anderen im Verhältnis exp(K mal Unterschied der Nähe)).
   Damit fiel Meretz bei den pragmatischen Linken von 1,0 auf 0,19 und ohne Ausgangswert unter die Hürde (feste Prüfung rot), und
   die Arbeitspartei blieb bei den kompromisslosen Linken trotzdem auf 0,98, weil Partner einer Liste den Wert des stärksten bekommen.
Für alle Milieus und Parteien gleich gerechnet. Im Spiel gibt es die Formel nicht mehr, dort schreibt jede Wahl die Zellen fort.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/bind_fluegel_eich.py [schreiben] [nur_verteilen]"""
import sys, os, json, math, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import numpy as np
from scipy.optimize import least_squares
from kern import waehler as W, modell as MM
sys.path.insert(0, os.path.dirname(__file__))
from hauptpartei_zelle import naehe

K = 10.0
D = W.M.D; LN = list(W.LN); MIL = list(MM.MIL); ANT = list(MM.ANT)
NAE = naehe()
GESCH = W.E["vg"]; VG0 = W.X["vg"]
def gebunden(m, p):
    """Partner einer Liste von 2015 im selben Zielmilieu bekommen je Zelle den Wert des stärksten (waehler._partner_binden)."""
    for L0, ps in W._START_LISTEN.items():
        if p in ps and len(ps) > 1:
            mit = [q for q in ps if m in MM.ZIELMILIEUS.get(q, []) and (m, q) in W.PAARE]
            if p in mit and len(mit) > 1 and p != W.ANKER.get(m): return True
    return False
def verteilen(werte):
    """werte: Milieu -> Partei -> Wert des Milieus. Gibt je Milieu und Partei das Feld (3, Flügel) zurück."""
    out = {}
    for m in MEHR:
        nf = len(D["fluegel"][m]); g = W.fl_gewicht(m); ps = [p for p in W.KAND[m]]
        w = {}
        for p in ps:
            e = np.exp(K * np.array([[NAE[(m, f, a)][p] for f in range(nf)] for a in ANT]))   # (3, Flügel)
            gf = g / g.sum(1, keepdims=True)   # Gewicht der Flügel innerhalb jedes Anteils
            w[p] = np.minimum(1.0, werte[m].get(p, 0.0) * e / (gf * e).sum(1, keepdims=True))
        for ai in range(len(ANT)):
            for f in range(nf):
                top = max(ps, key=lambda p: w[p][ai, f])
                if w[top][ai, f] > 0: w[top][ai, f] = 1.0
        for p in ps: out[(m, p)] = w[p]
    return out
MEHR = [m for m in MIL if len(D["fluegel"][m]) > 1]   # nur dort hat sich die Geometrie geändert, die übrigen Milieus bleiben
FREI = [(m, p) for m in MEHR for p in W.KAND[m] if p != W.ANKER.get(m) and not gebunden(m, p) and VG0[m].get(p, 0.0) > 0]
print(len(FREI), "freie Werte", flush=True)
_t = sum(MM.ECHT_STIMMEN[L] for L in LN); ZIEL = {L: MM.ECHT_STIMMEN[L] / _t for L in LN}
ASC0 = dict(W.ASC_START)

def setzen(x):
    werte = {m: dict(VG0[m]) for m in MIL}
    for (m, p), v in zip(FREI, x): werte[m][p] = float(v)
    w = verteilen(werte)
    for (m, p), v in w.items(): W.fl_setzen(m, p, v)
    W._partner_binden(); W._partner_eichen(ZIEL, runden=0)
    for _ in range(40):
        if W.eich_schritt(ZIEL, lambda: W.anteile_land(asc=W.ASC_START)) <= W.EICH_TOLERANZ: break
    return werte, w

def residuen(x, teile=False):
    werte, w = setzen(x)
    W.anteile_land(asc=W.ASC_START); st, bet, mil = W.M.land()
    r = []; t = {}
    for c, R in MM.STAEDTE.items():
        mix = {m: R["wb"] * D["regionen"][c]["anteile"][m] for m in MIL}
        s, _ = W.M.region(mix, ort=c); y = MM.anteile(np.array([R[L] for L in LN], float))
        d = MM.anteile(s) - y; r.append(d); t["Stadt " + c] = float((d ** 2).sum())
    for k, R in MM.SEKTOREN.items():
        mix = {m: R["wb"] * f for m, f in MM.SEKTOR_MIX[k].items()}
        s, _ = W.M.region(mix, ort=k); y = MM.anteile(np.array([R[L] for L in LN], float))
        d = MM.anteile(s) - y; r.append(d); t["Sektor " + k] = float((d ** 2).sum())
    # höchstens ein Viertel neben der Wahlgeschichte (Doc), bei den Drusen die Hälfte
    hist = [max(0.0, abs(v - GESCH[m][p]) - (0.5 if m == "Drusen" else 0.25)) for (m, p), v in zip(FREI, x) if p in GESCH.get(m, {})]
    r.append(3.0 * np.array(hist))
    r.append(0.01 * np.array([W.ASC_START[L] - ASC0[L] for L in LN]))   # der Ausgangswert je Liste soll nicht ausgleichen
    return (np.concatenate(r), t) if teile else np.concatenate(r)

x0 = np.array([VG0[m].get(p, 0.0) for (m, p) in FREI])
r0, t0 = residuen(x0, True); print(f"Start: Fehler {float((r0 ** 2).sum()):.5f}", flush=True)
x = x0; t1 = t0
if "nur_verteilen" not in sys.argv:
    z0 = time.time()
    res = least_squares(residuen, x0, bounds=(0.0, 1.0), method="trf", diff_step=0.02, max_nfev=20, xtol=1e-3, ftol=1e-4)
    x = res.x; r1, t1 = residuen(x, True)
    print(f"Ende: Fehler {float((r1 ** 2).sum()):.5f} nach {res.nfev} Schritten, {time.time() - z0:.0f} s", flush=True)
for k in t0: print(f"  {k:28s} {t0[k]:.5f} -> {t1[k]:.5f}")
werte, w = setzen(x)
print("Wert je Milieu, vorher -> nachher:", {f"{m[:12]}|{p}": (round(VG0[m][p], 2), round(float(v), 2)) for (m, p), v in zip(FREI, x) if abs(VG0[m][p] - v) > 0.005})
out = {}
for m in MEHR:
    out[m] = {p: [[round(float(v), 3) for v in zeile] for zeile in w[(m, p)]] for p in W.KAND[m]}
    if len(D["fluegel"][m]) > 1:
        print(m, [fl["name"] for fl in D["fluegel"][m]], "(Zeilen pragmatisch, prinzipientreu, kompromisslos)")
        for p in W.KAND[m]: print(f"   {p:16s}", out[m][p])
print("Ausgangswert je Liste vorher/nachher:", {L: (round(ASC0[L], 2), round(W.ASC_START[L], 2)) for L in LN})
if "schreiben" in sys.argv:
    pf = os.path.join(os.path.dirname(__file__), "..", "..", "daten", "exakt_ar2.json")
    X = json.load(open(pf, encoding="utf-8")); X["vg_fluegel"] = out; X.pop("vg_fluegel_haupt", None)
    for (m, p), v in zip(FREI, x): X["vg"][m][p] = round(float(v), 3)
    json.dump(X, open(pf, "w", encoding="utf-8"), ensure_ascii=False); print("geschrieben")
