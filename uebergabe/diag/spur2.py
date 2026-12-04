"""Spur eines Laufs. Je öffentlicher Umfrage Anteile im Land, Stimmen je Milieu und Liste, dazu die ganze Chronik.
Aufruf: python3 uebergabe/diag/spur2.py Startwert bis(JJJJ-MM-TT) [Verzeichnis]"""
import sys, os, datetime, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, waehler as W
sd = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-"))); ziel = sys.argv[3] if len(sys.argv) > 3 else "/tmp/diag"
os.makedirs(ziel, exist_ok=True)
s = spiel.neues_spiel(sd); n = 0; out = []
while s.datum < bis:
    spiel.woche(s)
    if len(s.umfragen) > n:
        n = len(s.umfragen)
        out.append({"d": s.datum.isoformat(), "a": {"+".join((getattr(s, "listen", None) or W._START_LISTEN).get(L, [L])): round(100 * v, 2) for L, v in s.umfrage_echt.items()},
                    "m": {"+".join((getattr(s, "listen", None) or W._START_LISTEN).get(L, [L])): {m: round(x / 1000, 1) for m, x in d.items()} for L, d in s.wahl_milieu.items()},
                    "wk": bool(getattr(s, "wk", None)), "emp": {m: round(v, 1) for m, v in s.empoerung.items()}, "verd": {m: round(v, 1) for m, v in s.verdruss.items()},
                    "bet": {m: round(100 * sum(W.M.D["anteile"][m][a] * W.M.D["beteiligung"][m][a] for a in ("prag", "prinz", "kompr")), 1) for m in W.MIL},
                    "gr": {m: round(sum(R["wb"] * R["anteile"][m] for R in W.M.D["regionen"].values()) / 1000) for m in W.MIL}, "koal": list(s.regierung.get("koalition") or ())})
json.dump({"spur": out, "chronik": s.chronik}, open(f"{ziel}/spur2_{sd}.json", "w"), ensure_ascii=False)
