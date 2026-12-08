"""Auswertung zu CN aus den JSON eines Verlaufs. Aufruf: python3 uebergabe/diag/cn_auswertung.py ORDNER"""
import json, glob, sys, collections
ord_ = sys.argv[1]; erw = []; weg = []; erste = collections.Counter(); ein = collections.Counter(); n = 0; frueh = 0; ybweg = collections.Counter()
for f in sorted(glob.glob(ord_ + "/*.json"), key=lambda x: int(x.split("/")[-1][:-5])):
    d = json.load(open(f)); n += 1
    w = [str(x)[:10] for x in d["wahlen"]]; e1 = w[1] if len(w) > 1 else "-"; erste[e1[:7]] += 1
    e = [x for x in d["erweiterung"] if x[:10] < e1]
    yb = [x for x in e if "YB" in x or "Yisrael Beiteinu" in x]
    ein[yb[0][:7] if yb else ("andere " + e[0][:7] if e else "keine")] += 1
    pw = [x for x in d["partner_weg"] if x[:10] < e1 and ("YB" in x or "Yisrael Beiteinu" in x)]
    ybweg[pw[0][:4] if pw else "bleibt"] += 1 if yb else 0
print("Läufe", n)
print("Erste Wahl nach 2015 (Monat, Läufe):", sorted(erste.items()))
print("Erweiterung vor der ersten Wahl (Monat des Eintritts von Yisrael Beiteinu):", sorted(ein.items()))
print("Yisrael Beiteinu nach dem Eintritt (Jahr des Austritts):", sorted(ybweg.items()))
