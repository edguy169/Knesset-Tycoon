"""Folgeauftrag zu v44, Punkt 2 b. Kanäle der Likud-Lücke. Aufruf (im Stand-Ordner) python3 likud_kanal.py LAUF [AB_DATUM]
Merkt sich am Tag der Startwahl den Zustand des Wählermodells und rechnet am Tag der ersten Knessetwahl ab AB_DATUM (Standard
2019-01-01) die Anteile der Listen neu, je Kanal mit dem Stand der Startwahl, einzeln und alle zusammen. Nur Ausgabe, der Lauf bleibt."""
import os, sys, copy, datetime, json
sys.path.insert(0, os.getcwd())
lauf = int(sys.argv[1]); ab = sys.argv[2] if len(sys.argv) > 2 else "2019-01-01"
from kern import spiel, waehler as W, modell as MM
s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
S0 = {}; ALLE = []; START_REF = {}; AMT0 = {}
TEILE = ("anteile", "beteiligung", "spannen", "gewichte", "positionen", "regionen", "fluegel")
def anteile(listen):
    a, _ = W.anteile_land(asc=W.setze_listen(listen)); return a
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
    finally: W.amt_matrix = orig; MM._REL_G.clear()
    return out
alt_wt = spiel._wahltag
def wt(s_, listen):
    if not S0:
        _asc0 = (dict(W.PARTEI_ASC), dict(W.ASC_START), dict(W.START_VERSATZ), dict(W.NEU_REST))
        try:
            for d in (W.PARTEI_ASC, W.ASC_START, W.START_VERSATZ, W.NEU_REST):
                for k in d: d[k] = 0.0
            START_REF["ohne Ausgangswert"] = lk(anteile(listen), listen)
            _ak = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0
            try: START_REF["ohne Ausgangswert und ohne Amt"] = lk(anteile(listen), listen)
            finally: W.AMT_AKTIV[0] = _ak
            START_REF.update(laune_teile(s_, listen)); START_REF.update(amt_var(listen))
        finally:
            for d, d0 in zip((W.PARTEI_ASC, W.ASC_START, W.START_VERSATZ, W.NEU_REST), _asc0): d.clear(); d.update(d0)
            W.setze_listen(listen)
        START_REF["basis"] = lk(anteile(listen), listen); W.setze_listen(listen)
        S0.update(VG=W.VG.copy(), PAARE=list(W.PAARE), MD={k: copy.deepcopy(W.M.D[k]) for k in TEILE}, WK=dict(W.WAHLKAMPF),
                  CH=dict(W.CHEF_AKTUELL), KP=copy.deepcopy(MM.KAND_POS), RF=dict(MM.REL_FAKTOR), TR=set(MM.TRIBUNE), datum=str(s_.datum), LISTEN={L: list(ps) for L, ps in listen.items()},
                  ASC=(dict(W.PARTEI_ASC), dict(W.ASC_START), dict(W.START_VERSATZ), dict(W.NEU_REST)), Z=None if W.ZUSATZ is None else W.ZUSATZ.copy())
    elif s_.datum.isoformat() >= ab:
        erg = {}; ALLE.append(erg)
        erg["datum"] = str(s_.datum); erg["listen"] = {L: list(ps) for L, ps in listen.items()}
        basis = anteile(listen); erg["basis"] = lk(basis, listen)
        jetzt = dict(VG=W.VG.copy(), PAARE=list(W.PAARE), MD={k: copy.deepcopy(W.M.D[k]) for k in TEILE}, WK=dict(W.WAHLKAMPF),
                     CH=dict(W.CHEF_AKTUELL), KP=copy.deepcopy(MM.KAND_POS), RF=dict(MM.REL_FAKTOR), TR=set(MM.TRIBUNE),
                     ASC=(dict(W.PARTEI_ASC), dict(W.ASC_START), dict(W.START_VERSATZ), dict(W.NEU_REST)), Z=None if W.ZUSATZ is None else W.ZUSATZ.copy())
        def setz_asc(q):
            for d, d0 in zip((W.PARTEI_ASC, W.ASC_START, W.START_VERSATZ, W.NEU_REST), q):
                for k, v in d0.items():
                    if k in d: d[k] = v
        def setz_z(q):
            W.ZUSATZ = None if q is None else (q.copy() if W.ZUSATZ is None or q.shape == W.ZUSATZ.shape else W.ZUSATZ * 0)
        def setz_bindung(q):
            VG = jetzt["VG"].copy()
            for i, pr in enumerate(jetzt["PAARE"]):
                if pr in q["PAARE"]: VG[i] = q["VG"][q["PAARE"].index(pr)]
            W.VG = VG
        def zurueck():
            W.VG = jetzt["VG"].copy()
            for k in TEILE: W.M.D[k] = copy.deepcopy(jetzt["MD"][k])
            W.WAHLKAMPF.clear(); W.WAHLKAMPF.update(jetzt["WK"]); W.CHEF_AKTUELL.clear(); W.CHEF_AKTUELL.update(jetzt["CH"])
            MM.KAND_POS.clear(); MM.KAND_POS.update(copy.deepcopy(jetzt["KP"])); MM.REL_FAKTOR.clear(); MM.REL_FAKTOR.update(jetzt["RF"])
            MM.TRIBUNE.clear(); MM.TRIBUNE.update(jetzt["TR"]); MM._REL_G.clear()
            for d, d0 in zip((W.PARTEI_ASC, W.ASC_START, W.START_VERSATZ, W.NEU_REST), jetzt["ASC"]): d.clear(); d.update(d0)
            W.ZUSATZ = None if jetzt["Z"] is None else jetzt["Z"].copy()
        def md(k):
            if k == "positionen":
                for p, v in S0["MD"][k].items():
                    if p in W.M.D[k]: W.M.D[k][p] = copy.deepcopy(v)
            else: W.M.D[k] = copy.deepcopy(S0["MD"][k])
        def wk():
            W.WAHLKAMPF.clear(); W.WAHLKAMPF.update(S0["WK"])
        def kand():
            for p, v in S0["CH"].items():
                if p in W.CHEF_AKTUELL: W.CHEF_AKTUELL[p] = v
            for p, v in S0["KP"].items():
                if p in MM.KAND_POS: MM.KAND_POS[p] = copy.deepcopy(v)
            MM.REL_FAKTOR.clear(); MM.REL_FAKTOR.update(S0["RF"]); MM.TRIBUNE.clear(); MM.TRIBUNE.update(S0["TR"])
        KAN = {"Bindung": lambda: setz_bindung(S0), "Wahlkampf": wk, "Kandidaten": kand, "Positionen": lambda: md("positionen"),
               "Beteiligung": lambda: md("beteiligung"), "Anteile prag/prinz/kompr": lambda: md("anteile"),
               "Spannen und Gewichte": lambda: (md("spannen"), md("gewichte")), "Regionen": lambda: md("regionen"), "Flügel": lambda: md("fluegel"),
               "Ausgangswert": lambda: setz_asc(S0["ASC"]), "Laune": lambda: setz_z(None)}
        def asc0(neu_weg=False):
            for d in (W.PARTEI_ASC, W.ASC_START, W.START_VERSATZ, W.NEU_REST):
                for k in d: d[k] = 0.0
            if neu_weg:
                alt_p = set(p for ps in S0["LISTEN"].values() for p in ps)
                for p in W.PARTEIEN:
                    if p not in alt_p: W.PARTEI_ASC[p] = -50.0
        # alle Rechnungen ohne Ausgangswert (strukturell), Bezug ist die Startwahl ohne Ausgangswert
        try:
            asc0(); erg["ohne Ausgangswert"] = lk(anteile(listen), listen)
        finally: zurueck()
        for name, f in KAN.items():
            if name == "Ausgangswert": continue
            try:
                asc0(); f(); MM._REL_G.clear(); erg[name] = lk(anteile(listen), listen)
            finally: zurueck()
        try:
            asc0()
            for k_, f in KAN.items():
                if k_ != "Ausgangswert": f()
            MM._REL_G.clear(); erg["alle"] = lk(anteile(listen), listen)
        finally: zurueck()
        _ak = W.AMT_AKTIV[0]
        try:
            asc0(); W.AMT_AKTIV[0] = 0; erg["ohne Amt"] = lk(anteile(listen), listen)
        finally: W.AMT_AKTIV[0] = _ak; zurueck()
        erg["amt_aktiv"] = {"x": float(_ak)}
        try:
            asc0(); erg.update(laune_teile(s_, listen)); erg.update(amt_var(listen))
        finally: zurueck()
        try:
            asc0(neu_weg=True); erg["ohne neue Parteien"] = lk(anteile(listen), listen)
        finally: zurueck()
        try:
            asc0(neu_weg=True)
            for k_, f in KAN.items():
                if k_ != "Ausgangswert": f()
            MM._REL_G.clear(); erg["alle und ohne neue Parteien"] = lk(anteile(listen), listen)
        finally: zurueck()
        W.setze_listen(listen)
    return alt_wt(s_, listen)
spiel._wahltag = wt
while s.datum < datetime.date(2026, 12, 28):
    spiel.woche(s)
print("##" + json.dumps({"start": START_REF, "lauf": lauf, "versatz": int(os.environ.get("KT_SAAT_VERSATZ") or 0), "wahlen": ALLE}, ensure_ascii=False))
