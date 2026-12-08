"""Vergleich mehrerer Verläufe aus ihren JSON und Textausgaben (8. Dezember 2026). Aufruf: python3 uebergabe/diag/vergleich_staende.py NAME=ORDNER,TEXT ..."""
import json, sys, re, statistics as st
def lese(ord_, txt):
    r = {}; T = open(txt).read() if txt else ""
    r["Werte außerhalb des Bands"] = len(re.findall(r"^\d{4}[ab]?\s+\w+\s+echt.*NEIN", T, re.M))
    m = re.search(r"Dauer (\d+) s", T); r["Dauer in Sekunden"] = m.group(1) if m else "-"
    for k, pat in (("Regierung ohne Likud", r"Regierung ohne Likud: (\d+) von"), ("Netanyahu gestürzt", r"Netanyahu gestürzt: (\d+) von"), ("Mittepartei über 30 Sitze (Läufe)", r"Mittepartei über 30 Sitze 2019 bis 2020: (\d+) von"), ("Frühe Wahl bis Mitte 2018, Block ab 61", r"Block ab 61: Wahl bis Mitte 2018 in (\d+ von \d+)")):
        m = re.search(pat, T); r[k] = m.group(1) if m else "-"
    m = re.search(r"Wahlen 2019 bis 2022, echt 5: \[([^\]]*)\]", T)
    if m: w = [int(x) for x in m.group(1).split(",")]; r["Läufe mit 5 oder mehr Wahlen 2019 bis 2022"] = sum(1 for x in w if x >= 5); r["Läufe mit 4 Wahlen"] = sum(1 for x in w if x == 4)
    lik = []; gl = []; gj = 0; gk = 0; ar = []; un = []; zh = []; uh = []; fr = 0; yb = 0
    for i in range(36):
        d = json.load(open("%s/%d.json" % (ord_, i))); x = d["2019a"]; L = x.get("listen", {})
        lik.append(x.get("likud", 0)); ar.append(x.get("arabisch", 0))
        g = [(k, v) for k, v in L.items() if "Gantz" in k]
        if g:
            if "Yesh Atid" in g[0][0]: gj += 1; gk += 1 if g[0][0].startswith("Partei Gantz") else 0
            elif "+" not in g[0][0]: gl.append(g[0][1])
        u = [v for k, v in L.items() if ("Awoda" in k or "Zionistische" in k) and "Yesh" not in k and "Gantz" not in k]
        if u: un.append(u[0])
        w = [str(z)[:10] for z in d["wahlen"]]
        if len(w) > 1 and "2019-01" <= w[1][:7] <= "2019-09": fr += 1
        e1 = w[1] if len(w) > 1 else "9"
        if any(("YB" in z or "Yisrael Beiteinu" in z) and z[:10] < e1 for z in d["erweiterung"]): yb += 1
    r["Likud erste Wahl 2019, Mitte (echt 35)"] = st.median(lik); r["Arabische Listen erste Wahl 2019, Mitte (echt 10)"] = st.median(ar)
    r["Gantz allein, Läufe und Sitze (Mitte)"] = "%d, %s" % (len(gl), st.median(gl) if gl else "-")
    r["Liste Gantz mit Yesh Atid, Läufe (davon Gantz vorn)"] = "%d (%d)" % (gj, gk)
    r["Union oder Arbeitspartei erste Wahl 2019, Mitte (echt 6)"] = st.median(un) if un else "-"
    r["Erste Wahl nach 2015 zwischen Januar und September 2019 (Läufe)"] = fr
    r["Yisrael Beiteinu tritt vor der ersten Wahl ein (Läufe)"] = yb
    return r
sp = [a.split("=") for a in sys.argv[1:]]; R = {n: lese(*(v.split(",") + [""])[:2]) for n, v in sp}
keys = list(next(iter(R.values())).keys())
print("| Größe | " + " | ".join(R) + " |"); print("| --- |" + " --- |" * len(R))
for k in keys: print("| " + k + " | " + " | ".join(str(R[n].get(k, "-")) for n in R) + " |")
