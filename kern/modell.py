"""Rechentest Startbild 2015, vektorisierte Fassung des Wählermodells aus dem Konzept.

Gruppen = Milieu x Anteil (prag, prinz, kompr). Jede Gruppe wird auf jeder Achse
durch 3 Punkte (Mitte und Streuung) dargestellt, zusammen 243 Wählerpunkte.
"""
import json, itertools, math, copy
import numpy as np
from .sitze import bader_ofer

import os
BASIS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten") + "/"
D0 = json.load(open(BASIS + "daten_2015.json", encoding="utf-8"))
# v338 (Lücke 229, Doc Wahlbeteiligung 2015) Grundwerte je Milieu und Anteil aus der Doc-Tabelle, schon mit dem Wahlkampf aller
# Computerparteien geeicht und mit dem Faktor je Milieu angepasst. Der Faktor tfak aus wbet2.json fällt deshalb weg
BETEILIGUNG_DOC = {"Säkulares Zentrum": (75.4, 88.0, 80.3), "Säkulare Peripherie": (56.9, 66.1, 59.6), "Traditionelle": (69.9, 80.5, 73.8),
                   "Nationalreligiöse": (71.0, 81.6, 74.9), "Ultraorthodoxe": (77.4, 88.2, 81.4), "Russischsprachige": (52.8, 63.0, 56.6),
                   "Arabische Bürger": (59.6, 69.5, 63.2), "Drusen": (47.7, 56.8, 51.3)}
for _m, _w in BETEILIGUNG_DOC.items():
    if _m in D0["beteiligung"]:
        for _a, _v in zip(("prag", "prinz", "kompr"), _w): D0["beteiligung"][_m][_a] = _v / 100
STAEDTE = json.load(open(BASIS + "staedte_2015.json", encoding="utf-8"))
SEKTOREN = json.load(open(BASIS + "sektoren_2015.json", encoding="utf-8"))

MIL = D0["milieus"]
ACH = ["W", "R", "S", "F", "N"]
ANT = ["prag", "prinz", "kompr"]
GRUPPEN = [(m, a) for m in MIL for a in ANT]

LISTEN = {
    "Likud": ["Likud"],
    "Zionistische Union": ["Awoda", "Hatnua"],
    "Vereinte Liste": ["Hadash", "Ra'am", "Balad", "Ta'al"],
    "Yesh Atid": ["Yesh Atid"],
    "Kulanu": ["Kulanu"],
    "Jüdisches Heim": ["Jüdisches Heim", "Tkuma"],
    "Shas": ["Shas"],
    "Yisrael Beiteinu": ["Yisrael Beiteinu"],
    "UTJ": ["UTJ"],
    "Meretz": ["Meretz"],
    "Yachad": ["Yachad", "Otzma"],   # v338 (Entscheidung vom 4. Dezember 2026) Yachad und Otzma traten 2015 gemeinsam an
}
LN = list(LISTEN)
PARTEIEN = [p for L in LN for p in LISTEN[L]]
P_LISTE = np.array([LN.index(L) for L in LN for p in LISTEN[L]])
ECHT_STIMMEN = {"Likud": 985408, "Zionistische Union": 786313, "Vereinte Liste": 446583, "Yesh Atid": 371602,
                "Kulanu": 315360, "Jüdisches Heim": 283910, "Shas": 241613, "Yisrael Beiteinu": 214906,
                "UTJ": 210143, "Meretz": 165529, "Yachad": 125158}
ECHT_SITZE = {"Likud": 30, "Zionistische Union": 24, "Vereinte Liste": 13, "Yesh Atid": 11, "Kulanu": 10,
              "Jüdisches Heim": 8, "Shas": 7, "Yisrael Beiteinu": 6, "UTJ": 6, "Meretz": 5, "Yachad": 0}
GUELTIG_2015 = 4210884
ANDERE_ANTEIL = (GUELTIG_2015 - sum(ECHT_STIMMEN.values())) / GUELTIG_2015
ABKOMMEN = [("Likud", "Jüdisches Heim"), ("Yisrael Beiteinu", "Kulanu"), ("Zionistische Union", "Meretz"), ("Shas", "UTJ")]
KURZ = dict(zip(["Likud", "Awoda", "Hatnua", "Hadash", "Ra'am", "Balad", "Ta'al", "Yesh Atid", "Kulanu",
                 "Jüdisches Heim", "Tkuma", "Shas", "Yisrael Beiteinu", "UTJ", "Meretz", "Otzma", "Zehut", "Yachad"],
                D0["parteikuerzel"]))

CHEF_STATT = {}   # v337 (62) Partei -> eigener Chef als Kandidat, wenn nicht Kopf einer neuen gemeinsamen Liste
REL_MIL = {}   # v337 (56) Verhältnis Milieu zu Milieu, gesetzt vom Spielkern
KAND_POS = {}     # v338 (Befund 116b) Position des Chefs je Partei
LISTEN_KOPF = {}  # Partei an der Spitze jeder Liste
# Vorläufige Spitzenkandidaten 2015: Bekanntheit, Beliebtheit (50 = neutral), Milieu
KANDIDATEN = {
    "Likud": ("Netanyahu", 100, 60, "Säkulare Peripherie"),   # v338 (Entscheidung 4.12.) Milieu nach Herkunft wie in der Personentabelle
    "Zionistische Union": ("Herzog", 85, 45, "Säkulares Zentrum"),
    "Vereinte Liste": ("Odeh", 55, 60, "Arabische Bürger"),
    "Yesh Atid": ("Lapid", 95, 45, "Säkulares Zentrum"),
    "Kulanu": ("Kahlon", 80, 55, "Traditionelle"),   # v338 (Lücke 159) Doc Schritt 3 und Personentabelle, Beliebtheit 55
    "Jüdisches Heim": ("Bennett", 90, 60, "Nationalreligiöse"),
    "Shas": ("Deri", 90, 50, "Ultraorthodoxe"),
    "Yisrael Beiteinu": ("Lieberman", 95, 40, "Russischsprachige"),
    "UTJ": ("Litzman", 50, 50, "Ultraorthodoxe"),
    "Meretz": ("Gal-On", 60, 50, "Säkulares Zentrum"),
    "Yachad": ("Yishai", 80, 40, "Ultraorthodoxe"),
}
NEUE_PARTEIEN = {"Kulanu"}
# Bekannte Kandidaten aus einem Milieu auf der Liste (nicht Spitzenkandidat), 2015
LISTEN_MILIEU = {
    "Drusen": ["Zionistische Union", "Kulanu", "Yisrael Beiteinu", "Vereinte Liste", "Likud"],
}

# Bindung vor 2015 als Startpunkt der Iteration (Anteil der Obergrenze), aus der Wahlgeschichte
VORGESCHICHTE = {
    "Säkulares Zentrum": {"Awoda": 1.0, "Yesh Atid": 0.6, "Meretz": 0.5, "Hatnua": 0.4, "Likud": 0.3},
    "Säkulare Peripherie": {"Likud": 1.0, "Yisrael Beiteinu": 0.3, "Awoda": 0.3},
    "Traditionelle": {"Likud": 1.0, "Shas": 0.5},
    "Nationalreligiöse": {"Jüdisches Heim": 1.0, "Tkuma": 0.6, "Likud": 0.5, "Otzma": 0.2},
    "Ultraorthodoxe": {"UTJ": 1.0, "Shas": 0.6, "Yachad": 0.2},
    "Russischsprachige": {"Yisrael Beiteinu": 1.0, "Likud": 0.35},   # v338 (Befund 111) ohne die gemeinsame Liste 2013, 2006 und 2009 Likud 13 bis 17 %, Yisrael Beiteinu 35 bis 45 %
    "Arabische Bürger": {"Hadash": 1.0, "Ra'am": 0.8, "Balad": 0.6, "Ta'al": 0.6},
    "Drusen": {"Likud": 0.6, "Yisrael Beiteinu": 0.5, "Awoda": 0.5, "Hadash": 0.3},
}
OBERGRENZE = {"prag": 50, "prinz": 80, "kompr": 100}
SCHMERZ = {"kern": {"prag": 80, "prinz": 60, "kompr": 40}, "neben": {"prag": 90, "prinz": 70, "kompr": 50}}
LAGE = {"prag": 0.25, "prinz": 0.5, "kompr": 0.75}
GH_X = np.array([-math.sqrt(3), 0.0, math.sqrt(3)])
GH_W = np.array([1 / 6, 2 / 3, 1 / 6])

STANDARD = dict(beta=12.0, gamma=0.5, delta=1.5, eta=1.0, zeta=0.4,
                tau_prag=1.0, tau_prinz=1.5, tau_kompr=2.5,
                cw_prag=1.0, cw_prinz=0.5, cw_kompr=0.25,
                sd_kern=0.15, sd_rand=0.29)

# Pseudo-Regionen für die Sektoren (Mischung der Milieus)
SEKTOR_MIX = {
    "Ultraorthodoxe": {"Ultraorthodoxe": 1.0},
    "Arabische Bürger": {"Arabische Bürger": 1.0},
    "Drusen": {"Drusen": 1.0},
    "Nationalreligiöse": {"Nationalreligiöse": 1.0},
    "Entwicklungsstädte": {"Säkulare Peripherie": 0.25, "Traditionelle": 0.40, "Russischsprachige": 0.20,
                            "Nationalreligiöse": 0.07, "Ultraorthodoxe": 0.06, "Säkulares Zentrum": 0.02},
}


KLIENTEL = {"Ra'am", "Shas", "UTJ", "Yachad"}   # v338 (Lücke 93) Tkuma ist Programmpartei
RAT = {"Shas", "UTJ", "Ra'am", "Yachad"}   # v338 geistige Führung für die Wähler, Rat (Shas, UTJ, Ra'am) oder Rabbiner (Mazuz bei Yishai, Yachad)
REL_FAKTOR = {}   # v338 (Lücke 67) Partei -> Faktor der Milieu-Verhältnisse (Volkstribun als Chef 1,5)   # v338 (Lücke 68) Parteien mit religiösem Rat, vom Spiel gepflegt
ZIELMILIEUS = {"Likud": ["Säkulare Peripherie", "Traditionelle"], "Awoda": ["Säkulares Zentrum", "Säkulare Peripherie"],
    "Hatnua": ["Säkulares Zentrum"], "Hadash": ["Arabische Bürger"], "Ra'am": ["Arabische Bürger"], "Balad": ["Arabische Bürger"],
    "Ta'al": ["Arabische Bürger"], "Yesh Atid": ["Säkulares Zentrum"], "Kulanu": ["Säkulare Peripherie", "Traditionelle"],
    "Jüdisches Heim": ["Nationalreligiöse", "Traditionelle"], "Tkuma": ["Nationalreligiöse"], "Shas": ["Ultraorthodoxe", "Traditionelle"],
    "Yisrael Beiteinu": ["Russischsprachige"], "UTJ": ["Ultraorthodoxe"], "Meretz": ["Säkulares Zentrum"],
    "Otzma": ["Nationalreligiöse"], "Yachad": ["Ultraorthodoxe", "Traditionelle"]}
_MK = ["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Ultraorthodoxe", "Russischsprachige", "Arabische Bürger", "Drusen"]
_VM = [[2, 0, 0, -1, -1, 0, -1, 1], [0, 2, 2, 0, -1, 0, -2, 1], [0, 2, 2, 1, 1, 0, -2, 1], [-1, 0, 1, 2, 0, 0, -2, 1],
       [-1, -1, 1, 0, 2, -1, -2, 0], [0, 0, 0, 0, -1, 2, -2, 1], [-1, -2, -2, -2, -2, -2, 2, 0], [1, 1, 1, 1, 0, 1, 0, 2]]
VERHAELTNIS = {(a, b): _VM[i][j] for i, a in enumerate(_MK) for j, b in enumerate(_MK)}


def verhaeltnis(m, a, p, anpassen=True):
    """Verhältnis einer Wählergruppe zu einer Partei, Mittel über deren Zielmilieus, angepasst nach Anteil."""
    w = []
    for z in ZIELMILIEUS[p]:
        v = VERHAELTNIS[(m, z)] * REL_FAKTOR.get(p, 1.0)   # v338 (Lücke 67) Volkstribun anderthalbfach
        if anpassen is True and a == "prag": v = min(v + 1, 2)
        elif anpassen and a == "kompr" and v < 0: v = max(v - 1, -2)
        w.append(v)
    return sum(w) / len(w) if w else 0.0   # Partei ohne Zielmilieu (Neugründung ohne Milieu)


_WTS_CACHE = []
W_MITTE = [True]
_GEO = {}
INNEN = {}   # v338 (Entscheidung vom 4. Dezember 2026) Anteil am Listenschlüssel der Partner auf einer unveränderten Liste von 2015, gewichtet die Wahl innerhalb der Liste
KI_HALTUNG = None   # v338 (Befund 105) im Spiel gesetzt, Zustimmung (Partei, Kerninteresse) aus der aktuellen Haltung
def _WTS():
    if not _WTS_CACHE: _WTS_CACHE.append(np.array([np.prod(z) for z in itertools.product(*([GH_W] * 5))]))
    return _WTS_CACHE[0]

_TEIL = [None]
import os as _os_t
BIND_K = float(_os_t.environ.get("KT_BIND_K", "10"))   # Schärfe, mit der sich die Bindung auf den nächsten Flügel sammelt (S)
W_SCHMERZ_MITTE = [_os_t.environ.get("KT_W_SCHMERZ") == "1"]
SD_W = [float(_os_t.environ.get("KT_SD_W", "0"))]

class Modell:
    def __init__(self, D=None):
        self.D = copy.deepcopy(D or D0)

    def stufe(self, m, a):
        w = self.D["gewichte"][m][a]
        return "kern" if w >= 30 else ("neben" if w >= 20 else "rand")

    def vorbereiten(self, P):
        # Laufzeit: _TEIL[0] ist ein Zwischenspeicher für einen einzigen Aufruf von waehler.setze_listen. Darin wird das Modell bis zu
        # sechsmal mit denselben Listen und Daten vorbereitet (je Streuung, mit und ohne Ausnahme), Kerninteressen, Kandidaten und
        # Verhältnis sind dabei jedes Mal gleich
        D = self.D
        for a_, b_, v_ in P.get("rel_mod", []):
            VERHAELTNIS[(a_, b_)] = v_; VERHAELTNIS[(b_, a_)] = v_
        # Laufzeit: der Teil aus Positionen, Spannen, Gewichten und Kerninteressen hängt nicht an den Listen und wird
        # zwischengespeichert, solange sich diese Daten nicht ändern (gleiches Ergebnis wie vorher)
        _m = _TEIL[0]
        gross = _m.get("geo") if _m is not None else None
        if gross is None:
            gross = repr((list(PARTEIEN), [[D["positionen"][p][x] for x in ACH] for p in PARTEIEN],
                          [(m, a) for (m, a) in GRUPPEN], {m: D["spannen"][m] for m in D["spannen"]}, {m: D["gewichte"][m] for m in D["gewichte"]},
                          repr(SCHMERZ), repr(LAGE), repr(D["fluegel"]), BIND_K, W_SCHMERZ_MITTE[0], SD_W[0]))
            if _m is not None: _m["geo"] = gross   # der große Teil des Schlüssels ist innerhalb eines Aufrufs von setze_listen gleich
        key = (gross, P["sd_rand"], P["sd_kern"], P["beta"], repr(P.get("buendel")), tuple(P.get("imp_" + x, 1.0) for x in ACH))
        c_ = _GEO.get(key)
        if c_ is None:
            c_ = self._geometrie(P)
            if len(_GEO) > 32: _GEO.clear()
            _GEO[key] = c_
        issue, ok, ki, wts = c_[0], c_[1].copy(), (_TEIL[0]["ki"].copy() if (_TEIL[0] is not None and "ki" in _TEIL[0]) else self._ki()), c_[3].copy()
        V_ = self._rest(P, issue, ok, ki, wts); V_["konz"] = c_[2]
        return V_

    def _geometrie(self, P):
        """Flügel je Milieu (Entscheidung offen, 6. Dezember 2026, Daten fluegel). Jeder Flügel hat einen Anteil, je Achse eine Richtung
        (welches Ende für ihn das harte ist, 0 heißt alle Anteile in der Mitte) und wahlweise einen Teil der Spanne des Milieus
        (teil, als Bruchteile, damit er mit der Spanne wandert). Pragmatisch, prinzipientreu und kompromisslos liegen innerhalb des
        Flügels auf der Linie vom gemäßigten zum harten Ende (LAGE). Die Wähler einer Gruppe sind die Mischung ihrer Flügel, jeder
        Flügel hat 243 Stützstellen. Die Richtung steht je Milieu in den Daten und wird nicht mehr aus dem Abstand zu 0 geraten."""
        D = self.D
        FL = D["fluegel"]; F = max(len(v) for v in FL.values())
        G, N = len(GRUPPEN), 243 * F
        pts = np.zeros((G, N, 5)); wts = np.zeros((G, N))
        lim = np.full((G, 5), np.inf)
        wvec = np.zeros((G, 5))
        for g, (m, a) in enumerate(GRUPPEN):
            for f in range(F):
                fl = FL[m][f] if f < len(FL[m]) else FL[m][0]
                axes = []
                for i, x in enumerate(ACH):
                    lo0, hi0 = D["spannen"][m][x][:2]
                    t0, t1 = fl.get("teil", {}).get(x, (0.0, 1.0))
                    lo, hi = lo0 + (hi0 - lo0) * t0, lo0 + (hi0 - lo0) * t1
                    w = hi - lo
                    st = self.stufe(m, x)
                    r = fl["richtung"][x]
                    if r == 0: c = (lo + hi) / 2
                    else:
                        out, mod = (hi, lo) if r > 0 else (lo, hi)
                        c = mod + (out - mod) * LAGE[a]
                    if st == "rand": sd = w * P["sd_rand"]
                    else:
                        sd = w * P["sd_kern"]
                        lim[g, i] = SCHMERZ[st][a]
                        # Testschalter für die Messung (uebergabe/diag/schmerz_w.py, zentrum_stufe.py), im Spiel aus
                        if x == "W" and st != "kern" and r == 0 and W_SCHMERZ_MITTE[0]: lim[g, i] = SCHMERZ[st]["prag"]
                        if x == "W" and SD_W[0]: sd = w * SD_W[0]
                    axes.append(np.clip(c + sd * GH_X, -100, 100))
                    wvec[g, i] = D["gewichte"][m][x] / 100 * P.get("imp_" + x, 1.0)
                pts[g, 243 * f:243 * (f + 1)] = np.stack(np.meshgrid(*axes, indexing="ij"), -1).reshape(-1, 5)   # dieselbe Reihenfolge wie itertools.product
                wts[g, 243 * f:243 * (f + 1)] = _WTS() * (fl["anteil"] if f < len(FL[m]) else 0.0)
        pos = np.array([[D["positionen"][p][x] for x in ACH] for p in PARTEIEN])  # (P,5)
        d = np.abs(pts[:, None, :, :] - pos[None, :, None, :])  # (G,P,N,5)
        issue = -P["beta"] * ((d / 100) ** 2 * wvec[:, None, None, :]).sum(-1)  # (G,P,N)
        ok = (d <= lim[:, None, None, :]).all(-1)
        # Bindung je Flügel (Entscheidung offen). Die Bindung eines Milieus an eine Partei (ein Wert je Milieu und Partei) sammelt sich
        # in dem Flügel, dem die Partei am nächsten steht. Nähe ist die mittlere Nähe der Partei zu den Stützstellen des Flügels,
        # das Gewicht des Flügels exp(BIND_K mal Nähe), geteilt durch das mit den Anteilen gewogene Mittel über die Flügel. Über das
        # Milieu gemittelt bleibt die Bindung gleich, in einem Milieu mit einem Flügel ändert sich nichts. Gedeckelt wird bei der
        # Obergrenze des Anteils (in gleichgewicht)
        konz = np.ones((G, len(PARTEIEN), N))
        if F > 1:
            for g, (m, a) in enumerate(GRUPPEN):
                nf = len(FL[m])
                if nf < 2: continue
                af = np.array([np.exp(BIND_K * (issue[g, :, 243 * f:243 * (f + 1)] * _WTS()[None, :]).sum(-1)) for f in range(nf)])   # (nf, P)
                mittel = sum(FL[m][f]["anteil"] * af[f] for f in range(nf))
                for f in range(nf): konz[g, :, 243 * f:243 * (f + 1)] = (af[f] / np.where(mittel > 0, mittel, 1.0))[:, None]
        return issue, ok, konz, wts

    def _ki(self):
        """Zustimmung jeder Partei zu den Kerninteressen der Gruppe. v338 (Befund 105, Entscheidung vom 4. Dezember 2026) die Haltung
        kommt im Spiel aus der aktuellen Haltung der Partei (KI_HALTUNG), auch für neue Parteien und nach Haltungswechseln, sonst
        aus der Starttabelle."""
        D = self.D
        ki = np.zeros((len(GRUPPEN), len(PARTEIEN)))
        for g, (m, a) in enumerate(GRUPPEN):
            for j, p in enumerate(PARTEIEN):
                v = 0.0
                for k in D["kerninteressen"]:
                    if m not in k["milieus"]: continue
                    h = KI_HALTUNG(k["gesetz"], p) if KI_HALTUNG else None
                    if h is None: h = k["parteien"].get(KURZ.get(p), 0) * k["haltung_milieu"]
                    v += h
                ki[g, j] = v
        return ki

    def _rest(self, P, issue, ok, ki, wts):
        D = self.D
        tau = np.array([P["tau_" + a] for (m, a) in GRUPPEN])
        cw = np.array([P["cw_" + a] for (m, a) in GRUPPEN])
        cand = np.zeros((len(GRUPPEN), len(LN)))
        # v338 (Befund 116b, Entscheidung 4.12.) „einer von uns“ gilt voll im Heimatmilieu des Kandidaten und in jedem anderen Milieu nach
        # seiner Lage in dessen Spannen. Gemessen auf den Kern- und Nebenachsen des Milieus (Gewicht ab 20), 1 in der Mitte, 0 am Rand, das kleinste Maß zählt, unter
        # 0,25 nichts (S, kein Bonus für Kleinkram). So zählt nicht, woher er kommt, sondern ob er politisch zu der Gruppe passt
        def _lage(m, L):
            pos = KAND_POS.get(LISTEN_KOPF.get(L, L))
            if not pos: return 0.0
            f = 1.0
            for x in ACH:
                if D["gewichte"][m].get(x, 0) < 20: continue   # Kern- und Nebenachsen (ab 20)
                lo, hi = D["spannen"][m][x][:2]
                if not lo <= pos[x] <= hi: return 0.0
                f = min(f, min(pos[x] - lo, hi - pos[x]) / max(1e-9, (hi - lo) / 2))
            return f if f >= 0.25 else 0.0
        _mk = (P["eta"], P["zeta"], P.get("xi"), P.get("xi_spitze"), P.get("bel_rel"), tuple(P.get("ohne_chef", [])), tuple(cw))
        _memo = _TEIL[0]
        if _memo is not None and ("cand", _mk) in _memo: cand = _memo[("cand", _mk)].copy()
        else:
            for g, (m, a) in enumerate(GRUPPEN):
                for l, L in enumerate(LN):
                    nm, bek, bel, km = D.get("kandidaten", {}).get(L, KANDIDATEN[L])
                    chef = 0.0 if (m in P.get("ohne_chef", []) and L in LISTEN_MILIEU.get(m, [])) else 1.0
                    if P.get("bel_rel") and km and km in REL_MIL.get(m, {}): bel = bel + P["bel_rel"] * REL_MIL[m][km]   # v337 (56)
                    cand[g, l] = cw[g] * (chef * P["eta"] * (bel - 50) / 50 * bek / 100 + P["zeta"] * (1.0 if km == m else _lage(m, L)) + (P.get("xi", 0.0) * bek / 100 if (P.get("xi_spitze") and km == m) else 0.0)
                                          + (P.get("xi", 0.0) if L in LISTEN_MILIEU.get(m, []) else 0.0))
            if _memo is not None: _memo[("cand", _mk)] = cand.copy()
        # v337 (62) Spitzenkandidat wirkt nur auf seine Partei, bei den übrigen Mitgliedern wirkt ihr eigener Chef
        cand_p = np.zeros((len(GRUPPEN), len(PARTEIEN)))
        for j, p in enumerate(PARTEIEN):
            k = CHEF_STATT.get(p)
            if not k: continue
            nm, bek, bel0, km = k
            for g, (m, a) in enumerate(GRUPPEN):
                bel = bel0 + (P.get("bel_rel", 0.0) * REL_MIL[m][km] if P.get("bel_rel") and km in REL_MIL.get(m, {}) else 0.0)
                eig = cw[g] * (P["eta"] * (bel - 50) / 50 * bek / 100 + (P["zeta"] if km == m else 0.0))
                cand_p[g, j] = eig - cand[g, P_LISTE[j]]
        cap = np.array([OBERGRENZE[a] for (m, a) in GRUPPEN])
        neu = np.array([p in NEUE_PARTEIEN for p in PARTEIEN])
        if P.get("klientel"):
            for g, (m, a) in enumerate(GRUPPEN):
                for j, p in enumerate(PARTEIEN):
                    if p in KLIENTEL and m not in ZIELMILIEUS[p]:
                        ok[g, j, :] = False
        # v338 (Lücke 68) prinzipientreue und kompromisslose Ultraorthodoxe wählen nur Parteien mit Rat (Ra'am wirkt nicht auf Wähler)
        if RAT:
            for g, (m, a) in enumerate(GRUPPEN):
                if m == "Ultraorthodoxe" and a in ("prinz", "kompr"):
                    for j, p in enumerate(PARTEIEN):
                        if p not in RAT or p == "Ra'am": ok[g, j, :] = False
        if P.get("kand_oeffnet"):
            for g, (m, a) in enumerate(GRUPPEN):
                for j, p in enumerate(PARTEIEN):
                    if LN[P_LISTE[j]] in LISTEN_MILIEU.get(m, []):
                        ok[g, j, :] = True
        _rk = ("rel", P.get("rel_anpassen", True))
        if _memo is not None and _rk in _memo: rel = _memo[_rk].copy()
        else:
            rel = np.array([[verhaeltnis(m, a, p, P.get("rel_anpassen", True)) for p in PARTEIEN] for (m, a) in GRUPPEN])
            if _memo is not None: _memo[_rk] = rel.copy()
        thr = P.get("rel_grenze")
        if P.get("rel_grenze_anteil"):
            thr = np.array([P["rel_grenze_anteil"][a] for (m, a) in GRUPPEN])[:, None]
        if thr is not None:
            geht = rel > thr
            # Doc (Vom Wähler zur Partei, Vorauswahl): eine gemeinsame Liste sehen die Wähler als Ganzes, die Vorauswahl gilt gegen
            # jede Partei auf ihr. Fällt ein Partner für eine Gruppe aus der Vorauswahl, fällt die ganze Liste. Wer einer geistigen
            # Führung folgt (prinzipientreue und kompromisslose Ultraorthodoxe), wählt die Liste seiner Partei mit Rat trotzdem
            for l in range(len(LN)):
                js = [j for j in range(len(PARTEIEN)) if P_LISTE[j] == l]
                if len(js) < 2: continue
                alle = geht[:, js].all(1)
                for g, (m, a) in enumerate(GRUPPEN):
                    if alle[g]: continue
                    if RAT and m == "Ultraorthodoxe" and a in ("prinz", "kompr") and any(PARTEIEN[j] in RAT for j in js): continue
                    geht[g, js] = False
            ok = ok & geht[:, :, None]
        return dict(issue=issue, ok=ok, ki=ki, tau=tau, cand=cand, wts=wts, cap=cap, neu=neu, rel=rel, cand_p=cand_p)

    def gleichgewicht(self, P, V, it_max=200, tol=0.02):
        G, Pn = len(GRUPPEN), len(PARTEIEN)
        fest = P.get("fix_B") is not None
        if fest:
            B = np.array(P["fix_B"])
        elif VORGESCHICHTE is None:
            B = np.where(V["neu"][None, :], 0.0, V["cap"][:, None] * 0.5) * np.ones((G, Pn))
        else:
            B = np.zeros((G, Pn))
            for g, (m, a) in enumerate(GRUPPEN):
                for p, f in VORGESCHICHTE.get(m, {}).items():
                    B[g, PARTEIEN.index(p)] = V["cap"][g] * f
        for it in range(it_max):
            _kz = V.get("konz")
            _bind = P["delta"] * (np.minimum(V["cap"][:, None, None], B[:, :, None] * _kz) if _kz is not None else B[:, :, None]) / 100   # (G,P,N)
            u = V["issue"] + _bind + (P["gamma"] * V["ki"] + P.get("lam_rel", 0.0) * V["rel"]
                              + (np.array(P["zusatz"]) if P.get("zusatz") is not None else 0.0)
                              + P.get("lam_neg", 0.0) * np.minimum(V["rel"], 0.0) + V.get("cand_p", 0.0)
                              + (np.array(P["wk"]) if P.get("wk") is not None else 0.0)
                              + ((lambda _w: _w if _w.ndim == 2 else _w[None, :])(np.array(P["wirk"])) if P.get("wirk") is not None else 0.0)
                              + (np.array(P["asc_versatz"]) if P.get("asc_versatz") is not None else 0.0)
                              + (np.array(P["teilung"]) / V["tau"][:, None] if P.get("teilung") is not None else 0.0))[:, :, None]
            u = np.where(V["ok"], u, -np.inf)  # (G,P,N)
            # Liste = beste Partei der Liste
            U = np.full((G, len(LN), u.shape[2]), -np.inf)
            best = np.zeros((G, len(LN), u.shape[2]), int)
            for j in range(Pn):
                l = P_LISTE[j]
                bett = u[:, j] > U[:, l]
                U[:, l] = np.where(bett, u[:, j], U[:, l])
                best[:, l] = np.where(bett, j, best[:, l])
            ascv = np.array([P.get("asc", {}).get(L, 0.0) for L in LN])[None, :]
            if P.get("asc_maske") == "ohne_partei":
                eigene = set(z for zs in ZIELMILIEUS.values() for z in zs)
                ascv = ascv * np.array([[1.0 if m in eigene else 0.0] * len(LN) for (m, a) in GRUPPEN])
            if P.get("asc_maske") == "lager":
                eigene = set(z for zs in ZIELMILIEUS.values() for z in zs)
                Z = np.array([[1.0 if (m in eigene and max(V["rel"][g, j] for j in range(Pn) if P_LISTE[j] == l) >= 0) else 0.0
                               for l in range(len(LN))] for g, (m, a) in enumerate(GRUPPEN)])
                ascv = ascv * Z
            if P.get("asc_ziel"):
                Z = np.array([[1.0 if any(m in ZIELMILIEUS[p] for p in LISTEN[L]) else 0.0 for L in LN] for (m, a) in GRUPPEN])
                ascv = ascv * Z
            Umax = U.copy()
            U = U + V["cand"][:, :, None] + ascv[:, :, None]
            # v338 (Entscheidung vom 4. Dezember 2026, N) wer einem Rat folgt, wechselt zwischen Räten nur über die Bindung. Bei
            # prinzipientreuen und kompromisslosen Ultraorthodoxen zählt unter den Listen, deren beste Partei einen Rat hat, alles außer der
            # Bindung gleich (ihr Mittel). Laune, Kandidat, Wahlkampf und Ausgangswert verschieben sie nicht von einem Rat zum anderen
            if RAT:
                for g, (m, a) in enumerate(GRUPPEN):
                    if m != "Ultraorthodoxe" or a not in ("prinz", "kompr"): continue
                    lr = [l for l in range(len(LN)) if np.isfinite(U[g, l]).any() and PARTEIEN[int(best[g, l, 0])] in RAT and PARTEIEN[int(best[g, l, 0])] != "Ra'am"]
                    if len(lr) < 2: continue
                    bl = np.array([[P["delta"] * B[g, int(best[g, l, n])] / 100 for n in range(U.shape[2])] for l in lr])
                    rest = np.where(np.isfinite(U[g, lr]), U[g, lr] - bl, np.nan)
                    mitte = np.nanmean(rest, axis=0)
                    U[g, lr] = np.where(np.isfinite(U[g, lr]), mitte[None, :] + bl, U[g, lr])
            fin = np.isfinite(U)
            avail = fin.any(1)  # (G,N)
            mx = np.where(fin, U, -1e9).max(1, keepdims=True)
            E = np.where(fin, np.exp(V["tau"][:, None, None] * (U - mx)), 0.0)
            S = E.sum(1, keepdims=True)
            Pr = np.where(S > 0, E / np.where(S > 0, S, 1), 0.0)  # (G,L,N)
            share_L = (Pr * V["wts"][:, None, :]).sum(-1)  # (G,L) Anteil an allen Punkten
            share_P = np.zeros((G, Pn))
            # v338 (Entscheidung vom 4. Dezember 2026) auch innerhalb einer gemeinsamen Liste wählt jeder mit derselben Streuung wie
            # zwischen Listen. Der Wert der Liste bleibt der ihrer besten Partei, nur die Aufteilung auf die Partner ist weich. Vorher
            # bekam jeder Wähler ganz den nächsten Partner, Tkuma hatte bei den gemäßigten Nationalreligiösen 0 % und Otzma als eigene
            # Liste über die Streuung 11 %, Teil einer Liste zu sein war ein Nachteil
            tau_ = V["tau"][:, None]
            ex = np.zeros_like(u); sum_l = np.zeros((G, len(LN), u.shape[2]))
            for j in range(Pn):
                l = P_LISTE[j]
                ex[:, j] = np.where(np.isfinite(u[:, j]), np.exp(np.clip(tau_ * (u[:, j] - np.where(np.isfinite(Umax[:, l]), Umax[:, l], 0.0)), -50, 0)), 0.0) * INNEN.get(PARTEIEN[j], 1.0)
                sum_l[:, l] += ex[:, j]
            for j in range(Pn):
                l = P_LISTE[j]
                anteil_j = np.where(sum_l[:, l] > 0, ex[:, j] / np.where(sum_l[:, l] > 0, sum_l[:, l], 1.0), 0.0)
                share_P[:, j] = (Pr[:, l] * anteil_j * V["wts"]).sum(-1)
            if fest:
                break
            top = share_P.max(1, keepdims=True)
            ziel = np.where(V["neu"][None, :], 0.0, V["cap"][:, None] * share_P / np.where(top > 0, top, 1))
            dB = ziel - B
            B = B + 0.5 * dB
            if np.abs(dB).max() < tol:
                break
        verf = (avail * V["wts"]).sum(-1)  # (G,)
        # Anteil je Partei in jedem Flügel der Gruppe (für die Prüfung der Richtung), auf den Flügel bezogen
        Fz = u.shape[2] // 243; share_PF = np.zeros((G, Fz, Pn))
        for j in range(Pn):
            l = P_LISTE[j]
            anteil_j = np.where(sum_l[:, l] > 0, ex[:, j] / np.where(sum_l[:, l] > 0, sum_l[:, l], 1.0), 0.0)
            x_ = (Pr[:, l] * anteil_j * V["wts"]).reshape(G, Fz, 243).sum(-1); wf = V["wts"].reshape(G, Fz, 243).sum(-1)
            share_PF[:, :, j] = np.where(wf > 0, x_ / np.where(wf > 0, wf, 1.0), 0.0)
        return dict(share_L=share_L, share_P=share_P, verf=verf, B=B, it=it + 1, share_PF=share_PF)

    def rechne(self, P):
        V = self.vorbereiten(P)
        R = self.gleichgewicht(P, V)
        self.R = R
        return R

    def region(self, mix_abs, bedu=1.0, ort=None):
        """mix_abs: Milieu -> Eingetragene. Gibt Stimmen je Liste und Beteiligung (bezogen auf alle Eingetragenen).
        Mit WBET: Ausgewanderte je Ort aus der Neigung je Milieu, Beteiligung der Einwohner mit Faktor je Milieu,
        Boykottanteil der Ultraorthodoxen je Ort."""
        D, R = self.D, self.R
        st = np.zeros(len(LN)); w = 0.0; n = 0.0
        n = sum(mix_abs.values())
        ausl = 0.0
        if WBET.get("ausland") and n:
            ausl = sum(x * WBET["ausland"].get(m, 0.0) for m, x in mix_abs.items()) / n
        for g, (m, a) in enumerate(GRUPPEN):
            if m not in mix_abs: continue
            ant = D["anteile"][m][a]
            if m == "Ultraorthodoxe" and WBET.get("boykott") and ort is not None:
                b = WBET["boykott"].get(ort, WBET["boykott"].get("_sonst", D["anteile"][m].get("boykott", 0.0)))
                ant = ant * (1 - b) / (1 - D["anteile"][m].get("boykott", 0.0))
            k = mix_abs[m] * (1 - ausl) * ant
            qf = WBET.get("ausserhalb", 1.0) if (ort is not None and ort not in STAEDTE) else 1.0
            bet = D["beteiligung"][m][a] * (bedu if m == "Arabische Bürger" else 1.0) * qf   # v338 (Lücke 229) ohne tfak
            bet = min(0.95, bet)   # v338 (Lücke 238) Obergrenze 95 % für alle, auch außerhalb der Großstädte
            st += k * bet * R["share_L"][g]
            w += k * bet * R["verf"][g]
            mob = dict(MOB.get((m, ort)) or MOB.get((m, None)) or {})
            for L_, x_ in (MOB_WK.get((m, ort)) or {}).items(): mob[L_] = min(1.0, mob.get(L_, 0.0) + x_)
            if mob:   # Anhänger der Liste gehen öfter wählen, Abstand zur Obergrenze 95 %
                ex = np.array([mob.get(L, 0.0) for L in LN]) * max(0.0, 0.95 - bet) * R["share_L"][g]
                st += k * ex; w += k * ex.sum()
        return st, (w / n if n else 0)

    def land(self):
        D = self.D
        st = np.zeros(len(LN)); w = 0.0; n = 0.0
        mil_st = {m: np.zeros(len(LN)) for m in MIL}
        for r, Rg in D["regionen"].items():
            mix = {m: Rg["wb"] * Rg["anteile"][m] for m in MIL}
            ausl = (sum(mix[m] * WBET["ausland"].get(m, 0.0) for m in MIL) / Rg["wb"]) if WBET.get("ausland") else 0.0
            for m in MIL:
                # Ausland der Region gilt für alle Milieus der Region gleich (Anteile beziehen sich auf die Einwohner)
                s, t = self.region({m: mix[m]}, bedu=0.8 if r == "Restregion Süd" else 1.0, ort=r)
                if WBET.get("ausland"):
                    a_m = WBET["ausland"].get(m, 0.0)
                    f = (1 - ausl) / (1 - a_m) if a_m < 1 else 0
                    s = s * f; t = t * f
                st += s; mil_st[m] += s; w += t * mix[m]; n += mix[m]
        return st, w / n, mil_st


WBET = {}
MOB_WK = {}   # v337 (D) Mobilisierung durch Wahlkampf je (Milieu, Region) -> Liste
MOB = {}   # v337 (C) Zusatzbeteiligung der Anhänger je (Milieu, Ort oder None) -> Liste -> Anteil der Lücke zur Obergrenze
def setze_wbet(cfg):
    WBET.clear(); WBET.update(cfg or {})


def kalibriere_asc(M, P, schritte=60):
    """Konstante je Liste (Ausgangswert), damit das Landesergebnis 2015 genau stimmt.
    Die Bindung wird einmal als Gleichgewicht berechnet und dann festgehalten."""
    P = dict(P); P["asc"] = dict(P.get("asc", {}))
    M.rechne(P)
    P["fix_B"] = M.R["B"].tolist()
    for k in range(schritte):
        M.rechne(P)
        st, bet, mil = M.land()
        v = st / st.sum()
        for i, L in enumerate(LN):
            P["asc"][L] = P["asc"].get(L, 0.0) + 0.7 * math.log(ECHT_V[i] / max(v[i], 1e-9))
        if np.abs(np.log(ECHT_V / v)).max() < 0.002:
            break
    return P


def anteile(v):
    return v / v.sum()


ECHT_V = anteile(np.array([ECHT_STIMMEN[L] for L in LN], float))


def bewerte(M, P, gew=None):
    """Fehler über Land, Städte und Sektoren (Quadrate der Anteilsdifferenzen)."""
    gew = gew or dict(land=10.0, stadt=1.0, sektor=1.0, arab=3.0)
    M.rechne(P)
    st, bet, mil = M.land()
    e = gew["land"] * ((anteile(st) - ECHT_V) ** 2).sum()
    for c, R in STAEDTE.items():
        mix = {m: R["wb"] * M.D["regionen"][c]["anteile"][m] for m in MIL}
        s, t = M.region(mix, ort=c)
        y = anteile(np.array([R[L] for L in LN], float))
        e += gew["stadt"] * ((anteile(s) - y) ** 2).sum()
    for k, R in SEKTOREN.items():
        mix = {m: R["wb"] * f for m, f in SEKTOR_MIX[k].items()}
        s, t = M.region(mix, ort=k)
        y = anteile(np.array([R[L] for L in LN], float))
        g = 0.5 if k in ("Nationalreligiöse", "Entwicklungsstädte") else 1.0
        e += gew["sektor"] * g * ((anteile(s) - y) ** 2).sum()
    a = anteile(mil["Arabische Bürger"])[LN.index("Vereinte Liste")]
    e += gew["arab"] * (a - 0.87) ** 2
    return e


def bericht(M, P):
    M.rechne(P)
    st, bet, mil = M.land()
    andere = st.sum() * ANDERE_ANTEIL / (1 - ANDERE_ANTEIL)
    sitze = bader_ofer(dict(zip(LN, st)), andere, agreements=ABKOMMEN)
    out = []
    out.append(f"Gleichgewicht nach {M.R['it']} Schritten, Beteiligung Land {bet:.3f} (Ziel 0,724)")
    out.append(f"{'Liste':20} {'Modell %':>8} {'echt %':>7} {'Sitze':>6} {'echt':>5}")
    for i, L in enumerate(LN):
        out.append(f"{L:20} {100*st[i]/st.sum():8.1f} {100*ECHT_V[i]:7.1f} {sitze[L]:6d} {ECHT_SITZE[L]:5d}")
    out.append("")
    out.append("Wahl je Milieu (Modell, % der Stimmen des Milieus)")
    out.append(f"{'':14}" + "".join(f"{L[:7]:>8}" for L in LN))
    for m in MIL:
        v = anteile(mil[m])
        out.append(f"{m[:14]:14}" + "".join(f"{100*x:8.1f}" for x in v))
    out.append("")
    out.append("Städte und Sektoren (Modell / echt, größte Liste)")
    for c, R in list(STAEDTE.items()) + list(SEKTOREN.items()):
        if c in STAEDTE:
            mix = {m: R["wb"] * M.D["regionen"][c]["anteile"][m] for m in MIL}
        else:
            mix = {m: R["wb"] * f for m, f in SEKTOR_MIX[c].items()}
        s, t = M.region(mix, ort=c)
        y = anteile(np.array([R[L] for L in LN], float)); p = anteile(s)
        top = np.argsort(-y)[:4]
        out.append(f"{c[:18]:18} " + ", ".join(f"{LN[j][:10]} {100*p[j]:.0f}/{100*y[j]:.0f}" for j in top))
    return "\n".join(out), sitze


if __name__ == "__main__":
    M = Modell()
    txt, sitze = bericht(M, STANDARD)
    print(txt)
    print("Fehler", bewerte(M, STANDARD))
