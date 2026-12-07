"""Diagnose (Folgeauftrag zu v16, Punkt 8). Warum der Ministerpräsident einen Partner hinauswirft. Je Rauswurf der Grund nach der Regel
(Mehrheit auch ohne ihn, Neuwahl ohnehin gewollt, bessere Option), die Zufriedenheit des Partners, die größten Abzüge der letzten
26 Wochen mit der Stelle im Code, und ob binnen 26 Wochen die Auflösung folgt.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/rauswurf.py LAUF [BIS_JAHR]"""
import sys, datetime, traceback, json; sys.path.insert(0, '.')
from kern import spiel, koalition as K
l = int(sys.argv[1]); bis = datetime.date(int(sys.argv[2]) if len(sys.argv) > 2 else 2026, 12, 28); s = spiel.neues_spiel(l); ab = []; faelle = []
class Z(dict):
    def __setitem__(self, k, v):
        if k in self and v < self[k] - 4:
            st = traceback.extract_stack()[-2]; ab.append((s.datum, k, round(self[k] - v), f"{st.filename.split('/')[-1]} {st.name}"))
        dict.__setitem__(self, k, v)
alt = type(s).melde
def melde(self, text, *a, **k):
    if " wirft " in text and "aus der Regierung" in text:
        q = text.split(" wirft ")[1].split(" aus der")[0]; koal = self.regierung["koalition"]; sz = K.sitze_f(self)
        ohne = sum(sz.get(x, 0) for x in koal if x != q)   # die Koalition ist hier schon ohne ihn
        anr = (getattr(self, "anreiz", None) or {}).get(koal[0], 0)
        grund = "Mehrheit auch ohne ihn" if ohne >= 61 else ("Neuwahl ohnehin gewollt" if anr > 10 else "bessere Option")
        faelle.append({"datum": str(self.datum), "wen": q, "grund": grund, "sitze_ohne": ohne, "anreiz_kopf": round(anr),
                       "abzuege": [(str(d), n, w) for d, k_, n, w in ab if k_ == q and (self.datum - d).days <= 182][-5:]})
    return alt(self, text, *a, **k)
type(s).melde = melde
while s.datum < bis:
    if hasattr(s, "zufrieden") and not isinstance(s.zufrieden, Z): s.zufrieden = Z(s.zufrieden)
    spiel.woche(s)
ch = [(str(d), x) for d, x in s.chronik if "Auflösung" in x or "löst die Knesset" in x or "Bestätigung gescheitert" in x]
for f in faelle:
    f["aufloesung_danach"] = next((x[:60] for d, x in ch if f["datum"] <= d <= str(datetime.date.fromisoformat(f["datum"]) + datetime.timedelta(days=182))), None)
print("##" + json.dumps({"lauf": l, "faelle": faelle}, ensure_ascii=False))
