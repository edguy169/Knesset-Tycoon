"""Messskript zum Bericht v25 (Folgeauftrag zu v24, Punkt 0). Kennzahlen aus einem Verlauf (Rohdaten je Lauf), nur Kennzahlen, keine
feste Prüfung. Aufruf: python3 uebergabe/diag/kennzahlen_spiel.py ORDNER
1. Pedersen-Index je Wahl gegen die vorige, nach derselben Regel wie echt (uebergabe/diag/echt/kennzahlen_echt.py): Listen zweier
   aufeinanderfolgender Wahlen, die eine Partei gemeinsam haben, bilden eine Einheit. Eine Abspaltung („X spaltet sich ab von Y“) zählt
   zu Y, ein Aufgehen („X schließt sich Y an“) ebenso. Gründungen durch Einzelne zählen als neu. Listen unter 1 % zählen als Andere.
2. Untergrenze für Wechsel einzelner Wähler je Stützstelle (aus dem Verlaufstest, eine Woche nach der Wahl gerechnet).
3. Lebensdauer neuer Parteien. Gegründete Parteien (gründet oder spaltet sich ab), auf die noch zwei Wahlen folgen. Weg heißt, an der
   zweiten Wahl danach ohne Sitz auf keiner Liste mit Sitzen, oder vorher aufgegangen oder aufgelöst. Echt (IDI) zählten nur Parteien,
   die in die Knesset kamen, deshalb beide Zahlen.
4. Wahlbeteiligung jüdisch und arabisch je Wahl im Spiel."""
import json, glob, sys, re, statistics as st, collections
def einheiten_pedersen(a0, a1, verbunden):
    l0 = [L for L in a0 if a0[L] >= 1.0]; l1 = [L for L in a1 if a1[L] >= 1.0]
    and0 = sum(v for L, v in a0.items() if v < 1.0); and1 = sum(v for L, v in a1.items() if v < 1.0)
    teile = lambda L: set(L.split("+"))
    knoten = [("0", L) for L in l0] + [("1", L) for L in l1]; el = {k: k for k in knoten}
    def fi(k):
        while el[k] != k: el[k] = el[el[k]]; k = el[k]
        return k
    for L in l0:
        for M in l1:
            t0 = teile(L) | {verbunden.get(p, p) for p in teile(L)}; t1 = teile(M) | {verbunden.get(p, p) for p in teile(M)}
            if t0 & t1: el[fi(("0", L))] = fi(("1", M))
    E = {}
    for k in knoten: E.setdefault(fi(k), []).append(k)
    s = sum(abs(sum(a1[L] for t, L in ks if t == "1") - sum(a0[L] for t, L in ks if t == "0")) for ks in E.values()) + abs(and1 - and0)
    return s / 2
for o in sys.argv[1:]:
    ped = collections.defaultdict(list); ub = collections.defaultdict(list); bj = collections.defaultdict(list); ba = collections.defaultdict(list)
    neu_alle = neu_weg = neu_k = neu_k_weg = 0; bsp = []
    for f in glob.glob(o + "/*.json"):
        d = json.load(open(f))
        aw = d.get("anteile_wahl") or []
        verb = {}   # Partei -> Partei, mit der sie verbunden ist (Abspaltung von, Aufgehen in)
        for x in d.get("spaltungen", []):
            m = re.match(r"\S+ (.+) spaltet sich ab von (.+?),", x)
            if m: verb[m.group(1)] = m.group(2)
        for x in d.get("schicksal", []):
            m = re.match(r"\S+ (.+) schließt sich (.+) an$", x)
            if m: verb[m.group(1)] = m.group(2)
        for i in range(1, len(aw)):
            # Andere ergänzen, damit die Summe 100 ist
            a0 = dict(aw[i - 1][1]); a1 = dict(aw[i][1])
            for a in (a0, a1): a["_Rest"] = max(0.0, 100 - sum(a.values()))
            ped[i].append(einheiten_pedersen(a0, a1, verb))
        for i, (t, k) in enumerate(d.get("kennzahlen_wahl") or []):
            if k.get("untergrenze_wechsel") is not None: ub[i].append(k["untergrenze_wechsel"])
            if "beteiligung_juedisch" in k: bj[i].append(k["beteiligung_juedisch"]); ba[i].append(k["beteiligung_arabisch"])
        # Lebensdauer
        wahlen = []
        for z in d.get("wahl_ergebnisse", []):
            tag = z[:10]; sitze = {}
            for t_ in z.split(" Knessetwahl ", 1)[1].split(", "):
                m = re.match(r"(.+) (\d+)$", t_)
                if m:
                    for p in m.group(1).split("+"): sitze[p] = sitze.get(p, 0) + int(m.group(2))
            wahlen.append((tag, sitze))
        gruend = {}
        for x in d.get("spaltungen", []):
            m = re.match(r"(\S+) .+ gründet (.+)$", x) or re.match(r"(\S+) (.+) spaltet sich ab von", x)
            if m:
                name = m.group(2) if "gründet" in x else m.group(2)
                gruend.setdefault(name, m.group(1))
        ende = {}
        for x in d.get("schicksal", []):
            m = re.match(r"(\S+) (.+?) (schließt sich .+ an|löst sich auf)$", x)
            if m: ende.setdefault(m.group(2), m.group(1))
        for p, t0 in gruend.items():
            nach = [w for w in wahlen if w[0] > t0]
            if len(nach) < 2: continue
            neu_alle += 1
            weg = (p in ende and ende[p] <= nach[1][0]) or nach[1][1].get(p, 0) == 0
            neu_weg += weg
            if nach[0][1].get(p, 0) > 0:
                neu_k += 1; neu_k_weg += weg
    m = lambda x: round(st.median(x), 1) if x else "-"
    print(o)
    print("  Pedersen je Wahl gegen die vorige (Median über die Läufe, Zahl der Fälle):", {i: (m(v), len(v)) for i, v in sorted(ped.items())})
    allp = [x for v in ped.values() for x in v]
    print("  Pedersen über alle Wahlen nach der Startwahl, Median", m(allp), "Mittel", round(st.mean(allp), 1) if allp else "-", "Fälle", len(allp), "| echt 25,9 (2015 auf April 2019), 9,2, 7,3, 11,5, 13,1, Mittel 13,4")
    print("  Untergrenze Wechsel einzelner Wähler je Stützstelle, Median je Wahl:", {i: (m(v), len(v)) for i, v in sorted(ub.items())})
    print(f"  neue Parteien mit zwei Wahlen danach {neu_alle}, davon weg {neu_weg} ({100 * neu_weg / max(1, neu_alle):.0f} %) | mit Sitzen an der ersten Wahl {neu_k}, davon weg {neu_k_weg} ({100 * neu_k_weg / max(1, neu_k):.0f} %) | echt seit 1996 6 von 12")
    print("  Beteiligung jüdisch je Wahl (Median):", {i: m(v) for i, v in sorted(bj.items())}, "arabisch:", {i: m(v) for i, v in sorted(ba.items())})
