"""M im Prüfskript: Gewicht der Positionen (beta), Schmerzgrenze der Pragmatischen auf Kernachsen (M2) und Ausgangswert je
Partei und Milieu (P neu), geeicht auf 2015 (Land, Städte, Sektoren, Wähleranteil der Listenpartner) und die Trennlinien.
Aufruf: python3 m_eich.py beta prag_kern [prinz_kern kompr_kern] [tag]"""
import sys, json, math, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))))
import numpy as np
from scipy.optimize import least_squares
from kern import waehler as W, modell as MM

beta = float(sys.argv[1]); pk = float(sys.argv[2])
prk = float(sys.argv[3]) if len(sys.argv) > 3 else MM.SCHMERZ["kern"]["prinz"]
kok = float(sys.argv[4]) if len(sys.argv) > 4 else MM.SCHMERZ["kern"]["kompr"]
tag = sys.argv[5] if len(sys.argv) > 5 else f"b{beta}_p{pk}"
W.P["beta"] = beta
MM.SCHMERZ["kern"]["prag"] = pk; MM.SCHMERZ["kern"]["prinz"] = prk; MM.SCHMERZ["kern"]["kompr"] = kok
W.V = W.vorb(W.P)

PART = list(MM.PARTEIEN); MIL = list(MM.MIL); G = MM.GRUPPEN; LN = list(W.LN)
NULL = {L: 0.0 for L in LN}
gw = np.array([sum(R["wb"] * R["anteile"][m] for R in W.M.D["regionen"].values()) * W.M.D["anteile"][m].get(a, 0.0) for (m, a) in G])

# Paare mit eigener Abweichung: Zielmilieu, Bindungspaar oder spürbarer Anteil im Ausgangszustand
W.anteile_land(asc=W.ASC_START); sp0 = np.array(W.M.R["share_P"])
PAARE = []
for p in PART:
    for m in MIL:
        gi = [g for g, (mm, a) in enumerate(G) if mm == m]
        sh = float((sp0[gi, PART.index(p)] * gw[gi]).sum() / gw[gi].sum())
        if m in MM.ZIELMILIEUS.get(p, []) or (m, p) in W.PAARE or sh > 0.01: PAARE.append((p, m))
print(len(PAARE), "Paare", flush=True)

def setzen(x):
    a0 = dict(zip(PART, x[:len(PART)])); d = dict(zip(PAARE, x[len(PART):]))
    W.ASC_VERSATZ.clear(); W.ASC_ZIEL.clear()
    for p in PART:
        for m in MIL: W.ASC_ZIEL[(p, m)] = a0[p] + d.get((p, m), 0.0)

def norm_g(sp):
    s = sp.sum(1, keepdims=True); return sp / np.where(s > 0, s, 1)

ECHT = MM.ECHT_V
LISTEN_MEHR = {L: ps for L, ps in W._START_LISTEN.items() if len(ps) > 1}
def gi_of(m): return [g for g, (mm, a) in enumerate(G) if mm == m]
def g_of(m, a): return G.index((m, a))
NR = "Nationalreligiöse"
REGELN = []   # (Gruppe, a, b, Marge): Anteil a über b um mindestens die Marge
for a_, kette in (("prag", ["Jüdisches Heim", "Likud", "Tkuma", "Otzma"]), ):
    for i in range(len(kette) - 1): REGELN.append((g_of(NR, a_), kette[i], kette[i + 1], 0.02))
REGELN += [(g_of(NR, "prinz"), "Jüdisches Heim", "Tkuma", 0.02), (g_of(NR, "prinz"), "Tkuma", "Likud", 0.0),
           (g_of(NR, "prinz"), "Likud", "Otzma", 0.02),
           (g_of(NR, "kompr"), "Jüdisches Heim", "Otzma", 0.02), (g_of(NR, "kompr"), "Tkuma", "Otzma", 0.02),
           (g_of(NR, "kompr"), "Otzma", "Likud", 0.0)]
GL = [(g_of(NR, "kompr"), "Tkuma", "Jüdisches Heim")]   # etwa gleich

def residuen(x, voll=False):
    setzen(x)
    W.anteile_land(asc=NULL)
    st, bet, mil = W.M.land(); v = st / st.sum()
    r = [math.sqrt(30) * (v - ECHT)]
    sp = np.array(W.M.R["share_P"])
    # Wähleranteil der Partner (landesweit, innerhalb der Liste)
    for L, ps in LISTEN_MEHR.items():
        xs = np.array([float((sp[:, PART.index(q)] * gw).sum()) for q in ps]); xs = xs / xs.sum()
        t = np.array([W.WAEHLER_ANTEIL.get(q, 1) for q in ps], float); t = t / t.sum()
        r.append(math.sqrt(10) * (xs - t))
    for c, R in MM.STAEDTE.items():
        mix = {m: R["wb"] * W.M.D["regionen"][c]["anteile"][m] for m in MIL}
        s, t = W.M.region(mix, ort=c); y = MM.anteile(np.array([R[L] for L in LN], float))
        r.append(MM.anteile(s) - y)
    for k, R in MM.SEKTOREN.items():
        mix = {m: R["wb"] * f for m, f in MM.SEKTOR_MIX[k].items()}
        s, t = W.M.region(mix, ort=k); y = MM.anteile(np.array([R[L] for L in LN], float))
        r.append((math.sqrt(0.5) if k in ("Nationalreligiöse", "Entwicklungsstädte") else 1.0) * (MM.anteile(s) - y))
    a = MM.anteile(mil["Arabische Bürger"])[LN.index("Vereinte Liste")]; r.append(np.array([math.sqrt(3) * (a - 0.87)]))
    # Trennlinien
    sg = norm_g(sp); lin = []
    for g, a_, b_, mg in REGELN: lin.append(max(0.0, sg[g, PART.index(b_)] - sg[g, PART.index(a_)] + mg))
    for g, a_, b_ in GL: lin.append(max(0.0, abs(sg[g, PART.index(a_)] - sg[g, PART.index(b_)]) - 0.05))
    for a_ in ("prag", "prinz", "kompr"): lin.append(max(0.0, sg[g_of(NR, a_), PART.index("Kulanu")] - 0.02))
    u = MM.anteile(mil["Ultraorthodoxe"]); lin.append(u[LN.index("Shas")] - 0.28)
    r.append(math.sqrt(5) * np.array(lin))
    r.append(0.05 * x[len(PART):])
    return np.concatenate(r)

x0 = np.zeros(len(PART) + len(PAARE))
# Start: Listenwert plus Versatz wie bisher
for i, p in enumerate(PART):
    L = next(L for L, ps in W._START_LISTEN.items() if p in ps)
    x0[i] = W.ASC_START[L] + W.START_VERSATZ.get(p, 0.0)
t0 = time.time()
res = least_squares(residuen, x0, method="trf", x_scale=1.0, max_nfev=400, diff_step=1e-3)
print("status", res.status, res.nfev, flush=True)
x = res.x; r = residuen(x)
print(f"Fehler {float((r**2).sum()):.4f} in {time.time()-t0:.0f}s", flush=True)

# Bilder
W.anteile_land(asc=NULL); st, bet, mil = W.M.land(); v = st / st.sum()
sp = norm_g(np.array(W.M.R["share_P"]))
out = {"tag": tag, "beta": beta, "schmerz_kern": dict(MM.SCHMERZ["kern"]), "fehler": float((r ** 2).sum()),
       "a0": dict(zip(PART, map(float, x[:len(PART)]))), "d": {f"{p}|{m}": float(v_) for (p, m), v_ in zip(PAARE, x[len(PART):])}}
print("Land", {L[:10]: f"{100*a:.1f}/{100*b:.1f}" for L, a, b in zip(LN, v, ECHT)})
for m, ps in ((NR, ("Jüdisches Heim", "Tkuma", "Likud", "Otzma", "Kulanu", "Yachad")), ("Ultraorthodoxe", ("UTJ", "Shas", "Yachad")),
              ("Säkulare Peripherie", ("Likud", "Kulanu", "Awoda", "Yesh Atid", "Yisrael Beiteinu", "Shas")),
              ("Traditionelle", ("Likud", "Shas", "Kulanu", "Awoda", "Jüdisches Heim", "Yachad")),
              ("Säkulares Zentrum", ("Awoda", "Hatnua", "Yesh Atid", "Meretz", "Kulanu", "Likud"))):
    for a_ in ("prag", "prinz", "kompr"):
        g = g_of(m, a_); print(m[:10], a_, {p[:6]: round(100 * float(sp[g, PART.index(p)]), 1) for p in ps})
u = MM.anteile(mil["Ultraorthodoxe"]); print("Shas bei Ultra", round(100 * u[LN.index("Shas")], 1))
# Drift: Ausgangswert nach zwei Wahlen geviertelt (Halbierung je Wahl)
residuen(0.25 * x); W.anteile_land(asc=NULL); st2, _, mil2 = W.M.land(); v2 = st2 / st2.sum(); sp2 = norm_g(np.array(W.M.R["share_P"]))
print("Drift Land", {L[:10]: round(100 * a, 1) for L, a in zip(LN, v2)})
for m, ps in ((NR, ("Jüdisches Heim", "Tkuma", "Likud", "Otzma", "Kulanu")), ("Ultraorthodoxe", ("UTJ", "Shas", "Yachad")),
              ("Säkulare Peripherie", ("Likud", "Kulanu", "Awoda", "Yesh Atid")), ("Traditionelle", ("Likud", "Shas", "Kulanu", "Awoda"))):
    for a_ in ("prag", "prinz", "kompr"):
        g = g_of(m, a_); print("Drift", m[:10], a_, {p[:6]: round(100 * float(sp2[g, PART.index(p)]), 1) for p in ps})
json.dump(out, open(f"/tmp/diag/m_{tag}.json", "w"), ensure_ascii=False, indent=1)
