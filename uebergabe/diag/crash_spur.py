"""Folgeauftrag zu v45, Punkt 1 a. Absturz des Likud je Halbjahr. Umfrage (Sitze), Chef, Bindung je Milieu, Anteil je Milieu in Punkten
der Stimmen im Land und wohin die Wähler je Milieu gehen (Gruppen wie likud_luecke), Ereignisse um den Likud.
Aufruf (im Stand-Ordner) crash_spur.py LAUF [BIS]"""
import os, sys, datetime, collections
sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W, umfragen as U
from kern import politiker as PO
KAT = [("Likud", {"Likud"}), ("Likud-Abspaltungen", {"Partei Sa'ar", "Partei Katz", "Partei Netanyahu", "Partei Erdan", "Partei Regev", "Partei Shalom"}),
       ("Kulanu", {"Kulanu"}), ("YB", {"Yisrael Beiteinu"}), ("Lager JH", {"Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Partei Bennett", "Zehut", "Noam"}),
       ("Haredim", {"Shas", "UTJ"}), ("Links", {"Awoda", "Hatnua", "Meretz", "Zionistische Union"}), ("Mitte", {"Yesh Atid", "Partei Gantz", "Partei Ya'alon", "Telem"}),
       ("Arabisch", {"Hadash", "Ra'am", "Balad", "Ta'al", "Vereinte Liste"})]
def kat(L):
    t = set(L.split("+"))
    for k, ps in KAT:
        if t & ps: return k
    if any(p.startswith("Partei ") for p in t): return "andere neue"
    return "andere"
lauf = int(sys.argv[1]); bis = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2026, 12, 31)
s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
MILS = ("Traditionelle", "Russischsprachige", "Säkulares Zentrum", "Säkulare Peripherie")
vor = None; nchr = 0; q = None
WORT = ("Likud", "Netanyahu", "Knessetwahl", "Partei ", "verurteilt", "Anklage")
while s.datum < bis:
    spiel.woche(s)
    k = (s.datum.year, (s.datum.month - 1) // 6)
    if k == q: continue
    q = k
    try: mil = U._anteile_milieu()
    except Exception: continue
    n = {m: sum(R["wb"] * R["anteile"][m] for R in W.M.D["regionen"].values()) for m in W.MIL}
    tot = sum(n[m] * mil[m][1] for m in W.MIL if m in mil) or 1.0
    pk = collections.defaultdict(float)
    for m in MILS:
        if m not in mil: continue
        for L, a in mil[m][0].items(): pk[(m, kat(L))] += 100 * a * n[m] * mil[m][1] / tot
    um = s.umfragen[-1][1] if getattr(s, "umfragen", None) else {}
    lk = sum(v for L, v in um.items() if "Likud" in L.split("+"))
    ch = PO.chef(s, "Likud")
    KURZ = {"Traditionelle": "Trad", "Russischsprachige": "Russ", "Säkulares Zentrum": "SZ", "Säkulare Peripherie": "SP"}
    bind = {KURZ[m]: round(max([float(W.VG[i]) for i, (mm, x) in enumerate(W.PAARE) if x == "Likud" and mm == m] or [0]), 2) for m in MILS}
    zeile = f"{s.datum} Likud Umfrage {lk} Sitze, Chef {ch['name'] if ch else '-'} (Ansehen {ch['bel']:.0f})" if ch else f"{s.datum} Likud Umfrage {lk}, kein Chef"
    print(zeile, "| Bindung", bind, flush=True)
    for m in MILS:
        lik = pk[(m, "Likud")]
        if vor:
            d = sorted(((pk[(m, c)] - vor[(m, c)], c) for c in {c for (mm, c) in list(pk) + list(vor) if mm == m}), key=lambda t: t[0])
            print(f"   {m[:14]:14s} Likud {lik:5.1f} ({lik - vor[(m, 'Likud')]:+.1f}) Gewinner " + ", ".join(f"{c} {v:+.1f}" for v, c in d[::-1][:3] if v > 0.15), flush=True)
        else: print(f"   {m[:14]:14s} Likud {lik:5.1f}", flush=True)
    ev = [x for x in s.chronik[nchr:] if any(w in x[1] for w in WORT) and "hält sich nach dem Angriff" not in x[1] and " bringt " not in x[1] and "ändert die Haltung" not in x[1]]; nchr = len(s.chronik)
    for x in ev[:14]: print("     *", x[0], x[1][:150], flush=True)
    vor = collections.defaultdict(float, pk)
