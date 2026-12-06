"""Feste Prüfung der Richtung (Grundregel vom 6. Dezember 2026). Ohne Ausgangswert muss in jedem Milieu und jedem Flügel die Partei, die
in der Richtung des Flügels am weitesten außen steht, bei den Kompromisslosen stärker sein als bei den Pragmatischen, und die
gemäßigteste umgekehrt. Außen heißt, Summe über die Achsen mit Richtung aus Richtung mal Gewicht mal Position. Verglichen werden die
Parteien, die in dem Flügel bei irgendeinem Anteil mindestens 3 % haben. Jede Partei tritt für die Prüfung allein an, sonst
schließt die Vorauswahl gegen einen Listenpartner ganze Listen aus (2015 Otzma über Yachad) und verdeckt die Richtung.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/richtung_pruefung.py [-v]   (Rückgabewert 1 bei einer Umkehrung)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
def pruefen(laut=False):
    from kern import waehler as W, spiel
    import kern.modell as MM
    s = spiel.neues_spiel(0)
    start = {L: list(ps) for L, ps in W._START_LISTEN.items()}; listen = {p: [p] for ps in start.values() for p in ps}
    alt = dict(W.PARTEI_ASC)
    for p in W.PARTEI_ASC:
        if W.PARTEI_ASC[p] > -40: W.PARTEI_ASC[p] = 0.0
    try:
        a, _ = W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R; land = {L: 100 * v * (1 - W.ANDERE_ANTEIL) for L, v in a.items()}
    finally:
        W.PARTEI_ASC.update(alt); W.anteile_land(asc=W.setze_listen(start))
    D = W.M.D; fehler = []; zeilen = []
    for m in MM.MIL:
        gi = {an: MM.GRUPPEN.index((m, an)) for an in MM.ANT}
        for f, fl in enumerate(D["fluegel"][m]):
            sh = {p: {an: 100 * float(R["share_PF"][gi[an], f, j]) for an in MM.ANT} for j, p in enumerate(W.PARTEIEN)}
            da = [p for p in sh if max(sh[p].values()) >= 3.0]
            sc = {p: sum(fl["richtung"][x] * D["gewichte"][m][x] * D["positionen"][p][x] for x in MM.ACH) / 100 for p in da}
            if len(da) < 2 or not any(fl["richtung"].values()): continue
            aus, gem = max(da, key=sc.get), min(da, key=sc.get)
            ok_a = sh[aus]["kompr"] > sh[aus]["prag"]; ok_g = sh[gem]["prag"] > sh[gem]["kompr"]
            z = f"{m:20s} {fl['name']:16s} außen {aus:16s} prag {sh[aus]['prag']:5.1f} prinz {sh[aus]['prinz']:5.1f} kompr {sh[aus]['kompr']:5.1f} {'ok  ' if ok_a else 'UMKEHRUNG'} | gemäßigt {gem:16s} prag {sh[gem]['prag']:5.1f} prinz {sh[gem]['prinz']:5.1f} kompr {sh[gem]['kompr']:5.1f} {'ok' if ok_g else 'UMKEHRUNG'}"
            zeilen.append(z)
            if laut: zeilen.append("        alle: " + "  ".join(f"{p[:8]} {sh[p]['prag']:.0f}/{sh[p]['prinz']:.0f}/{sh[p]['kompr']:.0f} ({sc[p]:+.0f})" for p in sorted(da, key=sc.get)))
            if not ok_a: fehler.append((m, fl["name"], aus, "außen"))
            if not ok_g: fehler.append((m, fl["name"], gem, "gemäßigt"))
    return zeilen, fehler, land
if __name__ == "__main__":
    z, f, land = pruefen("-v" in sys.argv)
    print("\n".join(z)); print("ohne Ausgangswert im Land:", {k: round(v, 2) for k, v in land.items()}); print("Umkehrungen:", len(f), f)
    sys.exit(1 if f else 0)
