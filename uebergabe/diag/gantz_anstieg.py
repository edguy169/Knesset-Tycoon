"""Folgeauftrag zu v56, Punkt 3. Partei Gantz von der Gründung an 30 Wochen lang. Je Woche Umfrage (aufrichtig, umfrage_echt) der Partei
oder ihrer Liste, Ausgangswert der Partei, davon Neuheitsbonus (NEU_REST), Sog (NEU_SOG), Bonus für das Amt aktiv (Wahlkampf), Stärke,
Knappheit, Führende, Beliebtheit und Bekanntheit von Gantz. Dazu die Umfrage ohne Neuheitsbonus (Probe, Stand wird zurückgesetzt).
Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/gantz_anstieg.py LAUF"""
import os, sys, datetime, copy; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
s = spiel.neues_spiel(int(sys.argv[1]) + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
while s.datum < datetime.date(2022, 1, 1) and "Partei Gantz" not in W.PARTEI_ASC: spiel.woche(s)
for k in range(30):
    li = getattr(s, "listen", None) or {}
    L = next((L for L, ps in li.items() if "Partei Gantz" in ps), "Partei Gantz")
    u = (getattr(s, "umfrage_echt", None) or {}).get(L, 0.0)
    g = next((p for p in s.politiker if p["name"] == "Benny Gantz"), {})
    ohne = None
    try:
        if W.ASC_AKTUELL and L in W.ASC_AKTUELL and W.NEU_REST.get("Partei Gantz"):
            a = dict(W.ASC_AKTUELL); a[L] -= W.NEU_REST["Partei Gantz"]
            R_ = copy.deepcopy(getattr(W.M, "R", None)); sh, _ = W.anteile_land(asc=a); W.M.R = R_; W.anteile_land(); W.M.R = R_
            ohne = sh.get(L)
    except Exception as e: ohne = repr(e)[:40]
    print(f"## {s.datum} | {L} | Umfrage {u:.3f} | ohne Neuheitsbonus {ohne if not isinstance(ohne, float) else round(ohne, 3)} | Ausgangswert {W.PARTEI_ASC.get('Partei Gantz', 0):.2f} | Neuheit {W.NEU_REST.get('Partei Gantz', 0):.2f} | Sog {W.NEU_SOG.get('Partei Gantz') if hasattr(W, 'NEU_SOG') else None} | Amt aktiv {W.AMT_AKTIV[0]} | Bonus {W.AMT_BETA:.2f} | Knapp {W.AMT_KNAPP[0]:.2f} | Führende {list(getattr(W, 'AMT_FUEHR', []))} | Gantz bel {g.get('bel')} bek {g.get('bek')}", flush=True)
    spiel.woche(s)
