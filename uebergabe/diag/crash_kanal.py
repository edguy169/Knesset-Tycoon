"""Folgeauftrag zu v45, Punkt 1 b. Kanäle eines Absturzes des Likud. Aufruf (im Stand-Ordner) crash_kanal.py LAUF T1 T2
Merkt sich in der ersten Woche ab T1 (vor dem Absturz) den Zustand des Wählermodells und rechnet in der ersten Woche ab T2 (Tief)
die Anteile der Listen neu, je Kanal mit dem Stand von T1, einzeln und alle zusammen, ohne Ausgangswert gegen ohne Ausgangswert bei T1.
Dazu der Kreis der Wähler je Milieu, für die der Likud in Frage kommt (Vorauswahl und Verhältnis), bei T1 und T2. Nur Ausgabe."""
import os, sys, copy, datetime, json
import numpy as np
sys.path.insert(0, os.getcwd())
lauf = int(sys.argv[1]); T1 = sys.argv[2]; T2 = sys.argv[3]; ab = T2
from kern import spiel, waehler as W, modell as MM
s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
S0 = {}; ALLE = []; START_REF = {}; AMT0 = {}
TEILE = ("anteile", "beteiligung", "spannen", "gewichte", "positionen", "regionen", "fluegel")
def anteile(listen):
    a, _ = W.anteile_land(asc=W.setze_listen(listen)) if listen else W.anteile_land(); return a
def lk(a, listen):
    return {L: round(100 * x, 2) for L, x in a.items()}
def laune_teile(s_, listen):
    """Anteile ohne Ausgangswert, mit je einem Teil der Laune weggenommen (und ohne die ganze Laune). Ausgangswerte müssen schon 0 sein."""
    from kern import milieus as MI, themen as TH
    import numpy as np
    out = {}
    Zg = None if W.ZUSATZ is None else W.ZUSATZ.copy()
    if Zg is None: return out
    teile = {}
    for nm, fn in (("Laune: Koalitionsärger", MI.koalitionsaerger), ("Laune: Gespräche", MI.gespraech_aerger), ("Laune: Ressorthaftung", MI.ressort_haftung),
                   ("Laune: erwartete Koalition", MI.koalitionserwartung), ("Laune: Themen", TH.nutzen), ("Laune: regionales Personal", MI.regionales_personal)):
        try:
            x = np.asarray(fn(s_), float)
            if x.shape == Zg.shape: teile[nm] = x
        except Exception: pass
    teile["Laune: Freude und Ärger (Reize)"] = Zg - sum(teile.values()) if teile else Zg
    teile["Laune"] = Zg
    try:
        for nm, x in teile.items():
            W.ZUSATZ = Zg - x; MM._REL_G.clear(); out[nm] = lk(anteile(listen), listen)
    finally: W.ZUSATZ = Zg; MM._REL_G.clear()
    return out
def amt_var(listen):
    """Kanal Amt zerlegt (Folgeauftrag zu v44, Punkt 2 b, Problemliste 117). Bonus des Amts nur für einzelne Spalten, Ausgangswerte schon 0."""
    import numpy as np
    out = {}; orig = W.amt_matrix
    listen = listen or {p_: [p_] for p_ in W.PARTEIEN}
    lk_p = set(p for L, ps in listen.items() if "Likud" in ps for p in ps)
    lag = dict(W.AMT_LAGER); A = next((a for L, a in lag.items() if "Likud" in listen.get(L, [L])), None)
    anders = set(p for L, a in lag.items() if A and a != A for p in listen.get(L, [L]))
    eigen = set(p for L, a in lag.items() if A and a == A for p in listen.get(L, [L])) - lk_p
    def maske(keep):
        def f():
            Z = orig()
            for j, p in enumerate(W.PARTEIEN):
                if not keep(p): Z[:, j] = 0.0
            return Z
        return f
    try:
        for nm, keep in (("Amt nur Likud", lambda p: p in lk_p), ("Amt ohne Likud", lambda p: p not in lk_p),
                         ("Amt nur anderes Lager", lambda p: p in anders), ("Amt nur eigenes Lager ohne Likud", lambda p: p in eigen)):
            W.amt_matrix = maske(keep); MM._REL_G.clear(); out[nm] = lk(anteile(listen), listen)
        # dieselbe Rechnung mit Chance und Knappheit des Likud wie an der Startwahl (Kreis der Wähler von heute)
        if AMT0:
            kand = list(W.AMT_KAND); kn = W.AMT_KNAPP[0]
            try:
                W.AMT_KAND[:] = [(p, AMT0["c"] if p == "Likud" else c) for p, c in kand]; W.AMT_KNAPP[0] = AMT0["k"]
                W.amt_matrix = maske(lambda p: p in lk_p); MM._REL_G.clear(); out["Amt nur Likud, Chance der Startwahl"] = lk(anteile(listen), listen)
            finally: W.AMT_KAND[:] = kand; W.AMT_KNAPP[0] = kn
        else: AMT0.update(c=dict(W.AMT_KAND).get("Likud", 0.0), k=W.AMT_KNAPP[0])
        out["amt_likud"] = {"c": dict(W.AMT_KAND).get("Likud", 0.0), "k": W.AMT_KNAPP[0]}
        try:   # Kreis der Wähler, für die der Likud in Frage kommt, Anteil je Milieu (Gewicht der Gruppen wie bei der Eignung, 147)
            reg = W.M.D["regionen"]; j = W.PARTEIEN.index("Likud")
            gw = np.array([sum(r["wb"] * r["anteile"][m] for r in reg.values()) * W.M.D["anteile"][m].get(a, 0.0) * W.M.D["beteiligung"][m].get(a, 1.0) for m, a in W.GRUPPEN])
            geht = (W.V["rel"][:, j] >= 0) & W.V["ok_any"][:, j]
            km = {}
            for i, (m, a) in enumerate(W.GRUPPEN):
                km.setdefault(m, [0.0, 0.0]); km[m][0] += gw[i] * geht[i]; km[m][1] += gw[i]
            out["amt_kreis"] = {m: round(x / y, 3) for m, (x, y) in km.items() if y}
            out["amt_kreis"]["gesamt"] = round(float((gw * geht).sum() / gw.sum()), 3)
        except Exception as e_: out["amt_kreis"] = {"fehler": repr(e_)[:100]}
    finally: W.amt_matrix = orig; MM._REL_G.clear()
    return out

def kreis():
    reg = W.M.D["regionen"]; out = {}
    try: j = W.PARTEIEN.index("Likud")
    except ValueError: return out
    geht = (W.V["rel"][:, j] >= 0) & W.V["ok_any"][:, j]; rel = W.V["rel"][:, j]
    for m in ("Traditionelle", "Russischsprachige", "Säkulares Zentrum", "Säkulare Peripherie"):
        x = y = r_ = 0.0
        for i, (mm, a) in enumerate(W.GRUPPEN):
            if mm != m: continue
            g = sum(R["wb"] * R["anteile"][m] for R in reg.values()) * W.M.D["anteile"][m].get(a, 0.0) * W.M.D["beteiligung"][m].get(a, 1.0)
            x += g * geht[i]; y += g; r_ += g * float(rel[i])
        if y: out[m] = {"in Frage": round(x / y, 3), "Verhältnis": round(r_ / y, 2)}
    return out

fertig = False
while s.datum < datetime.date.fromisoformat(T2) + datetime.timedelta(days=8):
    spiel.woche(s)
    listen = getattr(s, "listen", None)
    if not S0 and s.datum.isoformat() >= T1:
        wt(s, listen); START_REF["kreis"] = kreis(); START_REF["datum"] = str(s.datum)
    elif S0 and s.datum.isoformat() >= T2:
        wt(s, listen); ALLE[-1]["kreis"] = kreis(); break
print("##" + json.dumps({"start": START_REF, "lauf": lauf, "wahlen": ALLE}, ensure_ascii=False))
