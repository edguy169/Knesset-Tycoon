"""Eichrunde 1.2, woher kommt Freude und Ärger über die Regierung. Je Halbjahr die Summe der noch wirkenden Reize nach Herkunft im Code,
für Regierung und für die Fraktion des Regierungschefs. python reize.py <Startwert> <Zieldatei> [Ende]"""
import json, os, sys, datetime, warnings, collections
warnings.filterwarnings("ignore")
WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, WURZEL); os.chdir(WURZEL)
from kern import spiel, waehler as W, zustand, milieus as MI, land as LD
HER = {}
class RL(list):
    def _m(self, r):
        f = sys._getframe(2)
        while f and (f.f_code.co_filename.endswith("reize.py") or f.f_code.co_name in ("aerger", "freude")): f = f.f_back
        HER[id(r)] = (r, f"{os.path.basename(f.f_code.co_filename)[:-3]}.{f.f_code.co_name}:{f.f_lineno}")
    def append(self, r): self._m(r); list.append(self, r)
    def __iadd__(self, x):
        for r in x: self._m(r); list.append(self, r)
        return self
    def extend(self, x):
        for r in x: self._m(r); list.append(self, r)
def _g(self): return self.__dict__.setdefault("_rz", RL())
def _s(self, v): self.__dict__["_rz"] = v if isinstance(v, RL) else RL(v)
zustand.Spielstand.reize = property(_g, _s)
saat, ziel = int(sys.argv[1]), sys.argv[2]; ende = datetime.date.fromisoformat(sys.argv[3] if len(sys.argv) > 3 else "2027-12-31")
from kern import koalition as KO
_alt = KO.abstimmen; GES = []
def _ab(s):
    n = len(s.reize); lf = s.laufend; r = _alt(s)
    if lf and s.chronik and any("angenommen" in x for d, x in s.chronik[-8:]):
        neu = collections.defaultdict(float)
        for r_ in s.reize[n:]: neu[f"{r_[2]}|{r_[0]}"] += r_[1]
        GES.append([str(s.datum), str(lf[0]), str(lf[1]), str(lf[2]), (s.regierung.get("koalition") or [None])[0], {k: round(v, 1) for k, v in neu.items()}])
    return r
KO.abstimmen = _ab
s = spiel.neues_spiel(saat); s.__dict__["_rz"] = RL(s.__dict__.pop("reize", s.reize)); aus = []; w = 0
while s.datum < ende:
    spiel.woche(s); w += 1
    if w % 26: continue
    kopf = (s.regierung.get("koalition") or [None])[0]; e = {"datum": str(s.datum), "kopf": kopf, "milieu": {}}; g = {m: 1.0 for m in W.MIL}
    for m in W.MIL:
        C = collections.Counter()
        for r in s.reize:
            if r[0] != m or r[2] not in ("regierung", kopf): continue
            C[("K " if r[2] == kopf else "R ") + HER.get(id(r), (0, "Start"))[1]] += r[1] * 0.5 ** ((r[3] if len(r) > 3 else 0.0) / (r[4] if len(r) > 4 and r[4] else 1.0))
        e["milieu"][m] = {k: round(v, 1) for k, v in C.most_common() if abs(v) >= 0.4}; e["milieu"][m]["ergebnis"] = round(LD.ergebnis(s, m), 1); e["milieu"][m]["grenze"] = round(LD.obergrenze_abzug(s), 1); e["milieu"][m]["dauer"] = round(MI.dauerwirkung(s)[m], 1)
    L = MI.laune(s); e["laune"] = {m: round(L[(m, "prinz")], 1) for m in W.MIL}
    an = W.M.D["anteile"]["Arabische Bürger"]; e["arab"] = {**{k: round(v, 3) for k, v in an.items()}, "spannung": round(s.spannung.get("Arabische Bürger", 0))}; e["gesetze"] = list(GES); GES.clear(); aus.append(e); json.dump(aus, open(ziel, "w"), ensure_ascii=False)
