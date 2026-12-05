"""Gemeinsame Listen bei den tatsächlichen Wahlen der Läufe in /tmp/verlauf, 2019 bis 2022. Häufigkeit je Liste, Listen des Likud,
Listen ab 28 Sitzen. Aufruf: python3 uebergabe/diag/listen_zaehlen.py"""
import json, glob, re, collections
C = collections.Counter(); G = []; n = 0; lik = collections.Counter()
for f in glob.glob("/tmp/verlauf/*.json"):
    for z in json.load(open(f))["wahl_ergebnisse"]:
        if not "2018" < z[:4] < "2023": continue
        n += 1
        for t in z.split("Knessetwahl ", 1)[1].split(", "):
            m = re.match(r"(.+) (\d+)$", t)
            if m and "+" in m.group(1):
                ps = m.group(1).split("+"); C["+".join(sorted(ps))] += 1
                if "Likud" in ps:
                    lik["Likud auf einer Liste"] += 1
                    if "Otzma" in ps or "Yachad" in ps: lik["Likud mit Otzma oder Yachad"] += 1
                if int(m.group(2)) >= 28: G.append((int(m.group(2)), m.group(1), z[:10]))
print("Wahlen 2019 bis 2022:", n, dict(lik))
for k, v in C.most_common(16): print(f"{v:4d}  {k}")
print("Listen ab 28 Sitzen:", len(G), sorted(G, reverse=True)[:10])
