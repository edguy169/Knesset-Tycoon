"""Folgeauftrag zu v44, Punkt 2 a. Wohin gehen die Stimmen, die der Likud je Milieu verliert. Änderung je Gruppe von Listen (Rangfolge wie
likud_luecke) von der Startwahl bis zur letzten Wahl im Zeitraum, Punkte der Stimmen im Land, Mittel. Aufruf milieu_empf.py vNNN [vNNN]"""
import json, glob, sys, collections
args = sys.argv[1:]
KAT = [("Likud", {"Likud"}), ("Likud-Abspaltungen", {"Partei Netanyahu", "Partei Regev", "Partei Barkat", "Partei Sa'ar", "Partei Katz", "Partei Galant"}),
       ("Kulanu", {"Kulanu"}), ("YB", {"Yisrael Beiteinu"}), ("Lager JH", {"Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Partei Bennett", "Zehut"}),
       ("Haredim", {"Shas", "UTJ"}), ("Links", {"Awoda", "Meretz", "Zionistische Union"}), ("Mitte", {"Yesh Atid", "Partei Gantz", "Hatnua"}),
       ("Arabisch", {"Hadash", "Ra'am", "Balad", "Ta'al", "Vereinte Liste"})]
def kat(L):
    ps = L.split("+")
    for k, mg in KAT:
        if any(p in mg for p in ps): return k
    return "andere"
FEN = [("2019", "2019-01-01", "2019-12-31"), ("2020-2021", "2020-01-01", "2021-12-31"), ("2022", "2022-01-01", "2022-12-31"), ("2023-2026", "2023-01-01", "2026-12-31")]
MIL = ("Traditionelle", "Russischsprachige", "Säkulares Zentrum", "Säkulare Peripherie")
for name, a, b in FEN:
    S = collections.defaultdict(float); n = 0
    for v in args:
        for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
            d = json.load(open(f)); st_ = dict((x[0], x[1]) for x in d.get("milieu_stimmen") or [])
            w = [x for x in d.get("milieu_wahl") or [] if x[0] in st_]
            w1 = [x for x in w if a <= x[0] <= b]
            if not w or not w1: continue
            n += 1; x0, x1 = w[0], w1[-1]
            for x, sg in ((x0, -1), (x1, 1)):
                t = sum(st_[x[0]].values())
                for m in MIL:
                    for L, s in x[1].get(m, {}).items(): S[(m, kat(L))] += sg * s * st_[x[0]][m] / t
    print(f"{name} ({n} Läufe)")
    for m in MIL:
        z = sorted(((S[(m, k)] / n, k) for (mm, k) in S if mm == m), key=lambda t: t[0])
        print(f"   {m}: " + ", ".join(f"{k} {v:+.2f}" for v, k in z if abs(v) >= 0.15))
