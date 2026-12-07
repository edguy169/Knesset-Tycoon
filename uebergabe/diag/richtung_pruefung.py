"""Feste Prüfung der Richtung (Grundregel vom 6. Dezember 2026). Ohne Ausgangswert muss in jedem Milieu und jedem Flügel die Partei, die
in der Richtung des Flügels am weitesten außen steht, bei den Kompromisslosen stärker sein als bei den Pragmatischen, und die
gemäßigteste umgekehrt. Außen heißt, Summe über die Achsen mit Richtung aus Richtung mal Gewicht mal Position. Verglichen werden die
Parteien, die in dem Flügel bei irgendeinem Anteil mindestens 3 % haben und dort zu Hause sind. Zu Hause ist eine Partei in jedem
ihrer Zielmilieus, und zwar in dem Flügel, dem sie am nächsten steht (mittlere Nähe zu den Stützstellen, für alle gleich gerechnet,
Entscheidung von Pascal zum Bericht v7). Jede Partei tritt für die Prüfung allein an, sonst schließt die Vorauswahl gegen einen
Listenpartner ganze Listen aus (2015 Otzma über Yachad) und verdeckt die Richtung.
Zweiter Teil, wer wählt wen (Erwartung von Pascal, Folgeauftrag zu v7, Punkt 4), siehe wer_waehlt_wen unten.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/richtung_pruefung.py [-v]   (Rückgabewert 1 bei einer Umkehrung)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
AUSSEN_FEST = {("Traditionelle", "Nationaler Flügel"): "Likud"}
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
    # zu Hause: Zielmilieu, und dort der Flügel, dem die Partei am nächsten steht
    import numpy as np
    heim = {}
    for p in W.PARTEIEN:
        for m in MM.ZIELMILIEUS.get(p, []):
            if m not in D["fluegel"]: continue
            nf = len(D["fluegel"][m]); j = W.PARTEIEN.index(p)
            nah = [sum(D["anteile"][m][an] * float((W.V["issue"][MM.GRUPPEN.index((m, an)), j, 243 * f:243 * (f + 1)] * W.V["wts"][MM.GRUPPEN.index((m, an)), 243 * f:243 * (f + 1)]).sum()
                                                   / max(1e-12, W.V["wts"][MM.GRUPPEN.index((m, an)), 243 * f:243 * (f + 1)].sum())) for an in MM.ANT) for f in range(nf)]
            heim[(m, p)] = int(np.argmax(nah))
    for m in MM.MIL:
        gi = {an: MM.GRUPPEN.index((m, an)) for an in MM.ANT}
        for f, fl in enumerate(D["fluegel"][m]):
            sh = {p: {an: 100 * float(R["share_PF"][gi[an], f, j]) for an in MM.ANT} for j, p in enumerate(W.PARTEIEN)}
            da = [p for p in sh if max(sh[p].values()) >= 3.0 and heim.get((m, p)) == f]
            sc = {p: sum(fl["richtung"][x] * D["gewichte"][m][x] * D["positionen"][p][x] for x in MM.ACH) / 100 for p in da}
            if len(da) < 2 or not any(fl["richtung"].values()): continue
            aus, gem = max(da, key=sc.get), min(da, key=sc.get)
            # Entscheidung AR von Pascal (7. Dezember 2026, Belege in Änderung 143 und im Kopf von tests/test_richtung.py): das harte Ende
            # der Traditionellen im Nationalen Flügel ist der Likud selbst, nicht eine religiöse Partei
            if AUSSEN_FEST.get((m, fl["name"])) in da: aus = AUSSEN_FEST[(m, fl["name"])]
            ok_a = sh[aus]["kompr"] > sh[aus]["prag"]; ok_g = sh[gem]["prag"] > sh[gem]["kompr"]
            z = f"{m:20s} {fl['name']:16s} außen {aus:16s} prag {sh[aus]['prag']:5.1f} prinz {sh[aus]['prinz']:5.1f} kompr {sh[aus]['kompr']:5.1f} {'ok  ' if ok_a else 'UMKEHRUNG'} | gemäßigt {gem:16s} prag {sh[gem]['prag']:5.1f} prinz {sh[gem]['prinz']:5.1f} kompr {sh[gem]['kompr']:5.1f} {'ok' if ok_g else 'UMKEHRUNG'}"
            zeilen.append(z)
            if laut: zeilen.append("        alle: " + "  ".join(f"{p[:8]} {sh[p]['prag']:.0f}/{sh[p]['prinz']:.0f}/{sh[p]['kompr']:.0f} ({sc[p]:+.0f})" for p in sorted(da, key=sc.get)))
            if not ok_a: fehler.append((m, fl["name"], aus, "außen"))
            if not ok_g: fehler.append((m, fl["name"], gem, "gemäßigt"))
    zeilen2, fehler2 = wer_waehlt_wen(W, MM, R)
    return zeilen + zeilen2, fehler + fehler2, land

def wer_waehlt_wen(W, MM, R):
    """Erwartung von Pascal (Folgeauftrag zu v7, Punkt 4), ohne Ausgangswert, jede Partei allein. S sind die Schwellen für „viel
    Abstand“ (höchstens die Hälfte), „mit Abstand“ (höchstens drei Viertel), „knapp vor oder gleich“ (höchstens 2 Punkte dahinter),
    „ähnlich“ (höchstens 10 Punkte auseinander) und „kaum“ (höchstens 10 %)."""
    D = W.M.D; z = []; f_ = []
    def zelle(m, fl, an):
        f = [x["name"] for x in D["fluegel"][m]].index(fl); g = MM.GRUPPEN.index((m, an))
        return {p: 100 * float(R["share_PF"][g, f, j]) for j, p in enumerate(W.PARTEIEN)}
    def fluegel(m, fl):   # alle Anteile des Flügels, nach Anteil gewogen
        out = {}
        for an in MM.ANT:
            for p, v in zelle(m, fl, an).items(): out[p] = out.get(p, 0.0) + D["anteile"][m][an] * v
        t = sum(D["anteile"][m][an] for an in MM.ANT); return {p: v / t for p, v in out.items()}
    def gruppe(m, an):    # alle Flügel der Gruppe
        g = MM.GRUPPEN.index((m, an)); return {p: 100 * float(R["share_P"][g, j]) for j, p in enumerate(W.PARTEIEN)}
    def pruef(name, ok, text):
        z.append(f"{name:58s} {'ok       ' if ok else 'ABWEICHUNG'} {text}")
        if not ok: f_.append(("wer wählt wen", name))
    def kurz(d, ps): return "  ".join(f"{p[:9]} {d.get(p, 0.0):.1f}" for p in ps)
    Z, NR = "Säkulares Zentrum", "Nationalreligiöse"
    d = zelle(Z, "Friedenslager", "prag"); pruef("Friedenslager pragmatisch, Arbeitspartei vorn", max(d, key=d.get) == "Awoda", kurz(d, ["Awoda", "Meretz", "Hatnua", "Yesh Atid"]))
    d = zelle(Z, "Friedenslager", "kompr"); pruef("Friedenslager kompromisslos, Meretz vorn", max(d, key=d.get) == "Meretz", kurz(d, ["Meretz", "Awoda", "Hatnua"]))
    # Entscheidung von Pascal vom 6. Dezember 2026 (zu Bericht v8): Yesh Atid vorn, Hatnua vor Meretz und Likud. Kulanu ist dort nicht zu Hause
    d = fluegel(Z, "Liberale Mitte")
    pruef("Liberale Mitte, Yesh Atid vorn, Hatnua vor Meretz und Likud", max(d, key=d.get) == "Yesh Atid" and d["Hatnua"] > max(d["Meretz"], d["Likud"]), kurz(d, ["Yesh Atid", "Hatnua", "Meretz", "Likud", "Awoda", "Kulanu"]))
    JH, TK, LI, OT = "Jüdisches Heim", "Tkuma", "Likud", "Otzma"
    # Entscheidung AR von Pascal (7. Dezember 2026): die Zelle verlangt nur, dass Likud und Jüdisches Heim beide vorn liegen
    d = gruppe(NR, "prag"); pruef("Nationalreligiöse pragmatisch, Likud und Jüdisches Heim vorn", set(sorted(d, key=d.get)[-2:]) == {JH, LI}, kurz(d, [JH, LI, TK, OT]))
    d = gruppe(NR, "prinz"); pruef("Nationalreligiöse prinzipientreu", d[JH] > d[TK] and d[TK] >= d[LI] - 2.0 and d[OT] <= 0.75 * min(d[TK], d[LI]), kurz(d, [JH, TK, LI, OT]))
    d = gruppe(NR, "kompr"); pruef("Nationalreligiöse kompromisslos", abs(d[TK] - d[JH]) <= 10.0 and min(d[TK], d[JH]) > d[OT] > d[LI] and d[LI] <= 10.0, kurz(d, [TK, JH, OT, LI]))
    # Entscheidung von Pascal vom 6. Dezember 2026 (zu Bericht v8): gemessen wird bei den kompromisslosen Kahanisten
    d = zelle(NR, "Kahanisten", "kompr"); pruef("Kahanisten kompromisslos, Otzma vorn", max(d, key=d.get) == OT, kurz(d, [OT, JH, TK, LI]))
    # Erweiterung vom 8. Dezember 2026 (173, Gegenflügel, von Pascal entschieden). Jeder neue Flügel hat eine eigene Erwartung, die
    # alten Zellen oben bleiben unverändert. Belege:
    # Falken im Säkularen Zentrum, Likud vorn. Im Norden Tel Avivs holte der Likud 2015 22 %, Kulanu 9 %, Yesh Atid 15 % (Jerusalem
    #   Post, Window on Israel, https://m.jpost.com/blogs/window-on-israel/ethnicity-religiosity-and-israeli-politics-395157).
    # Tauben der Säkularen Peripherie und der Traditionellen, Arbeitspartei vorn und vor Yesh Atid. In Städten fast ohne Säkulares
    #   Zentrum lag die Union 2015 vor Yesh Atid (Be'er Scheva 12 zu 8 %, Aschdod 9 zu 8 %, Entwicklungsstädte 7 zu 4 %, Ergebnisse
    #   2015 in den Daten des Spiels).
    # Säkular-liberale Mitte der Russischsprachigen, Yesh Atid vorn. 30 % der Russischsprachigen stehen in der Mitte und wählen vor
    #   allem Yesh Atid, 10 % Arbeitspartei und Meretz (Bronfman, https://www.ynetnews.com/articles/0,7340,L-4638074,00.html).
    # Moderate der Nationalreligiösen, Likud vorn. 2021 wählten 23 % der Nationalreligiösen Likud (IDI,
    #   https://en.idi.org.il/articles/39417). Ihr Anteil (7 %) ist an der Zelle „Nationalreligiöse kompromisslos“ oben geeicht,
    #   mit 8 % wird sie rot, er ist kein Datenwert.
    def hat(m, fl): return fl in [x["name"] for x in D["fluegel"][m]]
    if hat(Z, "Falken"):
        d = fluegel(Z, "Falken"); pruef("Falken im Säkularen Zentrum, Likud vorn", max(d, key=d.get) == LI, kurz(d, [LI, "Yesh Atid", "Kulanu", "Awoda"]))
    for m_ in ("Säkulare Peripherie", "Traditionelle"):
        if hat(m_, "Tauben"):
            d = fluegel(m_, "Tauben"); pruef(f"Tauben, {m_}, Arbeitspartei vorn", max(d, key=d.get) == "Awoda" and d["Awoda"] > d["Yesh Atid"], kurz(d, ["Awoda", "Yesh Atid", "Kulanu", LI]))
    if hat("Russischsprachige", "Säkular-liberale Mitte"):
        d = fluegel("Russischsprachige", "Säkular-liberale Mitte"); pruef("Säkular-liberale Mitte der Russischsprachigen, Yesh Atid vorn", max(d, key=d.get) == "Yesh Atid", kurz(d, ["Yesh Atid", "Awoda", "Kulanu", "Yisrael Beiteinu"]))
    if hat(NR, "Moderate"):
        d = fluegel(NR, "Moderate"); pruef("Moderate der Nationalreligiösen, Likud vorn", max(d, key=d.get) == LI, kurz(d, [LI, "Kulanu", JH, TK]))
    return z, f_
if __name__ == "__main__":
    z, f, land = pruefen("-v" in sys.argv)
    print("\n".join(z)); print("ohne Ausgangswert im Land:", {k: round(v, 2) for k, v in land.items()}); print("Umkehrungen:", len(f), f)
    sys.exit(1 if f else 0)
