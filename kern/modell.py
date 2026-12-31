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
# 264 (Nachtrag 3, EK a, Widerspruch zwischen Doc und Daten, Tabelle Religion und Staat). Otzma bei Religion +55 seit der Trennung von
# Yachad, die Daten hatten +80. Schalter KT_AUS=otzma_r (alter Wert, nur zum Vergleich), gilt auch für daten.json (kern/vt/abgeleitet.py)
if "otzma_r" in (os.environ.get("KT_AUS") or "").split(","): D0["positionen"]["Otzma"]["R"] = 80.0
# Frage FN (Bericht v33, Vorschlag, Entscheidung offen, nur Messung, KT_AN=otzma_s90). Otzma bei Sicherheit +90 statt +100, damit sie
# in der Spanne der Traditionellen liegt (bis +90). Gilt auch für daten.json (kern/vt/abgeleitet.py)
if "otzma_s90" in (os.environ.get("KT_AN") or "").split(","): D0["positionen"]["Otzma"]["S"] = 90.0
# 214 (DK, Entscheidung von Pascal vom 8. Dezember 2026, 22:39 Uhr, Werte S). Russischsprachige gewichten Sicherheit 40, Nation 20,
# Religion 15 (vorher 30, 15, 30), Wirtschaft 20 und Freiheit 5 bleiben. Anker aus Wahldaten (Hanin nach Times of Israel), 2015 wählten
# sie zu 42 % Yisrael Beiteinu und zu 29 % den Likud, im April 2019 zu 40 %, 27 % und 15 % Blau-Weiß. Im Spiel wählten sie zu 11 bis
# 15 % den Likud, weil er bei Religion außerhalb ihrer Spanne liegt und Religion Kernachse war. KT_AUS=russ_gewichte (alte Werte)
RUSS_ALT = "russ_gewichte" in (os.environ.get("KT_AUS") or "").split(",")   # 214 im Standard (Bericht v24, v208), alte Werte mit KT_AUS=russ_gewichte
if RUSS_ALT: D0["gewichte"]["Russischsprachige"] = {"W": 20.0, "R": 30.0, "S": 30.0, "F": 5.0, "N": 15.0}
# 219 (Folgeauftrag zu v24, Punkt D3, unkritischer Vorschlag, eingeschaltet, Entscheidung offen, Messschalter KT_AUS=fluegel_s). In
# der Peripherie und bei den Traditionellen gibt es die Tauben als eigenen Flügel (Sicherheit −30 bis 20). Der Hauptflügel lag trotzdem
# auf der ganzen Spanne der Sicherheit, seine Pragmatischen bei 20 (Peripherie) und 7,5 (Traditionelle), also bei den Tauben. Der
# Hauptflügel beginnt jetzt dort, wo die Tauben enden (Bereich 20 bis 80 und 20 bis 90), mit dem vorhandenen Mechanismus Bereich
# eines Flügels (173). Gemessen, die Nähe des Likud für die pragmatische Peripherie lag zu 0,38 an der Sicherheit (Bericht v25)
FLUEGEL_S = "fluegel_s" in (os.environ.get("KT_AN") or "").split(",")   # gemessen v219, ohne Wirkung auf Kulanu, aus (an mit KT_AN=fluegel_s)
if FLUEGEL_S:
    for _m_, _b_ in (("Säkulare Peripherie", [20.0, 80.0]), ("Traditionelle", [20.0, 90.0])):
        if D0.get("fluegel", {}).get(_m_): D0["fluegel"][_m_][0].setdefault("bereich", {})["S"] = list(_b_)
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
# 382 (Nachtrag 1 zu Folgeauftrag zu v54, Punkt 1 b, Entscheidung Pascal, Werte S, Schalter KT_POS_ACHSEN, etwa "S=2.67"). Gewicht der
# Positionen je Achse. Der Faktor wirkt auf das Gewicht der Achse im Nutzen (wie die Wichtigkeit), nicht auf die Vorauswahl. Ersetzt im
# Gesamtlauf den Faktor auf allen Achsen (377, KT_POS_FAKTOR)
POS_ACHSE = {k.strip(): float(v) for k, v in (x.split("=") for x in (os.environ.get("KT_POS_ACHSEN") or "").split(",") if "=" in x)}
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
# 227 (DX a, Folgeauftrag zu v25). Beliebtheit des Kandidaten je Milieu plus 10 mal Verhältnis des Milieus zum Milieu des Kandidaten
# (Doc Kandidatenorientierung). Die Tabelle REL_MIL (daten/daten.json, REL) hat zum eigenen Milieu 0, die Tabelle der Verhältnisse im
# Doc lässt das Feld leer, und überall sonst zählt das eigene Milieu +2 (VERHAELTNIS hier, „zum eigenen Milieu 2 wie in der
# Verhandlung“ in kern/waehler.py). Mit 0 hatte ein Kandidat im eigenen Milieu keinen Aufschlag. Gemessen (v241, v243) kippt 227 mit
# eigener Eichung die Prüfung des Blocks der Startwahl (ein Lauf 61 auf 63, ein Sitz von der Union zu Shas). Feste Prüfungen werden
# nicht gelockert, deshalb AUS bis zur Entscheidung, an mit KT_AN=rel_eigen und der Eichung uebergabe/daten/eich/eich_wahltag_fuer_227_v1.json
# Entscheidung von Pascal im Folgeauftrag zu v26, 227 ja im Paket, sonst aus. Gemessen im Paket mit eigener Eichung (v249) kippt 227
# den Block der Startwahl wieder (63 in 3 Läufen) und bricht die feste Prüfung test_richtung (Nationalreligiöse kompromisslos, Jüdisches
# Heim 46 vor Tkuma 34, weil Bennett im eigenen Milieu +20 bekommt). Die Prüfung rechnet ohne Ausgangswert, die Eichung kann das
# nicht lösen. Deshalb AUS, Problemliste, an mit KT_AN=rel_eigen
_REL_EIGEN = "rel_eigen" in (os.environ.get("KT_AN") or "").split(",")
BEL_OFF = {}   # 230, Name -> Milieu -> Versatz der Beliebtheit (vom Modul beliebtheit gesetzt)
def _rel_kand(m, km):
    if _REL_EIGEN and m == km: return 2.0
    return REL_MIL[m][km]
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
# 344 (Nachtrag 2 zu Folgeauftrag zu v44, Punkt 1, Entscheidung von Pascal vom 16. Dezember 2026). Die Beliebtheit steht für das
# Ansehen (fähig, liefert), nicht für Sympathie (Doc, Bekanntheit und Beliebtheit). Die Startwerte 2015 der Spitzenkandidaten mit
# Umfragewert kommen deshalb aus der Eignung. Umfrage „am besten geeignet als Ministerpräsident“ (IDI, Januar 2015, jüdische
# Befragte) Netanyahu 34,4 %, Herzog 17,7 %, Bennett 10,5 %, Livni 6,3 %, Lieberman 5,3 %, Kahlon 4,2 %, Lapid 2,6 %, der Rest von
# 19 % (keiner, weiß nicht) entspricht der festen Eignung der Antwort „keiner“ (AMT_KEINER 0,1). Rückgerechnet über 147, Eignung =
# Bekanntheit mal Rampe des Ansehens mal Anteil der Wähler, für die die Partei in Frage kommt (an der Startwahl Likud 0,81, Awoda und
# Hatnua 0,67, Jüdisches Heim 0,53, Yisrael Beiteinu 0,53, Kulanu 0,79, Yesh Atid 0,69), geteilt nach dem Quadrat, also Eignung
# im Verhältnis der Wurzel der Umfragewerte. Sa'ar aus Kanal 10 (Januar 2015, Netanyahu 23 %, Sa'ar 13 %) im Verhältnis zu Netanyahu.
# Ruhewerte aus den Startdaten (Lapid 60, Lieberman 65) bleiben. Politiker ohne Umfragewert behalten ihre Werte (S).
# Seit 351 (147 entfällt) ist das nur noch die Herleitung der Startwerte, die Eignung wirkt nicht mehr auf die Chance auf das Amt.
# Die Formel (Rampe 174, keiner 0,1) steht nur hier als Herleitung, im Code rechnet sie niemand mehr.
# Messschalter KT_AUS=ansehen_eignung (alte Werte)
ANSEHEN_EIGNUNG = {} if "ansehen_eignung" in (os.environ.get("KT_AUS") or "").split(",") else {
    "Benjamin Netanyahu": 57, "Isaac Herzog": 57, "Naftali Bennett": 55, "Tzipi Livni": 50, "Avigdor Lieberman": 51,
    "Moshe Kahlon": 47, "Yair Lapid": 46, "Gideon Sa'ar": 56}
for _L, _kurz, _voll in (("Likud", "Netanyahu", "Benjamin Netanyahu"), ("Zionistische Union", "Herzog", "Isaac Herzog"), ("Yesh Atid", "Lapid", "Yair Lapid"),
                         ("Kulanu", "Kahlon", "Moshe Kahlon"), ("Jüdisches Heim", "Bennett", "Naftali Bennett"), ("Yisrael Beiteinu", "Lieberman", "Avigdor Lieberman")):
    if _voll in ANSEHEN_EIGNUNG: KANDIDATEN[_L] = (KANDIDATEN[_L][0], KANDIDATEN[_L][1], ANSEHEN_EIGNUNG[_voll], KANDIDATEN[_L][3])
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
RAAM_RAT = "raam_rat" in (os.environ.get("KT_AN") or "").split(",")   # 211 im Standard (Entscheidung DM, Auftrag 8. Dezember 2026), KT_AN=raam_rat stellt den Rat von Ra'am nur für Messungen wieder her
RAT = {"Shas", "UTJ", "Yachad"} | ({"Ra'am"} if RAAM_RAT else set())   # v338 geistige Führung für die Wähler, Rat (Shas, UTJ) oder Rabbiner (Mazuz bei Yishai, Yachad). 211, Ra'am hat keinen Rat mehr
# 161 (Folgeauftrag zu v19, C 1, von Pascal entschieden). Ob ein Wähler einem Rat folgt, hängt am Flügel und nicht am Anteil. In einem
# Milieu mit Flügeln folgt der hier genannte Flügel (Index) dem Rat, mit allen drei Anteilen, die übrigen Flügel folgen ihm nicht.
# Hat das Milieu nur einen Flügel oder ist der Schalter KT_AUS=rat_fluegel gesetzt, gilt die alte Regel nach Anteil
RAT_FLUEGEL = {"Ultraorthodoxe": 0}
# 361 (Vorschlag, Folgeauftrag zu v47 Punkt 2, Normfrage, zum Test freigegeben, Schalter KT_AN=lagerbindung, Wert S KT_LAGER_ANTEIL).
# Lagerbindung. Im Nutzen zählt die Bindung zu (1 minus L) an die Partei selbst und zu L an die Partei desselben Lagers, an der die
# Gruppe am stärksten hängt. Lager wie bei der Wahl des Regierungschefs (waehler.amt_setzen, 198, 203, 345), zum jeweiligen Zeitpunkt.
# Die stärkste Partei im Lager bleibt wie vorher, andere Parteien im Lager (auch neue) bekommen den Lageranteil sofort, ein anderes
# Lager nichts. Die laufende Bilanz bleibt je Partei. LAGER_P[0] ist je Partei die Nummer ihres Lagers (-1 ohne Lager), von waehler gesetzt
LAGERBINDUNG = "lagerbindung" in (os.environ.get("KT_AN") or "").split(",")
LAGER_ANTEIL = float(os.environ.get("KT_LAGER_ANTEIL") or 2.0 / 3.0)
LAGER_P = [None]
# 365 (Vorschlag, Frage FCI, Folgeauftrag zu v48 Punkt 4, Schalter KT_AN=lagerbindung,lager_fuehrend). Den Lageranteil bekommen nur die
# Parteien der Liste, die ein Lager führt (Kandidat für das Amt), alle anderen behalten ihre eigene Bindung. Koordination im Lager (176)
# über die Bindung, ohne dass kleinere Parteien des Lagers die Bindung der größten erben (Befund v48, 2f)
LAGER_FUEHREND = "lager_fuehrend" in (os.environ.get("KT_AN") or "").split(",")
LAGER_F = [None]   # je Partei True, wenn sie auf einer Liste steht, die ein Lager führt (von waehler gesetzt)
LAGER_ZUORDNEN = [None]   # 361, von waehler gesetzt, Lager einer Partei ohne Liste (neu oder nicht angetreten) nach den Positionen
def lager_mix(b):
    """361. b hat die Form (Gruppen, Parteien, ...). Gibt (1 minus L) mal b plus L mal das Maximum von b im Lager der Partei zurück."""
    lp = LAGER_P[0]
    if not LAGERBINDUNG or lp is None: return b
    n = b.shape[1]; lp = lp[:n] if len(lp) >= n else np.concatenate([lp, np.full(n - len(lp), -2, int)])
    if (lp == -2).any() and LAGER_ZUORDNEN[0] is not None:
        # Partei auf keiner Liste (neu oder nicht angetreten), Lager nach den Positionen wie in 198, gemerkt bis zum nächsten Setzen
        lp = lp.copy()
        for j in np.where(lp == -2)[0]: lp[j] = LAGER_ZUORDNEN[0](PARTEIEN[j])
    out = b.copy()
    lf = None
    if LAGER_FUEHREND:
        lf = LAGER_F[0] if LAGER_F[0] is not None else np.zeros(0, bool)
        lf = lf[:n] if len(lf) >= n else np.concatenate([lf, np.zeros(n - len(lf), bool)])
    for c in np.unique(lp[lp >= 0]):
        m = lp == c
        if m.sum() < 2: continue
        mx = b[:, m].max(axis=1, keepdims=True)
        z = m & lf if lf is not None else m   # 365, nur die führende Liste
        if not z.any(): continue
        out[:, z] = (1.0 - LAGER_ANTEIL) * b[:, z] + LAGER_ANTEIL * mx
    return out
BIND_FAKTOR = float(os.environ.get("KT_BIND_FAKTOR") or 2.67)   # 352, 358 Standard 2,67 (wie waehler.BIND_STANDARD), vom Wählermodell gelesen
# 369 (Folgeauftrag zu v50, Punkt 1 c, Eichung, Werte S). Faktor der Bindung je Anteil statt einem für alle. KT_BIND_ANT="prag:x,prinz:y,kompr:z"
# setzt den Faktor eines Anteils, fehlende Anteile behalten BIND_FAKTOR. Im Nutzen wirkt er als Verhältnis zu BIND_FAKTOR auf das Gewicht der Bindung
BIND_ANT = {k: float(v) for k, v in (x.split(":") for x in (os.environ.get("KT_BIND_ANT") or "").split(",") if ":" in x)}
def bind_ant(gruppen):
    """Je Gruppe der Faktor ihres Anteils durch BIND_FAKTOR (1 ohne KT_BIND_ANT)."""
    return np.array([BIND_ANT.get(a, BIND_FAKTOR) / BIND_FAKTOR for (m, a) in gruppen])
THEMA_WAEHLER = {}   # CL, Themenwähler je Partei, vom Modul themen gesetzt
_THEMA_VA = "thema_vorauswahl" not in (os.environ.get("KT_AUS") or "").split(",")   # 221, Themenwähler nur aus der Vorauswahl
_RAT_FLUEGEL_AUS = "rat_fluegel" in (os.environ.get("KT_AUS") or "").split(",")   # Laufzeit, einmal gelesen
def _rat_nach_fluegel(D, m):
    return m in RAT_FLUEGEL and len(D["fluegel"].get(m, [])) > 1 and not _RAT_FLUEGEL_AUS
TRIBUNE = set()   # Frage FV, Namen der Volkstribune als Chef (Ansehen als Kandidat je Milieu anderthalbfach über das Verhältnis)
REL_FAKTOR = {}   # v338 (Lücke 67) Partei -> Faktor der Milieu-Verhältnisse (Volkstribun als Chef 1,5)   # v338 (Lücke 68) Parteien mit religiösem Rat, vom Spiel gepflegt
# Hauptmilieu je Partei, das eine Zielmilieu, das am meisten zählt (Tabelle von Pascal angenommen am 31. Dezember 2026). Neue Parteien trägt
# kern/wahlneu.hauptmilieu ein
HAUPTZIEL = {"Likud": "Traditionelle", "Awoda": "Säkulares Zentrum", "Kulanu": "Säkulare Peripherie", "Jüdisches Heim": "Nationalreligiöse", "Shas": "Ultraorthodoxe", "Yachad": "Ultraorthodoxe"}
ZIELMILIEUS = {"Likud": ["Säkulare Peripherie", "Traditionelle"], "Awoda": ["Säkulares Zentrum", "Säkulare Peripherie"],
    "Hatnua": ["Säkulares Zentrum"], "Hadash": ["Arabische Bürger"], "Ra'am": ["Arabische Bürger"], "Balad": ["Arabische Bürger"],
    "Ta'al": ["Arabische Bürger"], "Yesh Atid": ["Säkulares Zentrum"], "Kulanu": ["Säkulare Peripherie", "Traditionelle", "Säkulares Zentrum"],
    "Jüdisches Heim": ["Nationalreligiöse", "Traditionelle"], "Tkuma": ["Nationalreligiöse"], "Shas": ["Ultraorthodoxe", "Traditionelle"],
    "Yisrael Beiteinu": ["Russischsprachige"], "UTJ": ["Ultraorthodoxe"], "Meretz": ["Säkulares Zentrum"],
    "Otzma": ["Nationalreligiöse"], "Yachad": ["Ultraorthodoxe", "Traditionelle"]}
_MK = ["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Ultraorthodoxe", "Russischsprachige", "Arabische Bürger", "Drusen"]
# 327 (FBE, Pascal 15. Dezember 2026) Russischsprachige und Säkulare Peripherie +1 in beide Richtungen (vorher 0), wie in daten.json REL
_VM = [[2, 0, 0, -1, -1, 0, -1, 1], [0, 2, 2, 0, -1, 1, -2, 1], [0, 2, 2, 1, 1, 0, -2, 1], [-1, 0, 1, 2, 0, 0, -2, 1],
       [-1, -1, 1, 0, 2, -1, -2, 0], [0, 1, 0, 0, -1, 2, -2, 1], [-1, -2, -2, -2, -2, -2, 2, 0], [1, 1, 1, 1, 0, 1, 0, 2]]
if "fbe_327" in (os.environ.get("KT_AUS") or "").split(","): _VM[1][5] = _VM[5][1] = 0   # Messschalter, Stand vor 327
VERHAELTNIS = {(a, b): _VM[i][j] for i, a in enumerate(_MK) for j, b in enumerate(_MK)}


_VERWANDT_AUS = "fluegel_verwandt" in os.environ.get("KT_AUS", "")   # Laufzeit, einmal gelesen
# Vorschlag zu Punkt 3 (Folgeauftrag zu v57, Frage FDH, Schalter KT_AN=fluegel_ki, nicht im Standard). Ein Flügel mit verwandtem
# Milieu (168) übernimmt auch dessen Kerninteressen, Bindung, Kandidat und Rat bleiben die des eigenen Milieus
_VERWANDT_KI = "fluegel_ki" in os.environ.get("KT_AN", "").split(",")
def _verwandt(D, m, f):
    """168 (BV) verwandtes Milieu eines Flügels oder None."""
    if _VERWANDT_AUS: return None
    fl = D["fluegel"][m]
    return fl[f].get("verwandt") if f < len(fl) else None
def verhaeltnis(m, a, p, anpassen=True):
    """Verhältnis einer Wählergruppe zu einer Partei, Mittel über deren Zielmilieus, angepasst nach Anteil."""
    w = []
    for z in ZIELMILIEUS[p]:
        v = VERHAELTNIS[(m, z)] * REL_FAKTOR.get(p, 1.0)   # v338 (Lücke 67) Volkstribun anderthalbfach
        if anpassen is True and a == "prag": v = min(v + 1, 2)
        elif anpassen and a == "kompr" and v < 0: v = max(v - 1, -2)
        w.append(v)
    return sum(w) / len(w) if w else 0.0   # Partei ohne Zielmilieu (Neugründung ohne Milieu)


_FANG = [None]   # Messung im Verlaufstest, dict setzen, dann hält _gleichgewicht die Anteile je Partei und Stützstelle fest
_REL_G = {}   # Laufzeit, Verhältnis der Gruppen zu den Parteien je Datenstand (siehe _rest)
_WTS_CACHE = []
W_MITTE = [True]
_GEO = {}
_GEO_WTS = {}   # Laufzeit: Gewichte der Stützstellen je Geometrie, mit den Anteilen der Flügel als Schlüssel
INNEN = {}   # v338 (Entscheidung vom 4. Dezember 2026) Anteil am Listenschlüssel der Partner auf einer unveränderten Liste von 2015, gewichtet die Wahl innerhalb der Liste
KI_HALTUNG = None   # v338 (Befund 105) im Spiel gesetzt, Zustimmung (Partei, Kerninteresse) aus der aktuellen Haltung
def _WTS():
    if not _WTS_CACHE: _WTS_CACHE.append(np.array([np.prod(z) for z in itertools.product(*([GH_W] * 5))]))
    return _WTS_CACHE[0]

_TEIL = [None]
import os as _os_t
# Bindung je Gruppe und Flügel (Folgeauftrag zu v7, Punkt 2, Entscheidung offen). Je Milieu und Partei ein Faktor je Anteil
# (pragmatisch, prinzipientreu, kompromisslos) und Flügel auf die Bindung des Milieus, Feld (3, Flügel). Ohne Eintrag überall 1.
# Startwerte aus der Eichung (waehler), danach schreibt jede Wahl sie je Gruppe und Flügel fort (waehler.bindung_nach_wahl).
# Ersetzt im Spiel „die Bindung sammelt sich im nächsten Flügel“
BIND_FL = {}
W_SCHMERZ_MITTE = [_os_t.environ.get("KT_W_SCHMERZ") == "1"]
SD_W = [float(_os_t.environ.get("KT_SD_W", "0"))]

class Modell:
    def __init__(self, D=None):
        self.D = copy.deepcopy(D or D0)

    def stufe(self, m, a):
        w = self.D["gewichte"][m][a]
        return "kern" if w >= 30 else ("neben" if w >= 20 else "rand")

    def vorbereiten(self, P, sdf=None, ohne_punkte=False):
        # sdf: Faktor auf die Streuung je Milieu (Laufzeit, vorher wurde das ganze Modell je Faktor einmal vorbereitet und danach
        # gruppenweise zusammengesetzt, jetzt rechnet die Geometrie jede Gruppe gleich mit ihrem Faktor)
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
                          repr(SCHMERZ), repr(LAGE), repr({m_: [{k_: v_ for k_, v_ in fl_.items() if k_ != "anteil"} for fl_ in fls_] for m_, fls_ in D["fluegel"].items()}),
                          W_SCHMERZ_MITTE[0], SD_W[0]))
            if _m is not None: _m["geo"] = gross   # der große Teil des Schlüssels ist innerhalb eines Aufrufs von setze_listen gleich
        # Laufzeit: der Anteil der Flügel wandert jede Woche, er geht aber nur in die Gewichte der Stützstellen ein, nicht in Nähe und
        # Vorauswahl. Er steht deshalb nicht mehr im Schlüssel der Geometrie, die Gewichte werden mit derselben Formel neu gesetzt
        _antk = tuple((m_, tuple(fl_["anteil"] for fl_ in fls_)) for m_, fls_ in D["fluegel"].items())
        key = (gross, P["sd_rand"], P["sd_kern"], P["beta"], repr(P.get("buendel")), tuple(P.get("imp_" + x, 1.0) * POS_ACHSE.get(x, 1.0) for x in ACH), repr(sorted(sdf.items())) if sdf else None)
        c_ = _GEO.get(key)
        if c_ is None:
            c_ = self._geometrie(P, sdf)
            c_ = tuple(c_) + (c_[1].any(-1),)
            for x_ in c_:
                if x_ is not None: x_.flags.writeable = False
            if len(_GEO) > 32: _GEO.clear(); _GEO_WTS.clear()
            _GEO[key] = c_; _GEO_WTS[key] = (_antk, c_[3])
        _wk = _GEO_WTS.get(key)
        if _wk is None or _wk[0] != _antk:
            FL_ = D["fluegel"]; F_ = max(len(v) for v in FL_.values()); wts_ = np.zeros((len(GRUPPEN), 243 * F_))
            for g_, (m_, a_) in enumerate(GRUPPEN):
                for f_ in range(F_):
                    fl_ = FL_[m_][f_] if f_ < len(FL_[m_]) else FL_[m_][0]
                    wts_[g_, 243 * f_:243 * (f_ + 1)] = _WTS() * (fl_["anteil"] if f_ < len(FL_[m_]) else 0.0)
            wts_.flags.writeable = False; _wk = _GEO_WTS[key] = (_antk, wts_)
        c_ = c_[:3] + (_wk[1],) + c_[4:]
        # Laufzeit: die Felder der Geometrie werden nicht mehr kopiert (sie sind schreibgeschützt, niemand ändert sie an Ort und Stelle),
        # die Vorauswahl entsteht in _rest in einem Durchgang als neues Feld
        issue, ok, ki, wts = c_[0], c_[1], (_TEIL[0]["ki"].copy() if (_TEIL[0] is not None and "ki" in _TEIL[0]) else self._ki()), c_[3]
        V_ = self._rest(P, issue, ok, ki, wts, okany=c_[4], ohne_punkte=ohne_punkte); V_["konz_f"] = self._konz_f(issue.shape[2] // 243)
        return V_

    def _geometrie(self, P, sdf=None):
        """Flügel je Milieu (Entscheidung offen, 6. Dezember 2026, Daten fluegel). Jeder Flügel hat einen Anteil, je Achse eine Richtung
        (welches Ende für ihn das harte ist, 0 heißt alle Anteile in der Mitte) und wahlweise einen Teil der Spanne des Milieus
        (teil, als Bruchteile, damit er mit der Spanne wandert). Pragmatisch, prinzipientreu und kompromisslos liegen innerhalb des
        Flügels auf der Linie vom gemäßigten zum harten Ende (LAGE). Die Wähler einer Gruppe sind die Mischung ihrer Flügel, jeder
        Flügel hat 243 Stützstellen. Die Richtung steht je Milieu in den Daten und wird nicht mehr aus dem Abstand zu 0 geraten."""
        D = self.D
        FL = D["fluegel"]; F = max(len(v) for v in FL.values())
        G, N = len(GRUPPEN), 243 * F
        # Laufzeit: Nähe und Vorauswahl sind je Achse getrennt rechenbar. Statt jeden der 243 Punkte auf 5 Achsen mit jeder Partei
        # zu vergleichen, werden je Achse die 3 Stützstellen gerechnet und in derselben Reihenfolge zusammengezählt (gleiches Ergebnis)
        ax = np.zeros((G, F, 5, 3)); wts = np.zeros((G, N)); c_ax = np.zeros((G, F, 5)); sd_ax = np.zeros((G, F, 5))
        lim = np.full((G, 5), np.inf)
        wvec = np.zeros((G, 5)); wvf = np.zeros((G, F, 5))
        for g, (m, a) in enumerate(GRUPPEN):
            _sf = (sdf or {}).get(m, 1.0)
            sd_rand_, sd_kern_ = (P["sd_rand"] * _sf, P["sd_kern"] * _sf) if sdf else (P["sd_rand"], P["sd_kern"])
            for f in range(F):
                fl = FL[m][f] if f < len(FL[m]) else FL[m][0]
                for i, x in enumerate(ACH):
                    lo0, hi0 = D["spannen"][m][x][:2]
                    t0, t1 = fl.get("teil", {}).get(x, (0.0, 1.0))
                    lo, hi = lo0 + (hi0 - lo0) * t0, lo0 + (hi0 - lo0) * t1
                    if x in fl.get("bereich", {}): lo, hi = fl["bereich"][x]   # 173, Lage des Flügels in Punkten der Achse
                    w = hi - lo
                    st = self.stufe(m, x)
                    r = fl["richtung"][x]
                    if r == 0: c = (lo + hi) / 2
                    else:
                        out, mod = (hi, lo) if r > 0 else (lo, hi)
                        c = mod + (out - mod) * LAGE[a]
                    if st == "rand": sd = w * sd_rand_
                    else:
                        sd = w * sd_kern_
                        lim[g, i] = SCHMERZ[st][a]
                        # Testschalter für die Messung (uebergabe/diag/schmerz_w.py, zentrum_stufe.py), im Spiel aus
                        if x == "W" and st != "kern" and r == 0 and W_SCHMERZ_MITTE[0]: lim[g, i] = SCHMERZ[st]["prag"]
                        if x == "W" and SD_W[0]: sd = w * SD_W[0]
                    c_ax[g, f, i] = c; sd_ax[g, f, i] = sd
                    wvec[g, i] = D["gewichte"][m][x] / 100 * P.get("imp_" + x, 1.0)
                    # 168 (BV) ein Flügel mit verwandtem Milieu gewichtet die Achsen wie dieses
                    wvf[g, f, i] = D["gewichte"][_verwandt(D, m, f) or m][x] / 100 * P.get("imp_" + x, 1.0) * POS_ACHSE.get(x, 1.0)   # 382
                    # R4 a (Folgeauftrag zu v34, Vorschlag, KT_AN=fluegel_gewicht). Ein Flügel kann eigene Achsgewichte haben (nur Gewicht,
                    # nicht die Stufe der Achse für die Schmerzgrenze)
                    if isinstance(fl, dict) and fl.get("gewichte") and x in fl["gewichte"]: wvf[g, f, i] = fl["gewichte"][x] / 100 * P.get("imp_" + x, 1.0) * POS_ACHSE.get(x, 1.0)   # 382
                wts[g, 243 * f:243 * (f + 1)] = _WTS() * (fl["anteil"] if f < len(FL[m]) else 0.0)
        ax = np.clip(c_ax[:, :, :, None] + sd_ax[:, :, :, None] * GH_X, -100, 100)   # Laufzeit: alle Stützstellen in einem Schritt
        pos = np.array([[D["positionen"][p][x] for x in ACH] for p in PARTEIEN])  # (P,5)
        Pn_ = len(PARTEIEN)
        d1 = np.abs(ax[:, :, None, :, :] - pos[None, None, :, :, None])  # (G,F,P,5,3)
        t1_ = (d1 / 100) ** 2 * wvf[:, :, None, :, None]
        okx = d1 <= lim[:, None, None, :, None]
        form = [(G, F, Pn_, 3, 1, 1, 1, 1), (G, F, Pn_, 1, 3, 1, 1, 1), (G, F, Pn_, 1, 1, 3, 1, 1), (G, F, Pn_, 1, 1, 1, 3, 1), (G, F, Pn_, 1, 1, 1, 1, 3)]
        summe_ = t1_[:, :, :, 0, :].reshape(form[0]) + t1_[:, :, :, 1, :].reshape(form[1])
        okk = okx[:, :, :, 0, :].reshape(form[0]) & okx[:, :, :, 1, :].reshape(form[1])
        for i in (2, 3, 4):
            summe_ = summe_ + t1_[:, :, :, i, :].reshape(form[i]); okk = okk & okx[:, :, :, i, :].reshape(form[i])
        issue = np.ascontiguousarray((-P["beta"] * summe_).reshape(G, F, Pn_, 243).transpose(0, 2, 1, 3)).reshape(G, Pn_, N)   # (G,P,N)
        ok = np.ascontiguousarray(okk.reshape(G, F, Pn_, 243).transpose(0, 2, 1, 3)).reshape(G, Pn_, N)
        return issue, ok, None, wts

    def _konz_f(self, F):
        """Faktor je Gruppe, Partei und Flügel auf die Bindung (BIND_FL), 1 ohne Eintrag."""
        k = np.ones((len(GRUPPEN), len(PARTEIEN), F))
        if BIND_FL:
            gm = {}
            for g, (m, a) in enumerate(GRUPPEN): gm.setdefault(m, []).append((g, ANT.index(a)))
            for (m, p), f in BIND_FL.items():
                if p not in PARTEIEN or m not in gm: continue
                j = PARTEIEN.index(p); n = min(F, f.shape[1])
                for g, ai in gm[m]: k[g, j, :n] = f[ai, :n]
        return k

    def _ki(self):
        """Zustimmung jeder Partei zu den Kerninteressen der Gruppe. v338 (Befund 105, Entscheidung vom 4. Dezember 2026) die Haltung
        kommt im Spiel aus der aktuellen Haltung der Partei (KI_HALTUNG), auch für neue Parteien und nach Haltungswechseln, sonst
        aus der Starttabelle."""
        D = self.D
        ki = np.zeros((len(GRUPPEN), len(PARTEIEN)))
        # Laufzeit: die Haltung einer Partei zu einem Kerninteresse ist für alle Gruppen dieselbe, sie wird je Kerninteresse und Partei
        # einmal geholt und in derselben Reihenfolge wie vorher aufgezählt (gleiches Ergebnis)
        for k in D["kerninteressen"]:
            gi = np.array([g for g, (m, a) in enumerate(GRUPPEN) if m in k["milieus"]], dtype=int)
            if not len(gi): continue
            for j, p in enumerate(PARTEIEN):
                h = KI_HALTUNG(k["gesetz"], p) if KI_HALTUNG else None
                if h is None: h = k["parteien"].get(KURZ.get(p), 0) * k["haltung_milieu"]
                ki[gi, j] += h
        return ki

    def _rest(self, P, issue, ok, ki, wts, okany=None, ohne_punkte=False):
        issue_arg = issue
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
                    if P.get("bel_rel") and km and km in REL_MIL.get(m, {}): bel = bel + P["bel_rel"] * _rel_kand(m, km) * (1.5 if nm in TRIBUNE else 1.0)   # v337 (56), 227, FV
                    if BEL_OFF and nm in BEL_OFF: bel = bel + BEL_OFF[nm].get(m, 0.0)   # 230
                    cand[g, l] = cw[g] * (chef * P["eta"] * (bel - 50) / 50 * bek / 100 + P["zeta"] * (1.0 if km == m else _lage(m, L)) + (P.get("xi", 0.0) * bek / 100 if (P.get("xi_spitze") and km == m) else 0.0)
                                          + (P.get("xi", 0.0) if L in LISTEN_MILIEU.get(m, []) else 0.0))
            if _memo is not None: _memo[("cand", _mk)] = cand.copy()
        # Laufzeit: alles ab hier hängt nicht an den Stützstellen. Innerhalb eines Aufrufs von setze_listen wird es einmal gerechnet und
        # für die Fassungen mit anderer Streuung wiederverwendet. Die Regeln der Vorauswahl werden als Masken je Gruppe und Partei
        # gemerkt und in derselben Reihenfolge angewendet (erst ausschließen, dann öffnen, dann die Vorauswahl nach dem Verhältnis)
        _rk2 = ("rest", _mk, P.get("klientel"), P.get("kand_oeffnet"), P.get("rel_anpassen", True), repr(P.get("rel_grenze")), repr(P.get("rel_grenze_anteil")), P.get("bel_rel"))
        if _memo is not None and _rk2 in _memo:
            cand_p, cap, neu, rel, aus_, auf_, geht_ = [x.copy() if isinstance(x, np.ndarray) else x for x in _memo[_rk2]]
        else:
            aus_ = np.zeros((len(GRUPPEN), len(PARTEIEN)), bool); auf_ = np.zeros((len(GRUPPEN), len(PARTEIEN)), bool); geht_ = None
            # v337 (62) Spitzenkandidat wirkt nur auf seine Partei, bei den übrigen Mitgliedern wirkt ihr eigener Chef
            cand_p = np.zeros((len(GRUPPEN), len(PARTEIEN)))
            for j, p in enumerate(PARTEIEN):
                k = CHEF_STATT.get(p)
                if not k: continue
                nm, bek, bel0, km = k
                for g, (m, a) in enumerate(GRUPPEN):
                    bel = bel0 + (P.get("bel_rel", 0.0) * _rel_kand(m, km) * (1.5 if nm in TRIBUNE else 1.0) if P.get("bel_rel") and km in REL_MIL.get(m, {}) else 0.0)   # FV
                    if BEL_OFF and nm in BEL_OFF: bel = bel + BEL_OFF[nm].get(m, 0.0)   # 230
                    eig = cw[g] * (P["eta"] * (bel - 50) / 50 * bek / 100 + (P["zeta"] if km == m else 0.0))
                    cand_p[g, j] = eig - cand[g, P_LISTE[j]]
            cap = np.array([OBERGRENZE[a] for (m, a) in GRUPPEN])
            neu = np.array([p in NEUE_PARTEIEN for p in PARTEIEN])
            if P.get("klientel"):
                for g, (m, a) in enumerate(GRUPPEN):
                    for j, p in enumerate(PARTEIEN):
                        if p in KLIENTEL and m not in ZIELMILIEUS[p]:
                            aus_[g, j] = True; auf_[g, j] = False
            # v338 (Lücke 68) prinzipientreue und kompromisslose Ultraorthodoxe wählen nur Parteien mit Rat (Ra'am wirkt nicht auf Wähler)
            if RAT:
                for g, (m, a) in enumerate(GRUPPEN):
                    if m == "Ultraorthodoxe" and a in ("prinz", "kompr") and not _rat_nach_fluegel(self.D, m):
                        for j, p in enumerate(PARTEIEN):
                            if p not in RAT or p == "Ra'am": aus_[g, j] = True; auf_[g, j] = False
            if P.get("kand_oeffnet"):
                for g, (m, a) in enumerate(GRUPPEN):
                    for j, p in enumerate(PARTEIEN):
                        if LN[P_LISTE[j]] in LISTEN_MILIEU.get(m, []):
                            auf_[g, j] = True; aus_[g, j] = False
            _rk = ("rel", P.get("rel_anpassen", True))
            if _memo is not None and _rk in _memo: rel = _memo[_rk].copy()
            else:
                # Laufzeit: das Verhältnis jeder Gruppe zu jeder Partei hängt nur an den Zielmilieus der Parteien, ihrem Faktor und den
                # Verhältnissen der Milieus. Es wird mit genau diesen Daten als Schlüssel über die Aufrufe hinweg aufbewahrt (gleiches Ergebnis)
                _rg = (P.get("rel_anpassen", True), tuple(PARTEIEN), tuple(GRUPPEN), tuple(tuple(ZIELMILIEUS[p_]) if p_ in ZIELMILIEUS else None for p_ in PARTEIEN),
                       tuple(REL_FAKTOR.get(p_, 1.0) for p_ in PARTEIEN), tuple(VERHAELTNIS.items()))
                rel = _REL_G.get(_rg)
                if rel is None:
                    rel = np.array([[verhaeltnis(m, a, p, P.get("rel_anpassen", True)) for p in PARTEIEN] for (m, a) in GRUPPEN])
                    if len(_REL_G) > 64: _REL_G.clear()
                    _REL_G[_rg] = rel.copy()
                else: rel = rel.copy()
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
                    faellt = ~alle   # Laufzeit: je Liste alle Gruppen auf einmal (gleiches Ergebnis)
                    if RAT and any(PARTEIEN[j] in RAT for j in js):
                        faellt = faellt & ~np.array([m == "Ultraorthodoxe" and (a in ("prinz", "kompr") or _rat_nach_fluegel(self.D, m)) for (m, a) in GRUPPEN])
                    if faellt.any(): geht[np.ix_(faellt, js)] = False
                geht_ = geht
            if _memo is not None: _memo[_rk2] = [x.copy() if isinstance(x, np.ndarray) else x for x in (cand_p, cap, neu, rel, aus_, auf_, geht_)]
        # Laufzeit: gleiche Reihenfolge wie vorher (erst ausschließen, dann öffnen, dann die Vorauswahl nach dem Verhältnis), aber als
        # Maske je Gruppe und Partei und in einem Durchgang über die Stützstellen. ok_any sagt je Gruppe und Partei, ob die Partei an
        # irgendeiner Stützstelle in Frage kommt (wird an mehreren Stellen gebraucht)
        bleibt = ~aus_ & ~auf_; offen = auf_
        if geht_ is not None: bleibt = bleibt & geht_; offen = offen & geht_
        if okany is None: okany = ok.any(-1)
        ok_any = (bleibt & okany) | offen
        if ohne_punkte: ok = None   # der Aufrufer braucht die Stützstellen nicht (Ausnahme-Wähler, waehler.setze_listen)
        else:
            ok_geo = ok
            ok = ok & bleibt[:, :, None]
            if offen.any(): ok[offen] = True
            # 168 (BV, von Pascal entschieden). Ein Flügel kann ein verwandtes Milieu nennen. Seine Wähler haben dann zu den Parteien
            # das Verhältnis dieses Milieus (Vorauswahl und Abzug bei negativem Verhältnis) und gewichten die Achsen wie dieses.
            # Bindung, Kerninteressen, Kandidat und Rat bleiben die des eigenen Milieus. Allgemein, zum Start nennt nur der nationale
            # Rand der Ultraorthodoxen die Nationalreligiösen. Schalter KT_AUS=fluegel_verwandt
            for g, (m, a) in enumerate(GRUPPEN):
                for f_ in range(min(len(self.D["fluegel"][m]), ok.shape[2] // 243)):
                    m2 = _verwandt(self.D, m, f_)
                    if not m2: continue
                    r2 = np.array([verhaeltnis(m2, a, p, P.get("rel_anpassen", True)) for p in PARTEIEN])
                    th = (P["rel_grenze_anteil"][a] if P.get("rel_grenze_anteil") else P.get("rel_grenze"))
                    g2 = (r2 > th) if th is not None else np.ones(len(PARTEIEN), bool)
                    for l in range(len(LN)):   # eine gemeinsame Liste fällt, wenn ein Partner aus der Vorauswahl fällt
                        js = [j for j in range(len(PARTEIEN)) if P_LISTE[j] == l]
                        if len(js) > 1 and not g2[js].all(): g2[js] = False
                    sl = slice(243 * f_, 243 * (f_ + 1))
                    ok[g, :, sl] = ok_geo[g, :, sl] & (~aus_[g] & ~auf_[g] & g2)[:, None]
                    if auf_[g].any(): ok[g, auf_[g] & g2, sl] = True
                    d_ = (P.get("lam_rel", 0.0) or 0.0) * (r2 - rel[g]) + (P.get("lam_neg", 0.0) or 0.0) * (np.minimum(r2, 0.0) - np.minimum(rel[g], 0.0))
                    if _VERWANDT_KI and (m2, a) in GRUPPEN and ki is not None:
                        d_ = d_ + P["gamma"] * (ki[GRUPPEN.index((m2, a))] - ki[g])
                    if np.abs(d_).max() > 0:
                        if issue is issue_arg: issue = issue.copy()
                        issue[g, :, sl] = issue[g, :, sl] + d_[:, None]
                    ok_any[g] = ok_any[g] | ok[g].any(-1)
            # 161 (C 1) im Flügel, der dem Rat folgt, kommen nur Parteien mit Rat in Frage (Ra'am wirkt nicht auf diese Wähler)
            if RAT:
                for g, (m, a) in enumerate(GRUPPEN):
                    if not _rat_nach_fluegel(self.D, m) or ok.shape[2] < 243 * 2: continue
                    f0 = RAT_FLUEGEL[m]
                    for j, p in enumerate(PARTEIEN):
                        if p not in RAT or p == "Ra'am": ok[g, j, 243 * f0:243 * (f0 + 1)] = False
                    ok_any[g] = ok_any[g] & ok[g].any(-1)
        return dict(issue=issue, ok=ok, ki=ki, tau=tau, cand=cand, wts=wts, cap=cap, neu=neu, rel=rel, cand_p=cand_p, ok_any=ok_any)

    def gleichgewicht(self, P, V, it_max=200, tol=0.02):
        """Laufzeit: Gruppen aus Milieus mit weniger Flügeln haben in der zweiten Hälfte der Stützstellen nur Gewicht 0. Mit fester
        Bindung (im Spiel) rechnet jede Gruppe für sich, deshalb werden die Gruppen nach Zahl der Flügel getrennt gerechnet, jede nur
        mit ihren echten Stützstellen."""
        G = len(GRUPPEN); N = V["issue"].shape[2]; Fz = N // 243
        nf = [min(Fz, len(self.D["fluegel"][m])) for (m, a) in GRUPPEN]
        if P.get("fix_B") is None or Fz == 1 or min(nf) == Fz or V["issue"].shape[0] != G or P.get("asc_maske") or P.get("asc_ziel"):
            return self._gleichgewicht(P, V, it_max, tol)
        out = None
        for k in sorted(set(nf)):
            idx = [g for g in range(G) if nf[g] == k]; n = 243 * k
            Vb = dict(V)
            for key in ("issue", "ok"):
                if isinstance(V.get(key), np.ndarray): Vb[key] = V[key][idx][:, :, :n]
            if isinstance(V.get("konz_f"), np.ndarray): Vb["konz_f"] = V["konz_f"][idx][:, :, :k]
            Vb["wts"] = V["wts"][idx][:, :n]
            for key in ("ki", "cand", "rel", "cand_p", "tau", "cap"):
                if isinstance(V.get(key), np.ndarray) and V[key].ndim >= 1 and V[key].shape[0] == G: Vb[key] = V[key][idx]
            Pb = dict(P)
            for key in ("fix_B", "zusatz", "wk", "wirk", "asc_versatz", "teilung", "amt_rat"):   # amt_rat 396
                if P.get(key) is not None:
                    x = np.asarray(P[key])
                    if x.ndim == 2 and x.shape[0] == G: Pb[key] = x[idx]
            r = self._gleichgewicht(Pb, Vb, it_max, tol, [GRUPPEN[g] for g in idx])
            if out is None:
                out = dict(share_L=np.zeros((G,) + r["share_L"].shape[1:]), share_P=np.zeros((G,) + r["share_P"].shape[1:]), verf=np.zeros(G),
                           B=np.zeros((G,) + r["B"].shape[1:]), it=r["it"], share_PF=np.zeros((G, Fz, r["share_P"].shape[1])))
            for key in ("share_L", "share_P", "verf", "B"): out[key][idx] = r[key]
            out["share_PF"][idx, :k] = r["share_PF"]
        return out

    def _gleichgewicht(self, P, V, it_max=200, tol=0.02, GRUPPEN_=None):
        GRUPPEN_ = GRUPPEN if GRUPPEN_ is None else GRUPPEN_
        G, Pn = len(GRUPPEN_), len(PARTEIEN)
        fest = P.get("fix_B") is not None
        if fest:
            B = np.array(P["fix_B"])
        elif VORGESCHICHTE is None:
            B = np.where(V["neu"][None, :], 0.0, V["cap"][:, None] * 0.5) * np.ones((G, Pn))
        else:
            B = np.zeros((G, Pn))
            for g, (m, a) in enumerate(GRUPPEN_):
                for p, f in VORGESCHICHTE.get(m, {}).items():
                    B[g, PARTEIEN.index(p)] = V["cap"][g] * f
        for it in range(it_max):
            _kf = V.get("konz_f"); _teil_f = False
            if _kf is not None and _kf.shape[0] == G and _kf.shape[2] * 243 == V["issue"].shape[2]:
                # Laufzeit: die Bindung ist innerhalb eines Flügels an jeder Stützstelle gleich. Sie wird je Flügel gerechnet und in
                # einem Schritt zu den Positionen gezählt. Gedeckelt bei der Obergrenze des Anteils
                _bf = P["delta"] * np.minimum(V["cap"][:, None, None], B[:, :, None] * _kf) / 100   # (G,P,F)
                if BIND_ANT: _bf = _bf * bind_ant(GRUPPEN_)[:, None, None]   # 369
                if LAGERBINDUNG: _bf = lager_mix(_bf)   # 361
                _tf = P.get("teilung_f")
                if _tf is not None and np.shape(_tf) == _bf.shape: _bf = _bf + np.asarray(_tf) / V["tau"][:, None, None]; _teil_f = True
                _ib = (V["issue"].reshape(G, Pn, _kf.shape[2], 243) + _bf[:, :, :, None]).reshape(G, Pn, V["issue"].shape[2])
            else:
                _ib = V["issue"] + (P["delta"] * (lager_mix(B) if LAGERBINDUNG else B)[:, :, None] * (bind_ant(GRUPPEN_)[:, None, None] if BIND_ANT else 1.0) / 100)   # 361, 369
            _klein = (P["gamma"] * V["ki"] + P.get("lam_rel", 0.0) * V["rel"]
                              + (np.array(P["zusatz"]) if P.get("zusatz") is not None else 0.0)
                              + P.get("lam_neg", 0.0) * np.minimum(V["rel"], 0.0) + V.get("cand_p", 0.0)
                              + (np.array(P["wk"]) if P.get("wk") is not None else 0.0)
                              + ((lambda _w: _w if _w.ndim == 2 else _w[None, :])(np.array(P["wirk"])) if P.get("wirk") is not None else 0.0)
                              + (np.array(P["asc_versatz"]) if P.get("asc_versatz") is not None else 0.0)
                              + (np.array(P["teilung"]) / V["tau"][:, None] if (P.get("teilung") is not None and not _teil_f) else 0.0))[:, :, None]
            # Laufzeit: an Ort und Stelle statt über zwei neue Felder (gleiche Rechnung in gleicher Reihenfolge, gleiches Ergebnis)
            if _ib is V["issue"] or not _ib.flags.writeable or _ib.shape != np.broadcast_shapes(_ib.shape, np.shape(_klein)): u = _ib + _klein
            else: u = _ib; u += _klein
            if P.get("amt_rat") is not None and RAT:
                # 396 (Vorschlag FDM, KT_AN=rat_treu). Wer ohne den Bonus für das Amt eine Partei mit Rat wählen würde, folgt dem Rat,
                # für ihn gilt der Bonus nicht (je Stützstelle)
                _az = np.asarray(P["amt_rat"])[:, :Pn, None]
                _u0 = u - _az
                _okm = V["ok"] if V["ok"].shape == u.shape else np.broadcast_to(V["ok"], u.shape)
                _b0 = np.where(_okm, _u0, -np.inf).argmax(axis=1)   # (G,N)
                _ri = [j for j, p in enumerate(PARTEIEN[:Pn]) if p in RAT]
                if _ri:
                    _m = np.isin(_b0, _ri)[:, None, :]
                    u = np.where(_m, _u0, u)
            if V["ok"].shape == u.shape: u[~V["ok"]] = -np.inf  # (G,P,N)
            else: u = np.where(V["ok"], u, -np.inf)
            # Liste = beste Partei der Liste
            U = np.full((G, len(LN), u.shape[2]), -np.inf)
            # Laufzeit: die beste Partei je Liste braucht nur die Regel zum Rat weiter unten, also nur die Gruppen der Ultraorthodoxen.
            # Für alle anderen Gruppen bleibt das Feld ungefüllt (es wird dort nie gelesen). Ohne solche Gruppen wird es gar nicht
            # angelegt (Bericht v32, Schritt 8, gleiches Ergebnis)
            _gb = [g for g, (m, a) in enumerate(GRUPPEN_) if RAT and m == "Ultraorthodoxe"]
            best = np.zeros((G, len(LN), u.shape[2]), int) if _gb else None
            # Laufzeit: Listen mit einer einzigen Partei in einem Schritt, gemeinsame Listen wie bisher der Reihe nach (gleiches Ergebnis)
            pl_ = np.asarray(P_LISTE[:Pn]); cnt_ = np.bincount(pl_, minlength=len(LN))
            einzel = np.array([j for j in range(Pn) if cnt_[pl_[j]] == 1], dtype=int); mehr = [j for j in range(Pn) if cnt_[pl_[j]] != 1]
            if len(einzel):
                U[:, pl_[einzel]] = u[:, einzel]
                if _gb: best[np.ix_(_gb, pl_[einzel])] = np.where(u[_gb][:, einzel] > -np.inf, einzel[None, :, None], 0)
            for j in mehr:
                l = P_LISTE[j]
                bett = u[:, j] > U[:, l]
                U[:, l] = np.where(bett, u[:, j], U[:, l])
                if _gb: best[_gb, l] = np.where(bett[_gb], j, best[_gb, l])
            ascv = np.array([P.get("asc", {}).get(L, 0.0) for L in LN])[None, :]
            if P.get("asc_maske") == "ohne_partei":
                eigene = set(z for zs in ZIELMILIEUS.values() for z in zs)
                ascv = ascv * np.array([[1.0 if m in eigene else 0.0] * len(LN) for (m, a) in GRUPPEN_])
            if P.get("asc_maske") == "lager":
                eigene = set(z for zs in ZIELMILIEUS.values() for z in zs)
                Z = np.array([[1.0 if (m in eigene and max(V["rel"][g, j] for j in range(Pn) if P_LISTE[j] == l) >= 0) else 0.0
                               for l in range(len(LN))] for g, (m, a) in enumerate(GRUPPEN_)])
                ascv = ascv * Z
            if P.get("asc_ziel"):
                Z = np.array([[1.0 if any(m in ZIELMILIEUS.get(p, ()) for p in LISTEN[L]) else 0.0 for L in LN] for (m, a) in GRUPPEN_])
                ascv = ascv * Z
            Umax = U.copy()
            U = U + V["cand"][:, :, None]; U += ascv[:, :, None]   # Laufzeit: ein Feld weniger, gleiche Reihenfolge
            # v338 (Entscheidung vom 4. Dezember 2026, N) wer einem Rat folgt, wechselt zwischen Räten nur über die Bindung. Bei
            # prinzipientreuen und kompromisslosen Ultraorthodoxen zählt unter den Listen, deren beste Partei einen Rat hat, alles außer der
            # Bindung gleich (ihr Mittel). Laune, Kandidat, Wahlkampf und Ausgangswert verschieben sie nicht von einem Rat zum anderen
            if RAT:
                for g, (m, a) in enumerate(GRUPPEN_):
                    _nf = _rat_nach_fluegel(self.D, m)
                    if m != "Ultraorthodoxe" or (a not in ("prinz", "kompr") and not _nf): continue
                    lr = [l for l in range(len(LN)) if np.isfinite(U[g, l]).any() and PARTEIEN[int(best[g, l, 0])] in RAT and PARTEIEN[int(best[g, l, 0])] != "Ra'am"]
                    if len(lr) < 2: continue
                    bl = P["delta"] * (bind_ant(GRUPPEN_)[g] if BIND_ANT else 1.0) * (lager_mix(B[g][None, :])[0] if LAGERBINDUNG else B[g])[best[g, lr]] / 100   # Laufzeit: wie vorher je Liste und Stützstelle die Bindung der besten Partei, ohne Schleife. 361 mit Lageranteil
                    rest = np.where(np.isfinite(U[g, lr]), U[g, lr] - bl, np.nan)
                    mitte = np.nanmean(rest, axis=0)
                    if BIND_FAKTOR != 1.0:
                        # 352, die Aufteilung zwischen den Räten ist mit dem alten Gewicht der Bindung geeicht. Der Faktor stärkt die Bindung
                        # an den Block der Räte gegen andere Parteien, die Unterschiede zwischen den Räten bleiben so groß wie vorher
                        blm = bl.mean(axis=0, keepdims=True); bl = blm + (bl - blm) / BIND_FAKTOR
                    neu_u = np.where(np.isfinite(U[g, lr]), mitte[None, :] + bl, U[g, lr])
                    if _nf and U.shape[2] >= 243 * 2:   # 161 (C 1) nur an den Stützstellen des Flügels, der dem Rat folgt
                        f0 = RAT_FLUEGEL[m]; alt_u = U[g, lr].copy(); alt_u[:, 243 * f0:243 * (f0 + 1)] = neu_u[:, 243 * f0:243 * (f0 + 1)]; neu_u = alt_u
                    U[g, lr] = neu_u
            fin = np.isfinite(U)
            avail = fin.any(1)  # (G,N)
            mx = np.where(fin, U, -1e9).max(1, keepdims=True)
            # Laufzeit: dieselben Schritte an Ort und Stelle (Abstand zum Besten, mal Streuung, e hoch), dann 0 wo keine Liste wählbar ist
            E = U - mx; E *= V["tau"][:, None, None]
            np.exp(E, out=E); E[~fin] = 0.0
            if E.shape[2] == 1:
                # ohne Stützstellen (eine Spalte) zählt numpy über die Listen in anderer Reihenfolge zusammen als mit vielen Spalten.
                # Hier der Reihe nach wie dort, damit das Ergebnis bis ins letzte Bit gleich bleibt
                S = E[:, 0:1].copy()
                for l_ in range(1, E.shape[1]): S = S + E[:, l_:l_ + 1]
            else: S = E.sum(1, keepdims=True)
            # Laufzeit: wo die Summe 0 ist, sind alle E genau 0 (sie sind nie negativ), E durch 1 ist dort schon 0. Das frühere äußere
            # where änderte nichts. Das Produkt mit den Gewichten wird einmal gerechnet und unten für Parteien mit eigener Liste benutzt
            if (S >= 0).all(): Pr = E; Pr /= np.where(S > 0, S, 1)  # (G,L,N)
            else: Pr = np.where(S > 0, E / np.where(S > 0, S, 1), 0.0)
            # Themenpartei (CL, Entscheidung von Pascal vom 8. Dezember 2026). Solange ihr Thema im Wahlkampf aktuell ist, wählt ein
            # Teil jeder Gruppe, deren Milieu ihre Haltung zum Thema teilt, die Partei wegen des Themas, ohne Rücksicht auf Lage und
            # Vorauswahl (wie die Ausnahmewähler). THEMA_WAEHLER wird vom Modul themen gesetzt, {Partei: {(Milieu, Anteil): Teil}}
            # 221 (Folgeauftrag 2 zu v24, Punkt 1, Entscheidung von Pascal). Themenwähler kommen nur aus Stützstellen, für die die Partei
            # in der Vorauswahl steht. Ein Thema entscheidet zwischen Parteien, die ohnehin in Frage kommen. Schalter KT_AUS=thema_vorauswahl
            if THEMA_WAEHLER:
                for _tp, _tx in THEMA_WAEHLER.items():
                    if _tp not in PARTEIEN[:Pn]: continue
                    _tl = P_LISTE[PARTEIEN.index(_tp)]
                    for _tg, _tma in enumerate(GRUPPEN_):
                        _x = _tx.get(tuple(_tma))
                        if not _x: continue
                        if _THEMA_VA:
                            _xv = _x * fin[_tg, _tl]   # (N,) nur wo die Liste der Partei wählbar ist
                            Pr[_tg] *= (1.0 - _xv)[None, :]; Pr[_tg, _tl] += _xv
                        else: Pr[_tg] *= (1.0 - _x); Pr[_tg, _tl] += _x * avail[_tg]
            PW_ = Pr * V["wts"][:, None, :]
            share_L = PW_.sum(-1)  # (G,L) Anteil an allen Punkten
            share_P = np.zeros((G, Pn))
            # v338 (Entscheidung vom 4. Dezember 2026) auch innerhalb einer gemeinsamen Liste wählt jeder mit derselben Streuung wie
            # zwischen Listen. Der Wert der Liste bleibt der ihrer besten Partei, nur die Aufteilung auf die Partner ist weich. Vorher
            # bekam jeder Wähler ganz den nächsten Partner, Tkuma hatte bei den gemäßigten Nationalreligiösen 0 % und Otzma als eigene
            # Liste über die Streuung 11 %, Teil einer Liste zu sein war ein Nachteil
            tau_ = V["tau"][:, None]
            # Laufzeit: eine Partei, die allein auf ihrer Liste steht, bekommt den ganzen Anteil der Liste (ihr Gewicht geteilt durch
            # sich selbst ist genau 1). Die weiche Aufteilung wird nur für gemeinsame Listen gerechnet (gleiches Ergebnis)
            innen_ = np.array([INNEN.get(PARTEIEN[j], 1.0) for j in range(Pn)])
            ein_ = np.array([j for j in einzel if innen_[j] > 0], dtype=int); _es = set(ein_.tolist()); mehr_ = np.array([j for j in range(Pn) if j not in _es], dtype=int)
            pw_ = np.empty((G, Pn, V["wts"].shape[1]))   # die Punkte können fehlen (u mit einer einzigen Spalte), die Gewichte nicht
            if len(ein_): pw_[:, ein_] = PW_[:, pl_[ein_]]   # dasselbe Produkt wie oben für share_L
            if len(mehr_):
                um_ = u[:, mehr_]; Um_ = Umax[:, pl_[mehr_]]
                # Laufzeit: dieselben Schritte an Ort und Stelle (um_ und Um_ sind Kopien)
                _fu = np.isfinite(um_); Um_[~np.isfinite(Um_)] = 0.0
                exm = um_ - Um_; exm *= V["tau"][:, None, None]; np.clip(exm, -50, 0, out=exm); np.exp(exm, out=exm); exm[~_fu] = 0.0
                exm *= innen_[mehr_][None, :, None]
                sum_l = np.zeros((G, len(LN), u.shape[2]))
                for k_, j in enumerate(mehr_): sum_l[:, P_LISTE[j]] += exm[:, k_]
                S_ = sum_l[:, pl_[mehr_]]
                # Laufzeit: an Ort und Stelle, Reihenfolge wie vorher (Anteil der Liste mal Anteil in der Liste, dann mal Gewicht). Wo die
                # Summe der Liste 0 ist, wird wie vorher 0 gesetzt
                _q = exm / np.where(S_ > 0, S_, 1.0); _q[~(S_ > 0)] = 0.0
                _pm = Pr[:, pl_[mehr_]]; _pm *= _q
                if _pm.shape[2] == V["wts"].shape[1]: _pm *= V["wts"][:, None, :]; pw_[:, mehr_] = _pm
                else: pw_[:, mehr_] = _pm * V["wts"][:, None, :]   # ohne Stützstellen (eine Spalte)
            share_P = pw_.sum(-1)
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
        Fz = V["wts"].shape[1] // 243
        wf = V["wts"].reshape(G, Fz, 243).sum(-1)
        x_ = np.ascontiguousarray(pw_).reshape(G, Pn, Fz, 243).sum(-1).transpose(0, 2, 1)   # (G,F,P)
        share_PF = np.where(wf[:, :, None] > 0, x_ / np.where(wf > 0, wf, 1.0)[:, :, None], 0.0)
        if _FANG[0] is not None and V["wts"].shape[1] > 1:   # nur Messung (Verlaufstest, Wählerwanderung je Stützstelle), sonst nichts
            for g_, gr_ in enumerate(GRUPPEN_): _FANG[0][tuple(gr_)] = (pw_[g_].copy(), V["wts"][g_].copy(), list(PARTEIEN[:Pn]))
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
        # Laufzeit: nur die Gruppen der Milieus im Mix, in derselben Reihenfolge wie vorher (gleiches Ergebnis)
        if len(mix_abs) == 1:
            _m1 = next(iter(mix_abs)); _gi = _GRUPPEN_VON.get(_m1)
            if _gi is None or _GRUPPEN_VON.get(None) is not GRUPPEN or _GRUPPEN_VON.get(0) != len(GRUPPEN):
                _GRUPPEN_VON.clear(); _GRUPPEN_VON[None] = GRUPPEN; _GRUPPEN_VON[0] = len(GRUPPEN)
                for g_, (m_, a_) in enumerate(GRUPPEN): _GRUPPEN_VON.setdefault(m_, []).append((g_, (m_, a_)))
                _gi = _GRUPPEN_VON.get(_m1, [])
        else: _gi = list(enumerate(GRUPPEN))
        _mobc = {}
        for g, (m, a) in _gi:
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
            if NETZ:
                _nz = _netz_liste(m, ort)
                if _nz is not None:   # 299 (FAK) der Anteil im Netz wählt die Liste der Netzpartei
                    st -= k * bet * _nz[1] * R["share_L"][g]; st[_nz[0]] += k * bet * _nz[1] * R["share_L"][g].sum()
            w += k * bet * R["verf"][g]
            # Laufzeit: die Mobilisierung hängt nur an Milieu und Ort, sie wird je Aufruf einmal je Milieu gebaut (gleiches Ergebnis)
            _mo = _mobc.get(m)
            if _mo is None:
                mob = dict(MOB.get((m, ort)) or MOB.get((m, None)) or {})
                for L_, x_ in (MOB_WK.get((m, ort)) or {}).items(): mob[L_] = min(1.0, mob.get(L_, 0.0) + x_)
                _mo = _mobc[m] = (mob, np.array([mob.get(L, 0.0) for L in LN]) if mob else None)
            if _mo[0]:   # Anhänger der Liste gehen öfter wählen, Abstand zur Obergrenze 95 %
                ex = _mo[1] * max(0.0, 0.95 - bet) * R["share_L"][g]
                st += k * ex; w += k * ex.sum()
        return st, (w / n if n else 0)

    def land(self):
        """Laufzeit: dieselbe Rechnung wie _land_alt (je Region und Milieu region), aber je Milieu für alle Regionen zugleich. Jeder
        Wert entsteht mit denselben Rechenschritten in derselben Reihenfolge (Produkte je Region, Summen über die Gruppen der Reihe
        nach, Summen über Regionen und Milieus der Reihe nach), das Ergebnis ist bis aufs Bit gleich. Mit KT_LAND_PRUEF=1 rechnet
        jeder Aufruf beide Wege und bricht bei der kleinsten Abweichung ab."""
        out = self._land_neu()
        if _LAND_PRUEF:
            alt = self._land_alt()
            assert np.array_equal(out[0], alt[0]) and out[1] == alt[1] and all(np.array_equal(out[2][m], alt[2][m]) for m in alt[2]), "land weicht ab"
        return out

    def _land_neu(self):
        D, R = self.D, self.R
        reg = D["regionen"]; rn = list(reg); nR = len(rn); nL = len(LN)
        aus_ = WBET.get("ausland"); boy_ = WBET.get("boykott"); ausser_ = WBET.get("ausserhalb", 1.0)
        sL = R["share_L"]; vf = R["verf"]
        if _GRUPPEN_VON.get(None) is not GRUPPEN or _GRUPPEN_VON.get(0) != len(GRUPPEN):
            _GRUPPEN_VON.clear(); _GRUPPEN_VON[None] = GRUPPEN; _GRUPPEN_VON[0] = len(GRUPPEN)
            for g_, (m_, a_) in enumerate(GRUPPEN): _GRUPPEN_VON.setdefault(m_, []).append((g_, (m_, a_)))
        bedu = np.array([0.8 if r == "Restregion Süd" else 1.0 for r in rn])
        qf = np.array([ausser_ if r not in STAEDTE else 1.0 for r in rn])
        mixm = {m: np.array([reg[r]["wb"] * reg[r]["anteile"][m] for r in rn]) for m in MIL}
        if aus_:
            ausl_r = [sum(reg[r]["wb"] * reg[r]["anteile"][m] * aus_.get(m, 0.0) for m in MIL) / reg[r]["wb"] for r in rn]
        S_m = {}; T_m = {}
        for m in MIL:
            x = mixm[m]
            st = np.zeros((nR, nL)); w = np.zeros(nR)
            if aus_:
                am = aus_.get(m, 0.0)
                ausl = np.array([(0 + x[i] * am) / x[i] if x[i] else 0.0 for i in range(nR)])
            else: ausl = np.zeros(nR)
            mob_ = None
            for g, (m_, a) in _GRUPPEN_VON.get(m, []):
                ant = np.full(nR, D["anteile"][m][a])
                if m == "Ultraorthodoxe" and boy_:
                    b0 = D["anteile"][m].get("boykott", 0.0)
                    ant = np.array([D["anteile"][m][a] * (1 - boy_.get(r, boy_.get("_sonst", b0))) / (1 - b0) for r in rn])
                k = x * (1 - ausl) * ant
                bet = D["beteiligung"][m][a] * (bedu if m == "Arabische Bürger" else 1.0) * qf
                bet = np.minimum(0.95, bet)
                kb = k * bet
                st += kb[:, None] * sL[g][None, :]
                if NETZ:
                    for i_, r_ in enumerate(rn):
                        _nz = _netz_liste(m, r_)
                        if _nz is not None:   # 299 (FAK) wie in region
                            st[i_] -= kb[i_] * _nz[1] * sL[g]; st[i_, _nz[0]] += kb[i_] * _nz[1] * sL[g].sum()
                w += kb * vf[g]
                if mob_ is None:
                    rows_ = []; vecs_ = []
                    for i, r in enumerate(rn):
                        mob = dict(MOB.get((m, r)) or MOB.get((m, None)) or {})
                        for L_, x_ in (MOB_WK.get((m, r)) or {}).items(): mob[L_] = min(1.0, mob.get(L_, 0.0) + x_)
                        if mob: rows_.append(i); vecs_.append([mob.get(L, 0.0) for L in LN])
                    mob_ = (np.array(rows_, dtype=int), np.array(vecs_, dtype=float).reshape(len(rows_), nL))
                if len(mob_[0]):
                    ri = mob_[0]
                    ex = (mob_[1] * np.maximum(0.0, 0.95 - bet[ri])[:, None]) * sL[g][None, :]
                    st[ri] += k[ri][:, None] * ex; w[ri] += k[ri] * ex.sum(axis=1)
            t = np.where(x != 0, w / np.where(x != 0, x, 1.0), 0.0)
            if aus_:
                am = aus_.get(m, 0.0)
                f = np.array([(1 - ausl_r[i]) / (1 - am) if am < 1 else 0 for i in range(nR)], dtype=float)
                st = st * f[:, None]; t = t * f
            S_m[m] = st; T_m[m] = t
        # Summen der Reihe nach, zuerst Regionen, darin Milieus
        st_all = np.stack([S_m[m][i] for i in range(nR) for m in MIL])
        st = np.zeros(nL)
        for row in st_all: st += row
        mil_st = {m: np.zeros(nL) for m in MIL}
        for i in range(nR):
            for m in MIL: mil_st[m] += S_m[m][i]
        w = 0.0; n = 0.0
        for i in range(nR):
            for m in MIL: w += float(T_m[m][i]) * float(mixm[m][i]); n += float(mixm[m][i])
        return st, w / n, mil_st

    def _land_alt(self):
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


_GRUPPEN_VON = {}   # Laufzeit: Gruppen je Milieu für region
# 299 (FAK, Folgeauftrag zu Bericht v35, Entscheidung 4, Standard seit Bericht v36, Schalter KT_AUS=netz_negev, Anteil geeicht, KT_NETZ).
# Doc Ausnahmen, wählen nach Person, Familien und Patronage, etwa bei Beduinen. Ein Anteil der arabischen Bürger in der Restregion Süd
# (die Beduinen im Negev) wählt nach dem örtlichen Netz. Wer ein Netz hat, ist Parteidaten wie der Rat der Ultraorthodoxen, Ra'am über
# den südlichen Zweig der Islamischen Bewegung (Dayan Center, Religion and Politics in the Negev, Juni 2026). Die Stimmen gehen an die
# Liste, auf der die Partei steht, tritt sie allein an, an sie selbst. Steht die Partei nicht zur Wahl, wählt der Anteil wie alle
NETZ_AN = "netz_negev" not in (os.environ.get("KT_AUS") or "").split(",")   # Standard seit Bericht v36 (v409), KT_AUS=netz_negev für den alten Stand
NETZ = {("Arabische Bürger", "Restregion Süd"): ("Ra'am", float(os.environ.get("KT_NETZ", "0.7")))} if NETZ_AN else {}
def _netz_liste(m, ort):
    """Index der Liste mit der Netzpartei und Anteil, sonst None."""
    e = NETZ.get((m, ort))
    if not e: return None
    pp = globals()["PARTEIEN"]; pl = globals()["P_LISTE"]
    if e[0] not in pp: return None
    j = pp.index(e[0])
    return (int(pl[j]), e[1]) if j < len(pl) else None
_LAND_PRUEF = os.environ.get("KT_LAND_PRUEF") == "1"   # Prüfung der schnellen Rechnung in land gegen die alte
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
