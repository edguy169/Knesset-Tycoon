"""Alte Listen je Ereignis Listen, gehalten oder zerbrochen, aus den Läufen in /tmp/verlauf (Feld listen_bilanz).
Aufruf: python3 uebergabe/diag/listen_bilanz.py [Verzeichnis] [von] [bis]"""
import json, glob, sys, collections
v = sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf"; von = sys.argv[2] if len(sys.argv) > 2 else "2019"; bis = sys.argv[3] if len(sys.argv) > 3 else "2023"
E = 0; mind1 = 0; C = collections.Counter(); W = collections.Counter(); je = collections.defaultdict(lambda: [0, 0])
for f in glob.glob(v + "/*.json"):
    for dat, bil in json.load(open(f)).get("listen_bilanz", []):
        if not von <= dat[:4] < bis or not bil: continue
        E += 1; br = 0
        for name, haelt, weg, fehlt in bil:
            C["gehalten" if haelt else "zerbrochen"] += 1; br += not haelt; je[name][0 if haelt else 1] += 1
            for x in weg: W[x] += 1
        mind1 += br > 0
print(f"Ereignisse Listen mit alten Listen {von} bis {bis}: {E}, davon mit mindestens einer zerbrochenen Liste {mind1}. Alte Listen", dict(C))
for k, (h, z) in sorted(je.items(), key=lambda t: -(t[1][0] + t[1][1]))[:10]: print(f"  {k:45s} gehalten {h:3d} zerbrochen {z:3d}")
print("wer ging:", W.most_common(10))
