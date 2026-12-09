"""Messskript zum Bericht v25 (Folgeauftrag zu v24, Punkt 0). Aus den amtlichen Ergebnissen je Ort (uebergabe/daten/wahl_echt):
Pedersen-Index je Wahl gegen die vorige und Wahlbeteiligung in jüdischen und arabischen Orten und in Hochburgen des Likud.
Nur mit python3 -I aufrufen. Zuordnung der Buchstaben zu Listen und Bestandteilen aus dem Gedächtnis, geprüft an den Stimmanteilen.

Regel für Fusionen und Spaltungen (gilt genauso im Spiel, uebergabe/diag/kennzahlen_spiel.py): Listen zweier aufeinanderfolgender
Wahlen, die eine Partei gemeinsam haben, bilden mit allen so verbundenen Listen eine Einheit. Eine Abspaltung einer Partei zählt als
Teil der alten Partei (Neue Rechte aus dem Jüdischen Heim), eine Gründung durch einzelne Übergetretene nicht (Telem, Neue Hoffnung,
Gesher). Gesher 2021 stellte auf der Liste des Likud nur Orly Levy und ging im Likud auf, das verbindet nicht (sonst wären
2020 auf 2021 Likud, Arbeitspartei und Meretz eine Einheit, Pedersen 11,5 statt 16,3). Listen unter 1 % zählen zusammen als Andere. Pedersen ist die halbe Summe der Beträge der Veränderung aller Einheiten."""
import csv, io, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "daten", "wahl_echt")
DATEI = {"2015": "knesset_20_2015_settlements.csv", "2019a": "knesset_21_2019_settlements.csv", "2019b": "knesset_22_2019_settlements.csv",
         "2020": "knesset_23_2020_settlements.csv", "2021": "knesset_24_2021_settlements.csv", "2022": "knesset_25_2022_settlements.csv"}
LISTEN = {
 "2015": {"מחל": "Likud", "אמת": "Awoda+Hatnua", "ודעם": "Hadash+Raam+Balad+Taal", "פה": "YeshAtid", "כ": "Kulanu", "טב": "JH+Tkuma+NeueRechte",
          "שס": "Shas", "ל": "YB", "ג": "UTJ", "מרצ": "Meretz", "קץ": "Yachad+Otzma"},
 "2019a": {"מחל": "Likud", "פה": "Hosen+YeshAtid+Telem", "שס": "Shas", "ג": "UTJ", "ום": "Hadash+Taal", "אמת": "Awoda", "ל": "YB", "טב": "JH+Tkuma+Otzma",
           "מרצ": "Meretz", "כ": "Kulanu", "דעם": "Raam+Balad", "נ": "NeueRechte", "ז": "Zehut", "נר": "Gesher"},
 "2019b": {"פה": "Hosen+YeshAtid+Telem", "מחל": "Likud+Kulanu", "ודעם": "Hadash+Raam+Balad+Taal", "שס": "Shas", "ל": "YB", "ג": "UTJ",
           "טב": "JH+Tkuma+NeueRechte", "אמת": "Awoda+Gesher", "מרצ": "Meretz+Barak", "כף": "Otzma"},
 "2020": {"מחל": "Likud", "פה": "Hosen+YeshAtid+Telem", "ודעם": "Hadash+Raam+Balad+Taal", "שס": "Shas", "ג": "UTJ", "אמת": "Awoda+Gesher+Meretz",
          "ל": "YB", "טב": "JH+Tkuma+NeueRechte"},
 "2021": {"מחל": "Likud", "פה": "YeshAtid", "שס": "Shas", "כן": "Hosen", "ב": "NeueRechte+JH", "אמת": "Awoda", "ג": "UTJ", "ל": "YB",
          "ט": "Tkuma+Otzma+Noam", "ודעם": "Hadash+Balad+Taal", "ת": "NeueHoffnung", "מרצ": "Meretz", "עם": "Raam"},
 "2022": {"מחל": "Likud", "פה": "YeshAtid", "ט": "Tkuma+Otzma+Noam", "כן": "Hosen+NeueHoffnung", "שס": "Shas", "ג": "UTJ", "ל": "YB", "עם": "Raam",
          "ום": "Hadash+Taal", "אמת": "Awoda", "מרצ": "Meretz", "ד": "Balad", "ב": "JH"},
}
def lies(f):
    raw = open(os.path.join(D, f), "rb").read()
    for enc in ("utf-8-sig", "cp1255"):
        try: t = raw.decode(enc); break
        except Exception: pass
    r = list(csv.reader(io.StringIO(t))); h = [x.strip() for x in r[0]]
    return h, r[1:]
def zahl(x):
    try: return int(float(x or 0))
    except Exception: return 0
def anteile(w):
    h, rows = lies(DATEI[w]); i0 = h.index("כשרים") + 1
    tot = {}; k = 0
    for row in rows:
        k += zahl(row[h.index("כשרים")])
        for j in range(i0, len(h)): tot[h[j]] = tot.get(h[j], 0) + zahl(row[j])
    a = {}
    for L, n in tot.items():
        name = LISTEN[w].get(L)
        if name and 100 * n / k >= 1.0: a[name] = a.get(name, 0) + 100 * n / k
        else: a["Andere"] = a.get("Andere", 0) + 100 * n / k
    return a
def pedersen(a0, a1):
    """Einheiten nach der Regel oben, Rückgabe Index und Einheiten."""
    l0 = [L for L in a0 if L != "Andere"]; l1 = [L for L in a1 if L != "Andere"]
    teile = lambda L: set(L.split("+"))
    knoten = [("0", L) for L in l0] + [("1", L) for L in l1]; eltern = {k: k for k in knoten}
    def finde(k):
        while eltern[k] != k: eltern[k] = eltern[eltern[k]]; k = eltern[k]
        return k
    for L in l0:
        for M in l1:
            if teile(L) & teile(M): eltern[finde(("0", L))] = finde(("1", M))
    einheiten = {}
    for k in knoten: einheiten.setdefault(finde(k), []).append(k)
    summe = 0.0
    for ks in einheiten.values():
        x0 = sum(a0[L] for t, L in ks if t == "0"); x1 = sum(a1[L] for t, L in ks if t == "1"); summe += abs(x1 - x0)
    summe += abs(a1.get("Andere", 0) - a0.get("Andere", 0))
    return summe / 2, len(einheiten)
if __name__ == "__main__":
    W = list(DATEI); A = {w: anteile(w) for w in W}
    for w in W:
        rest = [L for L in A[w] if L != "Andere"]
        print(w, "Listen ab 1 %:", len(rest), "Andere %.1f" % A[w].get("Andere", 0))
    for w0, w1 in zip(W, W[1:]):
        p, n = pedersen(A[w0], A[w1]); print(f"Pedersen {w0} auf {w1}: {p:.1f} ({n} Einheiten)")
    # Wahlbeteiligung, arabische Orte = Orte mit mindestens 50 % für arabische Listen 2015, Hochburgen des Likud = Likud 2015 ab 35 %
    h, rows = lies(DATEI["2015"]); i0 = h.index("כשרים") + 1
    arab, likud = set(), set()
    for row in rows:
        k = zahl(row[h.index("כשרים")]) or 1; ort = row[h.index("סמל ישוב")].strip()
        if zahl(row[h.index("ודעם")]) / k >= 0.5: arab.add(ort)
        elif zahl(row[h.index("מחל")]) / k >= 0.35 and k >= 2000: likud.add(ort)
    print("Orte arabisch", len(arab), "Hochburgen des Likud", len(likud))
    for w in W:
        h, rows = lies(DATEI[w]); out = {}
        for row in rows:
            ort = row[h.index("סמל ישוב")].strip(); kl = "arabisch" if ort in arab else "jüdisch und gemischt"
            for k_ in (kl, "Likud-Hochburg" if ort in likud else None):
                if k_: b, v = out.get(k_, (0, 0)); out[k_] = (b + zahl(row[h.index("בזב")]), v + zahl(row[h.index("מצביעים")]))
        print(w, "Beteiligung", ", ".join(f"{k} {100 * v / b:.1f}" for k, (b, v) in out.items()))
