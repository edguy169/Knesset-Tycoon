"""FBJ (Entscheidung Pascal 15. Dezember 2026). Anspruch an den Block der Startwahl über beide Startwert-Sätze zusammen (72 Läufe),
10 % und 90 % der Läufe im Bereich 60 bis 62. Dazu Läufe, in denen jede Liste auf einen Sitz stimmt. Aufruf startwahl72.py vSTART0 vSTART100"""
import json, glob, sys
echt = {'Likud': 30, 'Zionistische Union': 24, 'Vereinte Liste': 13, 'Yesh Atid': 11, 'Kulanu': 10, 'Jüdisches Heim': 8, 'Shas': 7, 'Yisrael Beiteinu': 6, 'UTJ': 6, 'Meretz': 5}
R = [json.load(open(f)) for v in sys.argv[1:] for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json")]
bl = sorted(r["block_2015"] for r in R); n = len(bl)
q = lambda p: bl[min(n - 1, max(0, int(round(p * (n - 1)))))]
ok = 60 <= q(.1) and q(.9) <= 62
treffer = sum(1 for r in R if all(abs(r["sitze_2015"].get(L, 0) - k) <= 1 for L, k in echt.items()))
print(f"Startwahl über {n} Läufe, Block {dict((b, bl.count(b)) for b in sorted(set(bl)))}, 10 % {q(.1)}, 90 % {q(.9)}, {'ok' if ok else 'NEIN'}; jede Liste auf einen Sitz in {treffer} von {n} ({treffer/n:.0%}, Anspruch 30 von 36)")
