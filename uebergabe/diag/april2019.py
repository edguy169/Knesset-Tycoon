"""Auswertung der Läufe des Verlaufstests für den Stichtag 9. April 2019 (Wahlabsicht, als wäre Wahl). Gantz allein oder auf einer
Liste, Größe der Listen der Mitte, Listen rechts vom Likud, arabische Listen, Stimmen unter der Hürde je Lager.
Aufruf nach dem Verlaufstest: python3 uebergabe/diag/april2019.py [Ordner, sonst /tmp/verlauf]"""
import json, glob, sys
R = [json.load(open(f)) for f in sorted(glob.glob((sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf") + "/*.json"))]
def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))] if v else None
def band(v): return f"{q(v, .1)}, {q(v, .5)}, {q(v, .9)} (n {len(v)})" if v else "keine"
ARAB = ("Hadash", "Ra'am", "Balad", "Ta'al", "Vereinte Liste"); RE = ("Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Zehut")
allein, mit_ya, mit_and, ohne = [], [], [], 0; awoda_neben = []; rechts_l = []; arab = []; arab_n = []; unter_r = []; zehut = []; kulanu = []; yb = []; likud = []; ya_allein = []
for r in R:
    w = (r.get("2019a") or {}).get("wahl") or {}; L = w.get("listen") or {}
    g = [(k, n) for k, n in L.items() if "Gantz" in k]
    if not g: ohne += 1
    for k, n in g:
        if "+" not in k: allein.append(n)
        elif "Yesh Atid" in k:
            mit_ya.append(n); awoda_neben += [m for kk, m in L.items() if "Awoda" in kk or "Zionistische" in kk]
        else: mit_and.append((k, n))
    rechts_l.append(sum(n for k, n in L.items() if any(x in k for x in RE) or (k.startswith("Partei ") and "Gantz" not in k and False)))
    arab.append(sum(n for k, n in L.items() if any(x in k for x in ARAB))); arab_n.append(sum(1 for k, n in L.items() if any(x in k for x in ARAB)))
    unter_r.append((w.get("unter") or {}).get("rechts", 0.0))
    zehut.append(sum(n for k, n in L.items() if "Zehut" in k)); kulanu.append(sum(n for k, n in L.items() if k == "Kulanu")); yb.append(sum(n for k, n in L.items() if k == "Yisrael Beiteinu"))
    likud.append(sum(n for k, n in L.items() if k == "Likud")); ya_allein += [n for k, n in L.items() if k == "Yesh Atid"]
print(f"{len(R)} Läufe, erste Knessetwahl 2019 (seit v153, vorher Wahlabsicht am 9. April 2019), unten, Mitte, oben (10, 50, 90 %)")
print("Gantz allein, Sitze:", band(allein), "| auf Liste mit Yesh Atid:", band(mit_ya), "| andere Liste:", len(mit_and), sorted(mit_and, key=lambda x: -x[1])[:6], "| ohne Liste Gantz:", ohne)
print("Arbeitspartei neben der Liste Gantz mit Yesh Atid:", band(awoda_neben), "| Yesh Atid allein:", band(ya_allein))
print("Likud allein:", band(likud), "| Listen rechts vom Likud (Jüdisches Heim, Tkuma, Otzma, Yachad, Zehut):", band(rechts_l), "| davon Zehut mit Sitz in", sum(1 for z in zehut if z), "Läufen")
print("rechts unter der Hürde in % der Stimmen:", band([round(x, 1) for x in unter_r]), "| Läufe mit mehr als 2 %:", sum(1 for x in unter_r if x > 2))
print("arabische Listen, Sitze:", band(arab), "| Zahl der arabischen Listen mit Sitz:", {k: arab_n.count(k) for k in sorted(set(arab_n))})
print("Kulanu:", band(kulanu), "| Yisrael Beiteinu:", band(yb), "| größte Liste der Mitte:", band([(r.get("2019a") or {}).get("wahl", {}).get("mitte_max", 0) for r in R]))
