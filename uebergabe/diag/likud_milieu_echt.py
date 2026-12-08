"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 20:46 Uhr, Punkt 2). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/likud_milieu_echt.py LAUF
Vergleicht die Stimmenanteile nach Parteifamilien in Orten, die für ein Milieu stehen, mit den amtlichen Ergebnissen 2015 und April
2019 (Zentrale Wahlkommission, Ergebnisse je Ort, gerechnet mit uebergabe/diag/echt/wahl_echt_sektoren.py). Im Spiel gemessen in der
letzten Woche vor der Startwahl und in der letzten Woche vor der ersten Wahl ab 2019. Dazu je Milieu im ganzen Land. Nur lesen."""
import sys, datetime, json; sys.path.insert(0, ".")
import numpy as np
from kern import spiel, waehler as W, modell as MM
FAM = ("Likud", "Kulanu", "nationalreligiös", "Shas", "UTJ", "Yisrael Beiteinu", "Mitte-links", "arabisch", "aus dem Likud")
def fam(p):
    if p == "Likud": return "Likud"
    if p == "Kulanu": return "Kulanu"
    if p in ("Jüdisches Heim", "Tkuma", "Yachad", "Otzma", "Partei Bennett", "Zehut"): return "nationalreligiös"
    if p in ("Shas", "UTJ", "Yisrael Beiteinu"): return p
    if p in ("Hadash", "Ra'am", "Balad", "Ta'al", "Vereinte Liste"): return "arabisch"
    if p in ("Partei Sa'ar", "Partei Regev", "Partei Danon", "Partei Netanyahu", "Partei Erdan", "Partei Katz"): return "aus dem Likud"
    return "Mitte-links"
# echt, Anteile an den gültigen Stimmen in Prozent (2015, April 2019). Nationalreligiös 2015 Jüdisches Heim und Yachad, 2019 Union der
# Rechten, Neue Rechte und Zehut. Mitte-links 2015 Union, Yesh Atid, Meretz, 2019 Blau-Weiß, Arbeitspartei, Meretz, Gesher
ECHT = {"Entwicklungsstädte": ({"Likud": 37.8, "Kulanu": 7.6, "nationalreligiös": 14.2, "Shas": 14.7, "UTJ": 3.7, "Yisrael Beiteinu": 9.2, "Mitte-links": 11.3, "arabisch": 0.1},
                               {"Likud": 44.0, "Kulanu": 4.2, "nationalreligiös": 11.4, "Shas": 14.8, "UTJ": 5.1, "Yisrael Beiteinu": 6.9, "Mitte-links": 12.7, "arabisch": 0.1}),
        "Nationalreligiöse": ({"Likud": 18.2, "Kulanu": 0.8, "nationalreligiös": 76.6, "Shas": 0.8, "UTJ": 0.5, "Yisrael Beiteinu": 1.5, "Mitte-links": 0.7, "arabisch": 0.0},
                              {"Likud": 19.3, "Kulanu": 0.4, "nationalreligiös": 75.7, "Shas": 1.2, "UTJ": 0.9, "Yisrael Beiteinu": 0.8, "Mitte-links": 1.5, "arabisch": 0.0}),
        "Be'er Scheva": ({"Likud": 37.7, "Kulanu": 8.8, "nationalreligiös": 11.0, "Shas": 6.4, "UTJ": 0.7, "Yisrael Beiteinu": 12.1, "Mitte-links": 21.2, "arabisch": 0.5},
                         {"Likud": 43.0, "Kulanu": 3.9, "nationalreligiös": 11.7, "Shas": 6.0, "UTJ": 1.3, "Yisrael Beiteinu": 9.5, "Mitte-links": 23.3, "arabisch": 0.4}),
        "Aschdod": ({"Likud": 31.5, "Kulanu": 7.6, "nationalreligiös": 8.5, "Shas": 10.5, "UTJ": 9.8, "Yisrael Beiteinu": 13.4, "Mitte-links": 17.2, "arabisch": 0.0},
                    {"Likud": 33.9, "Kulanu": 3.7, "nationalreligiös": 6.6, "Shas": 11.4, "UTJ": 11.7, "Yisrael Beiteinu": 12.4, "Mitte-links": 19.7, "arabisch": 0.1}),
        "Tel Aviv-Jaffa": ({"Likud": 18.2, "Kulanu": 6.9, "nationalreligiös": 4.5, "Shas": 3.9, "UTJ": 1.0, "Yisrael Beiteinu": 2.1, "Mitte-links": 58.9, "arabisch": 3.2},
                           {"Likud": 19.3, "Kulanu": 2.4, "nationalreligiös": 5.1, "Shas": 3.2, "UTJ": 0.9, "Yisrael Beiteinu": 1.4, "Mitte-links": 65.0, "arabisch": 2.3}),
        "Haifa": ({"Likud": 20.7, "Kulanu": 8.5, "nationalreligiös": 6.5, "Shas": 2.2, "UTJ": 3.3, "Yisrael Beiteinu": 8.0, "Mitte-links": 41.1, "arabisch": 8.3},
                  {"Likud": 23.7, "Kulanu": 5.1, "nationalreligiös": 6.7, "Shas": 2.0, "UTJ": 3.6, "Yisrael Beiteinu": 7.3, "Mitte-links": 44.6, "arabisch": 6.1}),
        "Jerusalem": ({"Likud": 24.2, "Kulanu": 4.7, "nationalreligiös": 15.5, "Shas": 12.0, "UTJ": 21.1, "Yisrael Beiteinu": 2.4, "Mitte-links": 17.9, "arabisch": 1.2},
                      {"Likud": 24.8, "Kulanu": 2.0, "nationalreligiös": 14.0, "Shas": 13.8, "UTJ": 23.3, "Yisrael Beiteinu": 1.6, "Mitte-links": 19.5, "arabisch": 0.8}),
        "Land": ({"Likud": 23.4, "Kulanu": 7.5, "nationalreligiös": 9.7, "Shas": 5.7, "UTJ": 5.0, "Yisrael Beiteinu": 5.1, "Mitte-links": 31.4, "arabisch": 10.6},
                 {"Likud": 26.5, "Kulanu": 3.5, "nationalreligiös": 9.7, "Shas": 6.0, "UTJ": 5.8, "Yisrael Beiteinu": 4.0, "Mitte-links": 35.9, "arabisch": 7.8})}
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed)
def bild():
    a, _ = W.anteile_land(); D = W.M.D; out = {}
    def zu(vec):
        t = float(np.sum(vec)) or 1.0; d = {f: 0.0 for f in FAM}
        for L, v in zip(W.LN, vec): d[fam(W.LISTEN[L][0])] += 100.0 * float(v) / t
        return d
    out["Land"] = zu(np.array([a[L] for L in W.LN]))
    for k in ("Entwicklungsstädte", "Nationalreligiöse"):
        R = MM.SEKTOREN[k]; st, _ = W.M.region({m: R["wb"] * f for m, f in MM.SEKTOR_MIX[k].items()}, ort=k); out[k] = zu(st)
    for c in ("Be'er Scheva", "Aschdod", "Tel Aviv-Jaffa", "Haifa", "Jerusalem"):
        R = MM.STAEDTE[c]; st, _ = W.M.region({m: R["wb"] * D["regionen"][c]["anteile"][m] for m in MM.MIL}, ort=c); out[c] = zu(st)
    mil = {}
    for m in MM.MIL:
        st, _ = W.M.region({m: 100000.0}); mil[m] = zu(st)
    return out, mil
def vor_wahl(ab):
    while True:
        t = s.termine.get("knesset")
        if t and t >= ab and 0 < (t - s.datum).days <= 7: return
        spiel.woche(s)
        if s.datum.year > 2021: return
vor_wahl(datetime.date(2015, 1, 1)); b15, m15 = bild(); d15 = s.datum
spiel.woche(s); spiel.woche(s)
vor_wahl(datetime.date(2019, 1, 1)); b19, m19 = bild(); d19 = s.datum
print("##", json.dumps({"lauf": seed, "d15": str(d15), "d19": str(d19), "b15": b15, "b19": b19, "m15": m15, "m19": m19, "listen": {L: ps for L, ps in W.LISTEN.items()}}, ensure_ascii=False))
if "leise" not in sys.argv:
    for k in ECHT:
        print(k)
        for f in FAM[:-1]:
            e15, e19 = ECHT[k][0][f], ECHT[k][1][f]
            print("   %-18s Spiel %5.1f -> %5.1f (%+5.1f) | echt %5.1f -> %5.1f (%+5.1f)" % (f, b15[k][f], b19[k][f], b19[k][f] - b15[k][f], e15, e19, e19 - e15))
