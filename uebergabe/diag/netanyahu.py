"""Netanyahu verlässt den Likud, je Messung Zahl der Läufe, Wege, und Läufe mit Likud unter 20 Sitzen an einer Wahl. Aufruf netanyahu.py vNNN ..."""
import json, glob, sys, collections
for v in sys.argv[1:]:
    n = 0; weg = collections.Counter(); faelle = []; u20 = 0
    for f in sorted(glob.glob(f"/tmp/erg_{v}/[0-9]*.json"), key=lambda x: int(x.split("/")[-1][:-5])):
        d = json.load(open(f)); n += 1
        e = [x for x in d.get("likud_weg") or [] if x[1] == "Benjamin Netanyahu"]
        if e:
            msg = " ".join(e[0][7]) if isinstance(e[0][7], list) else str(e[0][7])
            art = "Richtung" if "Richtung" in msg else ("gründen" if "gründen" in msg else ("Groll" if "Groll" in msg else msg[:40]))
            weg[art] += 1; faelle.append(f"{f.split('/')[-1][:-5]} {e[0][0][:7]} {art}")
        ws = [w for w in d.get("wahl_ergebnisse") or [] if "Knessetwahl" in w and not w.startswith("2015")]
        if any(int((w.split("Likud ")[1].split(",")[0]).split()[0]) < 20 for w in ws if "Likud " in w and w.split("Likud ")[1][:1].isdigit()): u20 += 1
    print(f"{v}: {sum(weg.values())} von {n}, Wege {dict(weg)}, Likud unter 20 an einer Wahl in {u20} Läufen | {'; '.join(faelle)}")
