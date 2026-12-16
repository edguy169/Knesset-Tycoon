"""Folgeauftrag zu v45, Punkt 2 b. Trägt der Bonus fürs Amt ein Duell? Am Tag jeder Knessetwahl ab 2019 die Anteile der Listen
(mit Ausgangswert) wie gerechnet, ohne Amt, und im reinen Duell (stärkste Liste je Lager Chance 1, alle anderen 0, Knappheit 1),
dazu dasselbe mit doppeltem Bonus. Ausgabe Summe der beiden größten Listen und Anteile der Größten je Lager. Nur Ausgabe.
Aufruf (im Stand-Ordner) duell_probe.py LAUF"""
import os, sys, datetime, json
sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W, modell as MM
lauf = int(sys.argv[1]); s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
alt_wt = spiel._wahltag; OUT = []
def anteile(listen):
    a, _ = W.anteile_land(asc=W.setze_listen(listen)); return {L: round(100 * x, 2) for L, x in a.items()}
def zwei(a): g = sorted(a.values(), reverse=True) + [0, 0]; return round(g[0] + g[1], 1)
def wt(s_, listen):
    if s_.datum.year >= 2019 or not OUT:
        e = {"datum": str(s_.datum)}
        kand = list(W.AMT_KAND); kn = W.AMT_KNAPP[0]; lag = dict(W.AMT_LAGER); beta = W.AMT_BETA; ak = W.AMT_AKTIV[0]
        try:
            e["gerechnet"] = anteile(listen)
            W.AMT_AKTIV[0] = 0; MM._REL_G.clear(); e["ohne Amt"] = anteile(listen); W.AMT_AKTIV[0] = ak
            # reines Duell
            sitze = e["gerechnet"]
            fuehr = {}
            for L, x in lag.items():
                if L in sitze and (x not in fuehr or sitze[L] > sitze[fuehr[x]]): fuehr[x] = L
            kopf = {listen[L][0] for L in fuehr.values() if L in listen}
            W.AMT_KAND[:] = [(p, 1.0 if p in kopf else 0.0) for p, c in kand]; W.AMT_KNAPP[0] = 1.0
            MM._REL_G.clear(); e["Duell"] = anteile(listen)
            W.AMT_BETA = 2 * beta; MM._REL_G.clear(); e["Duell, Bonus doppelt"] = anteile(listen)
            e["führende"] = fuehr; e["kand"] = kand[:5]; e["knapp"] = kn
        finally:
            W.AMT_KAND[:] = kand; W.AMT_KNAPP[0] = kn; W.AMT_BETA = beta; W.AMT_AKTIV[0] = ak; MM._REL_G.clear(); W.setze_listen(listen)
        e["zwei"] = {k: zwei(e[k]) for k in ("gerechnet", "ohne Amt", "Duell", "Duell, Bonus doppelt")}
        OUT.append(e)
    return alt_wt(s_, listen)
spiel._wahltag = wt
while s.datum < datetime.date(2023, 1, 1): spiel.woche(s)
print("##" + json.dumps(OUT, ensure_ascii=False))
