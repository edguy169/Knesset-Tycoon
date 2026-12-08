"""Messskript zum Bericht v24 (DL, 216). Liest die Ausgaben von zufriedenheit_quellen.py (Zeilen mit ##) je Variante und zählt bis
Mitte 2018 die Partner auf Stufe 3 oder schlechter (tiefster Wert unter 30), Austritte und Rauswürfe, Läufe mit vorgezogener Wahl
und die Abzüge aus Verfahren. Aufruf: python3 uebergabe/diag/dl_auswertung.py NAME=DATEI ..."""
import json, sys, collections
for arg in sys.argv[1:]:
    name, f = arg.split("=", 1)
    R = [json.loads(z[2:]) for z in open(f) if z.startswith("##")]
    st3 = sum(1 for r in R for k, v in r["tief"].items() if v < 30)
    st3_laeufe = sum(1 for r in R if any(v < 30 for v in r["tief"].values()))
    weg = sum(len(r["weg"]) for r in R); fruehwahl = sum(1 for r in R if r["ende"] < "2018-06-30")
    verf = collections.Counter(); verf_n = collections.Counter()
    for r in R:
        for k, v in r["abzug"].items():
            if "personen.py" in k: verf[k.split(" ")[1]] += v; verf_n[k.split(" ")[1]] += r["zahl"][k]
    top = collections.Counter()
    for r in R:
        for k, v in r["abzug"].items(): top[k] += v
    print(f"{name}: {len(R)} Läufe | Partner auf Stufe 3 oder schlechter {st3} (in {st3_laeufe} Läufen) | Austritte und Rauswürfe {weg} | Wahl vor Juli 2018 {fruehwahl}")
    print("   Abzüge aus Verfahren je Lauf", {k: round(v / len(R), 1) for k, v in verf.items()}, "Fälle", dict(verf_n))
    print("   größte Abzüge je Lauf", [(k, round(v / len(R), 1)) for k, v in top.most_common(6)])
