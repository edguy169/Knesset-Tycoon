"""Kosten des Regierens aus den Läufen in /tmp/verlauf. Sitze der Partei des Regierungschefs bei der Wahl, die
die Regierung brachte, gegen die nächste Wahl (nur wenn sie beide Male allein antrat). Dazu dieselbe Zahl für die
größte Partei außerhalb der Regierung."""
import json, glob, re, statistics as st
KURZ = {"YA": "Yesh Atid", "JH": "Jüdisches Heim", "YB": "Yisrael Beiteinu", "ZU": "Zionistische Union"}
def sitze(z):
    out = {}
    for teil in z.split("Knessetwahl ", 1)[1].split(", "):
        m = re.match(r"(.+) (\d+)$", teil)
        if m: out[m.group(1)] = int(m.group(2))
    return out
mp, opp, lang = [], [], []
for f in glob.glob("/tmp/verlauf/*.json"):
    d = json.load(open(f))
    W = [(z[:10], sitze(z)) for z in d["wahl_ergebnisse"]]
    R = {z[:10]: [KURZ.get(x, x) for x in z.split("Regierung ", 1)[1].split(" (")[0].split("+")] for z in d["regierungen"]}
    for (d0, a), (d1, b) in zip(W, W[1:]):
        if d0 not in R: continue
        k = R[d0]; chef = k[0]
        jahre = (int(d1[:4]) - int(d0[:4])) + (int(d1[5:7]) - int(d0[5:7])) / 12
        if chef in a and chef in b:
            mp.append(b[chef] - a[chef])
            if jahre >= 2.5: lang.append(b[chef] - a[chef])
        drau = [p for p in a if p not in k and "+" not in p and p in b]
        if drau:
            g = max(drau, key=lambda p: a[p]); opp.append(b[g] - a[g])
def z(n, x): print(f"{n:42s} n {len(x):3d}  Mittel {st.mean(x):6.1f}  Mitte {st.median(x):5.1f}  Viertel {st.quantiles(x, n=4)[0]:5.1f} bis {st.quantiles(x, n=4)[2]:5.1f}")
z("Partei des Regierungschefs", mp); z("  davon Legislatur ab 2,5 Jahren", lang); z("größte Partei außerhalb", opp)
