"""Laune der Teilgruppen, Reize aus Beschlüssen, Verschiebung der Anteile, Laune bei der Wahl (Konzept v322).
Übergang: nur Reize aus Gesetzen (Haltung), Ergebnis und Ereignisse folgen in Stufe 4."""
import math, os
import numpy as np
from . import waehler as W
from .regierung import _V
import sys
A = sys.modules["abgeleitet"]

HALBWERT = {"prag": 0.5, "prinz": 1.0, "kompr": 2.0}   # Jahre, Abklingen der Reize
STUFE_AERGER = {"kern": 7.5, "neben": 2.5, "rand": 1.0}
ANT = ["prag", "prinz", "kompr"]
# v338 (Lücke 22, Doc Freude und Ärger nach Anteilen)
FREUDE = {"prag": 1.0, "prinz": 1.0, "kompr": 0.5}; AERGER = {"prag": 0.5, "prinz": 1.0, "kompr": 2.0}
ERGEBNIS_F = {"prag": 1.5, "prinz": 1.0, "kompr": 0.5}; HALTUNG_F = {"prag": 0.5, "prinz": 1.0, "kompr": 1.5}

def neu(s):
    s.reize = []   # (milieu, wert, gegen) gegen = "regierung" oder Partei
    s.ruhelage = {m: dict(W.M.D["anteile"][m]) for m in W.MIL}
    # v338 (Lücke 18, Doc Laune bei der Wahl Zeile Startbild) drei Reize vor dem Start, mit ihrem Alter am 1. Januar 2015.
    # Kindergeld Mai 2013 Ärger 15 und Wehrdienstgesetz März 2014 ein Viertel davon bei den Ultraorthodoxen, Juli 2014 bei den
    # arabischen Bürgern 7,5 (Diskriminierung durch ein Ereignis). Die Ausgangswerte eicht danach wahlkampf.kalibrieren mit
    import os
    if "startlaune" not in os.environ.get("KT_AUS", ""):
        s.reize += [["Ultraorthodoxe", -15.0, "regierung", 1.6], ["Ultraorthodoxe", -3.75, "regierung", 0.8],
                    ["Arabische Bürger", -7.5, "regierung", 0.45]]
    s.dauer0 = None

def _stufe(m, a):
    g = W.M.D["gewichte"][m].get(a, 0)
    return "kern" if g >= 30 else ("neben" if g >= 20 else "rand")

def _mitte(m, a):
    lo, hi = W.M.D["spannen"][m][a][:2]; return (lo + hi) / 2

GESETZ_FREUDE = float(os.environ.get("KT_GESETZ_FREUDE", "1.0"))   # (S) 256 (Pascal, 31. Dezember 2026) ein gutes Gesetz freut so stark, wie ein schlechtes ärgert, vorher 0,5
ERFOLG_PARTNER = float(os.environ.get("KT_ERFOLG", "0.33"))        # (S) 256 Anteil der kleineren Partner an Freude und Ärger über die Regierung, für beides gleich (Pascal, 31. Dezember 2026), vorher 0,25
KOAL_HALB = float(os.environ.get("KT_KOAL_HALB", "0"))             # 256 Jahre, in denen sich der Ärger über einen Partner halbiert, 0 heißt, er bleibt, solange die Koalition steht (Pascal, wer als kleine Mittepartei in einer rechten Regierung sitzt, sammelt Ärger an, Vorbild Kulanu 2015 bis 2019)

def beschluss(s, g, vorher):
    """vorher: Achsenwerte des Gesetzes vor dem Beschluss (Achse -> Wert). Reiz je Milieu nach Laune und Tempo."""
    ax = A.G[g]["achsen"]
    for m in W.MIL:
        reiz = 0.0; betrag_teil = 0.0
        for a, e in ax.items():
            nach = e["start"] if e["betrag"] else e["opts"][e["start"]][1]
            c = _mitte(m, a)
            aus = max(-1.0, min(1.0, ((vorher[a] - c) ** 2 - (nach - c) ** 2) / 100 ** 2))
            reiz += aus * STUFE_AERGER[_stufe(m, a)]
        if g in A.KI_MIL and m in A.KI_MIL[g][0]:
            gewollt = A.KI_MIL[g][1]
            from . import land as LD
            if LD.ist_betrag(g):
                # v338 (Lücke 23) Betrag gegen den Bezugswert, Kürzung ärgert doppelt, Erhöhung flacht ab
                b = bezug(s, g, m); nach_v = LD.verhaeltnis(s, g)
                vor_v = getattr(s, "_betrag_vorher", {}).get(g, nach_v)
                betrag_teil = gewollt * (_betrag_reiz(nach_v, b) - _betrag_reiz(vor_v, b)) if gewollt > 0 else -(_betrag_reiz(nach_v, b) - _betrag_reiz(vor_v, b))
            elif A.G.get(g) and A.G[g]["achsen"] and not next(iter(A.G[g]["achsen"].values()))["betrag"]:
                # v338 (Lücke 179) Kerninteresse mit Stufen, Differenz der quadratischen Abstände zur Wunschstufe des Milieus,
                # Quoten statt Freistellung ein Viertel, Pflicht mit Strafen voll. Wunschstufe nach der Position der Prinzipientreuen
                from . import politiker as _PO
                a_, e_ = next(iter(A.G[g]["achsen"].items())); n_ = len(e_["opts"]) - 1
                wunsch = min(range(n_ + 1), key=lambda i: abs(e_["opts"][i][1] - _PO._gruppen_pos(m, "prinz", a_)))
                i_n = e_["start"]; i_v = max(0, min(n_, i_n - getattr(s, "_d", 0)))
                reiz += 15 * ((i_v - wunsch) ** 2 - (i_n - wunsch) ** 2) / max(1, n_) ** 2
            else:
                reiz += 15 * (1 if s.erledigt.get(g, 0) == gewollt else -1)
        if reiz > 0: reiz *= GESETZ_FREUDE
        if betrag_teil > 0: betrag_teil *= 2 * GESETZ_FREUDE   # 256 der Betrag ist in _betrag_reiz schon halbiert
        # v338 (Lücke 242) der Teil aus dem Betrag ist in _betrag_reiz schon halb so stark, er wird nicht noch einmal halbiert
        reiz += betrag_teil
        if reiz < -0.05:
            s.letzter_aerger = getattr(s, "letzter_aerger", {}); s.letzter_aerger[m] = (g, getattr(s, "_d", 1))
        if abs(reiz) > 0.05: s.reize.append([m, reiz, "regierung", 0.0, None, "beschluss"])   # v337 Herkunft für Proteste
        if reiz < 0: s.__dict__.setdefault("_beschluss_aerger", {})[m] = -reiz   # v338 (Lücke 43) für die Enttäuschung

# ---- Erwartete Koalition bei der Wahlentscheidung (Idee von Pascal, Ausgestaltung Entscheidung offen, Werte S, 6. Dezember 2026) ----
# Doc (Teilung pragmatisch bis kompromisslos): Prinzipientreue bestrafen Koalitionen mit Gegnern, Kompromisslose lehnen sie ab. Der
# Wähler rechnet das schon vor der Wahl ein. Loswerden will eine Gruppe den Kandidaten, zu dessen Partei ihr Verhältnis schlechter
# ist. Für jede Partei schätzt sie aus öffentlich Bekanntem, wie wahrscheinlich die in eine Regierung dieses Kandidaten geht, und
# zieht das vom Nutzen ab, Prinzipientreue halb, Kompromisslose ganz, Pragmatische gar nicht. Gerechnet wird zu den Terminen der
# öffentlichen Umfragen.
KOAL_ERW = 0.6          # Abzug im Nutzen bei sicherer Koalition mit dem Kandidaten des anderen Lagers, für Kompromisslose (S)
KOAL_ERW_ANT = {"prag": 0.0, "prinz": 0.5, "kompr": 1.0}
KOAL_ERW_SKALA = 15.0   # Punkte der öffentlichen Summe je Schritt der Wahrscheinlichkeit (S)
# Wer bis 2015 unter welchem Lager regiert hat (öffentlich, S aus der Geschichte): unter dem Likud Arbeitspartei (2009), Hatnua und
# Yesh Atid (2013), dazu die rechten und religiösen Partner. Unter der Arbeitspartei (1992, 1999) Meretz, Shas und UTJ. Meretz nie unter dem Likud
KOAL_GESCHICHTE_2015 = {("ZU", "Likud"), ("YA", "Likud"), ("Shas", "Likud"), ("UTJ", "Likud"), ("JH", "Likud"), ("YB", "Likud"),
                        ("Meretz", "ZU"), ("Shas", "ZU"), ("UTJ", "ZU")}

def koalition_wahrscheinlich(s, f, k):
    """Öffentliche Schätzung, dass Fraktion f in eine Regierung des Kandidaten k geht. Regierungswille (Parteityp, Typ des Chefs,
    Lager, Anklage), Beziehungswert und Groll wie in der Koalitionssumme, ohne verdeckten Wert, dazu die Geschichte (+20 wer gerade
    unter ihm regiert, +10 wer es früher tat)."""
    if f == k: return 1.0
    if f not in _V.F or k not in _V.F: return 0.0
    p = _V.HAUPT[f]; typ = _V.CH[f]["typ"]
    x = {"Klientel": 20, "Brücke": 20, "Programm": 0, "Personen": 0, "Protest": -20}[_V.TYP[p]]
    x += {"Karrierist": 10, "Strippenzieher": 5, "Loyalist": 0, "Egoist": 0, "Überzeugter": -5, "Volkstribun": -10}[typ]
    andere = [c for c in _V.KANDIDAT if c != k]
    fremd = (not _V.LAGER.get((f, k), False)) or f in andere or any(_V.BW.get((f, c), 0) > _V.BW.get((f, k), 0) for c in andere)
    x += -10 if fremd else 10
    if f in andere: x -= 30   # 263 wer selbst Ministerpräsident werden will, geht selten unter den Gegner (wie bei einer verletzten roten Linie, S). Vorher galt der Likud zu 45 % als Partner der Linken
    if fremd and _V.angeklagt(k):
        if _V.rote_linie_anklage(f, k, fremd): return 0.0   # Frage DN, Standard aus
        x -= _V.ANKLAGE_ABZUG
    x += (_V.BW.get((f, k), 0) - _V.BWMITTE) / 5 - _V.groll(f, k) / 4
    koal = tuple(s.regierung.get("koalition") or ())
    if koal and koal[0] == k and f in koal: x += 20
    elif (f, k) in s.koal_geschichte: x += 10
    return 1.0 / (1.0 + np.exp(-x / KOAL_ERW_SKALA))

def koalitionserwartung(s):
    G_, Pn = len(W.GRUPPEN), len(W.PARTEIEN)
    if "koal_erw" in W._os_aus() or len(_V.KANDIDAT) < 2: return np.zeros((G_, Pn))
    if not hasattr(s, "koal_geschichte"): s.koal_geschichte = set(KOAL_GESCHICHTE_2015)
    koal = tuple(s.regierung.get("koalition") or ())
    for f in koal[1:]: s.koal_geschichte.add((f, koal[0]))
    ut = getattr(s, "umfrage_termine", None) or []
    marke = (ut[-1][0] if ut else None, Pn, tuple(sorted(_V.KANDIDAT)))
    alt = getattr(s, "koal_erw_stand", None)
    if alt is not None and alt[0] == marke and alt[1].shape == (G_, Pn): return alt[1]
    rel = np.asarray(W.V["rel"]); kand = list(_V.KANDIDAT)
    jk = {k: W.PARTEIEN.index(_V.HAUPT[k]) for k in kand if _V.HAUPT.get(k) in W.PARTEIEN}
    Z = np.zeros((G_, Pn))
    if len(jk) == 2 and rel.shape == (G_, Pn):
        q = {k: {} for k in kand}
        for k in kand:
            for f in _V.F:
                w_ = koalition_wahrscheinlich(s, f, k)
                for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f, f)]): q[k][p] = w_
        for g, (m, a) in enumerate(W.GRUPPEN):
            fa = KOAL_ERW_ANT[a]
            if fa == 0: continue
            r0, r1 = rel[g, jk[kand[0]]], rel[g, jk[kand[1]]]
            if r0 == r1: continue                     # kein Lager, kein Abzug
            weg = kand[0] if r0 < r1 else kand[1]     # den will die Gruppe loswerden
            staerke = 1.0 + (min(100.0, s.empoerung.get(m, 0.0)) / 100.0 if (koal and koal[0] == weg) else 0.0)
            for j, p in enumerate(W.PARTEIEN): Z[g, j] = -KOAL_ERW * fa * staerke * q[weg].get(p, 0.0)
    s.koal_erw_stand = (marke, Z)
    return Z

# ---- Koalitionsgerichtetes Wählen (Folgeauftrag zu v24, Punkt F, neuer Mechanismus, Entscheidung offen, Standard aus, an mit
# KT_AN=koalitionswahl, Werte S) ----
# Quellen. Bargsted und Kedar 2009 (AJPS 53, 307 bis 323, Wahl 2006): Wer seine Partei für unwahrscheinlich in der Koalition hält,
# wählt oft das kleinere Übel unter den Parteien, die als Partner in Frage kommen, nachgewiesen für die Parteien, die die Koalition
# bestimmen (Arbeitspartei, Likud), nicht für Meretz, Shas, Yisrael Beiteinu und Mafdal. Harsgor, Itzkovitch-Malka und Tuttnauer
# 2023 (EPSR 15, 96 bis 115, Panel 2019 bis 2020): wer der zuletzt gewählten Partei 0 bis 2 von 10 für den Eintritt in die nächste
# Koalition gibt, wechselt mit 47 bis 58 %, bei 10 von 10 mit etwa 13 %. Ein offenes Rennen der Bewerber um das Amt verstärkt das.
# Mechanismus. Jede Gruppe will den Kandidaten, zu dessen Partei ihr Verhältnis besser ist (Gegenstück zu koalitionserwartung).
# Für jede Partei aus dessen Lager schätzt sie öffentlich (koalition_wahrscheinlich), ob die in seine Regierung geht. Fehlt die
# Aussicht, sinkt ihr Nutzen um KOAL_WAHL mal (1 minus Aussicht) mal Knappheit des Rennens um das Amt (AMT_KNAPP). Wohin die Wähler
# gehen, folgt ihrem eigenen Nutzen, es gibt kein Ziel. Parteien außerhalb des Lagers des Kandidaten bleiben unberührt (sonst
# verlören die arabischen Listen bei allen, die einen Kandidaten der Mitte wollen). Pragmatische ganz, Prinzipientreue halb,
# Kompromisslose gar nicht (sie wählen nach Überzeugung, Teilung im Doc).
KOAL_WAHL_AN = "koalitionswahl" in (os.environ.get("KT_AN") or "").split(",")
KOAL_WAHL = float(os.environ.get("KT_KOAL_WAHL", "0.3"))   # (S) Abzug im Nutzen ohne jede Aussicht bei offenem Rennen, Pragmatische
KOAL_WAHL_ANT = {"prag": 1.0, "prinz": 0.5, "kompr": 0.0}   # (S)

def koalitionswahl(s):
    G_, Pn = len(W.GRUPPEN), len(W.PARTEIEN)
    if not KOAL_WAHL_AN or len(_V.KANDIDAT) < 2: return np.zeros((G_, Pn))
    # Nachtrag nach v225, nur in den letzten 16 Wochen vor der Knessetwahl (ab dem Ereignis Listen), vorher verschob der Mechanismus
    # schon die Umfragen zwischen den Wahlen und damit die Neuwahlanreize. Schalter KT_AUS=koalitionswahl_16 (dann jede Woche)
    t_ = s.termine.get("knesset")
    if "koalitionswahl_16" not in (os.environ.get("KT_AUS") or "").split(",") and (t_ is None or (t_ - s.datum).days > 16 * 7):
        return np.zeros((G_, Pn))
    ut = getattr(s, "umfrage_termine", None) or []
    marke = (ut[-1][0] if ut else None, Pn, tuple(sorted(_V.KANDIDAT)), round(float(W.AMT_KNAPP[0]), 3))
    alt = getattr(s, "koal_wahl_stand", None)
    if alt is not None and alt[0] == marke and alt[1].shape == (G_, Pn): return alt[1]
    if not hasattr(s, "koal_geschichte"): s.koal_geschichte = set(KOAL_GESCHICHTE_2015)
    rel = np.asarray(W.V["rel"]); kand = list(_V.KANDIDAT)
    jk = {k: W.PARTEIEN.index(_V.HAUPT[k]) for k in kand if _V.HAUPT.get(k) in W.PARTEIEN}
    Z = np.zeros((G_, Pn))
    if len(jk) == 2 and rel.shape == (G_, Pn):
        straf = {}
        for k in kand:
            straf[k] = np.zeros(Pn)
            for f in _V.F:
                if f != k and not _V.LAGER.get((f, k), False): continue
                x = 1.0 - koalition_wahrscheinlich(s, f, k)
                for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f, f)]):
                    if p in W.PARTEIEN: straf[k][W.PARTEIEN.index(p)] = x
        st_ = KOAL_WAHL * float(W.AMT_KNAPP[0])
        for g, (m, a) in enumerate(W.GRUPPEN):
            fa = KOAL_WAHL_ANT[a]
            if fa == 0: continue
            r0, r1 = rel[g, jk[kand[0]]], rel[g, jk[kand[1]]]
            if r0 == r1: continue
            will = kand[0] if r0 > r1 else kand[1]
            Z[g] = -st_ * fa * straf[will]
    s.koal_wahl_stand = (marke, Z)
    return Z

LAUNE_WAHL = 0.015   # (S) Nutzen je Punkt Laune bei der Partei des Regierungschefs, geeicht an den Kosten des Regierens

def laune(s):
    """Laune je Gruppe (Milieu, Anteil) mit Abklingen nach Anteil, aus den Reizen mit ihrem Alter."""
    L = {}
    for (m, a) in W.GRUPPEN: L[(m, a)] = 0.0
    for r in s.reize:
        m, wert, gegen, alter = r[0], r[1], r[2], r[3] if len(r) > 3 else 0.0
        if gegen != "regierung": continue          # Reize für eine einzelne Partei laufen über partei_laune
        haltung = len(r) > 5 and r[5] == "beschluss"
        for a in ANT:
            x = wert * 0.5 ** (alter / (r[4] if len(r) > 4 and r[4] else HALBWERT[a]))
            L[(m, a)] += x * (FREUDE[a] if x > 0 else AERGER[a]) * (HALTUNG_F[a] if haltung else 1.0)   # v338 (Lücke 22)
    from . import land as LD
    og = LD.obergrenze_abzug(s)   # v338 (Lücke 76)
    for (m, a) in L: L[(m, a)] += (LD.ergebnis(s, m) + og) * ERGEBNIS_F[a]   # Teil Ergebnis (Lebenslagen gegen Bezugswert), v338 nach Anteil
    dw = dauerwirkung(s)
    for (m, a) in L:   # v338 (Lücke 17) Dauerwirkung, nur die Änderung seit dem Start, zählt als Haltung
        x = dw.get(m, 0.0); L[(m, a)] += x * (FREUDE[a] if x > 0 else AERGER[a]) * HALTUNG_F[a]
    return L

# ---- v338 (Lücke 17) Dauerwirkung geltender Gesetze (Doc Wirkungen je Gesetz, Dauerwirkung) ----
_SZ, _SP, _TR, _NR, _UO, _RU, _AR, _DR = ("Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse",
                                          "Ultraorthodoxe", "Russischsprachige", "Arabische Bürger", "Drusen")
DAUER = {   # Gesetz -> Option -> (freut, ärgert, direkt getroffen)
    "Ausnahmezustand": {"jährlich verlängert": ((), (_SZ, _AR), (_AR,)), "ausgeweitet": ((_NR, _RU, _TR), (_SZ, _AR, _DR), (_AR,)),
                        "aufgehoben": ((_SZ, _AR), (_NR, _RU), ())},
    "Staatliche Aufsicht über öffentliche Medien": {"ja": ((_NR, _TR, _SP), (_SZ, _AR), ())},
    "Militärzensur": {"ja": ((_SP, _TR, _NR, _RU), (_SZ,), ()), "nein": ((_SZ,), (_SP, _TR, _NR, _RU), ())},
    "Befugnisse von Polizei und Sicherheitsdienst": {"ohne Erlaubnis und Demonstrationsverbote": ((_RU, _TR, _SP), (_SZ, _AR, _UO), (_AR, _UO)),
                                                     "nur mit Gerichtsbeschluss": ((_SZ, _AR), (_RU, _TR), ())},
    "Beitritt zum Atomwaffensperrvertrag": {"ja": ((_AR,), (_NR, _RU, _TR, _SP), ())},
    "Religiöse Gerichte": {"nur Ehe und Scheidung": ((_UO, _NR), (_SZ,), ()),
                           "Wahlfreiheit zwischen religiösem und staatlichem Gericht": ((_SZ, _RU), (_UO, _NR), ()),
                           "Trennung von Religion und Staat": ((_SZ, _RU), (_UO, _NR, _DR), ()),
                           "Schiedsgerichte": ((_UO, _NR), (_SZ, _RU, _SP), ()),
                           "religiöses Recht über staatlichem": ((_UO, _NR), (_SZ, _RU, _SP), ())}}
STUFE_DAUER = {"kern": 1.0, "neben": 0.5, "rand": 0.25}   # (S) Stärke nach der Stufe der Achse beim Milieu, direkt getroffen voll

def _dauer_roh():
    out = {m: 0.0 for m in W.MIL}
    for g, opts in DAUER.items():
        if g not in A.G: continue
        a, e = next(iter(A.G[g]["achsen"].items()))
        name = e["opts"][e["start"]][0]
        if name not in opts: continue
        freut, aerg, direkt = opts[name]
        for m in freut: out[m] += 1.5 * STUFE_DAUER[_stufe(m, a)]
        for m in aerg: out[m] -= 3.0 * (1.0 if m in direkt else STUFE_DAUER[_stufe(m, a)])
    return out

def dauerwirkung(s):
    """Ärger höchstens 3, Freude höchstens 1,5. Gezählt wird nur die Änderung gegen den Start (Doc Laune bei der Wahl Zeile Start)."""
    roh = _dauer_roh()
    if getattr(s, "dauer0", None) is None: s.dauer0 = dict(roh)
    return {m: roh[m] - s.dauer0.get(m, 0.0) for m in roh}

_GV = {}
def _gruppen_von(m):
    """Nummern der Gruppen eines Milieus (Laufzeit)."""
    k = (m, len(W.GRUPPEN))
    if k not in _GV: _GV[k] = np.array([g for g, (mm, a) in enumerate(W.GRUPPEN) if mm == m], dtype=int)
    return _GV[k]

ABLOESE_SD = 6.0   # (S) Sitze, um die sich die Lage bis zur Wahl noch ändern kann
STRATEGISCH = float(__import__("os").environ.get("KT_STRATEGISCH", "1.0"))
def abloesbar(s):
    """Chance, dass die Regierungsparteien bei einer Wahl unter 61 Sitze fallen, nach der letzten Umfrage."""
    from .themen import _koal_parteien
    ps = getattr(s, "umfrage_partei_sitze", None) or getattr(s, "sitze_parteien", None) or {}; k = _koal_parteien(s)
    if not ps or not k: return 0.5
    import math
    return 0.5 * (1 + math.erf((60.5 - sum(float(ps.get(p, 0.0)) for p in k)) / (ABLOESE_SD * math.sqrt(2))))
FREMD_HAERTE = float(__import__("os").environ.get("KT_FREMD_HAERTE", "0.25"))
EIGENE_ANTEIL = "eigene_anteil" not in (__import__("os").environ.get("KT_AUS") or "").split(",")   # 304, Messschalter
def eigene_regiert(s, m):
    """Wie sehr die eigenen Leute eines Milieus an der Macht sind, 0 bis 1. Voll, wenn eine Partei mit dem Milieu als Zielmilieu mitregiert.
    304 (Eichrunde 1.2, Berichtigung zu 278) Sonst zählt, wie viele im Milieu die Regierungsparteien wählen, ab der Hälfte voll (S). Vorher galt
    eine Regierung des Likud ohne Jüdisches Heim und Tkuma für die Nationalreligiösen als Regierung der anderen, obwohl ein Viertel von ihnen
    ihn wählt, und sie wurden unter ihr sogar kompromissbereiter. Bei den arabischen Bürgern unter einer rechten Regierung bleibt es fast 0."""
    from .themen import _koal_parteien
    k = _koal_parteien(s)
    if any(m in (A.ZIEL.get(p) or ()) for p in k): return 1.0
    if not EIGENE_ANTEIL: return 0.0
    R = W.M.R
    if R is None or R["share_P"].shape[1] != len(W.PARTEIEN): return 0.0
    j = [W.PARTEIEN.index(p) for p in k if p in W.PARTEIEN]; an = W.M.D["anteile"][m]; gs = _gruppen_von(m)
    t = sum(an.get(W.GRUPPEN[g][1], 0.0) for g in gs)
    return min(1.0, 2.0 * sum(an.get(W.GRUPPEN[g][1], 0.0) * float(R["share_P"][g, j].sum()) for g in gs) / t) if t and j else 0.0
def strategisch(s, m):
    """Teil des Milieus, der eine bedrohliche Regierung der anderen loswerden will und kann, Empörung mal Aussicht auf eine Ablösung."""
    e = eigene_regiert(s, m)
    if e >= 1.0: return 0.0
    return (1.0 - e) * STRATEGISCH * min(1.0, max(0.0, (getattr(s, "empoerung", None) or {}).get(m, 0.0) / 100.0)) * abloesbar(s)
def haerte(s, m):
    """278 (Pascal, 31. Dezember 2026) Radikaler macht einen nicht der Gegner, sondern die Enttäuschung über die eigenen Leute an der Macht. Regiert
    eine Partei des Milieus mit, verhärtet Ärger voll, sonst nur zu einem Viertel (S). Ist die Regierung der anderen verhasst und ablösbar,
    dreht es sich um, wer boykottiert oder jedes Bündnis ablehnt, hält sie im Amt. Gilt für jedes Milieu. Vorbild arabische Bürger, für
    eine arabische Partei in der Regierung waren 65 % (2021) und 77 % (2026), trotz Krieg und Ben Gvir, nach der Enttäuschung über Barak
    blieben sie 2001 zu Hause. Vorher stiegen die Kompromisslosen dort bis 2026 von 15 auf 38 bis 55 %."""
    e = eigene_regiert(s, m)
    return e + (1.0 - e) * FREMD_HAERTE - (1.0 + FREMD_HAERTE) * strategisch(s, m)

def woche(s):
    for r in s.reize:
        if len(r) < 4: r.append(0.0)
        r[3] += 1 / 52
    s.reize = [r for r in s.reize if abs(r[1]) * 0.5 ** (r[3] / (r[4] if len(r) > 4 and r[4] else 2.0)) > 0.05]
    L = laune(s)
    for m in W.MIL:
        an = W.M.D["anteile"][m]; tot = sum(an[a] for a in ANT) + an.get("boykott", 0.0)   # v338 (Lücke 252) Boykott zählt mit 0
        lm = sum(an[a] * L[(m, a)] for a in ANT) / tot if tot else 0.0
        # v338 (Lücke 24) Reize nur für die Anteile (Drohung), wirken nicht auf die Regierung
        lm += sum(r[1] * 0.5 ** (r[3] / (r[4] if len(r) > 4 and r[4] else 1.0)) for r in s.reize if r[0] == m and r[2] == "anteile")
        if lm < 0: lm *= haerte(s, m)   # 278
        lm += hoffnung(s, m)   # v338 (Lücke 70)
        q = 0.004 * abs(lm) / 52                      # 0,4 % je Punkt Laune und Jahr
        reihe = ANT if lm < 0 else ANT[::-1]          # Ärger Richtung kompromisslos, Freude Richtung pragmatisch
        fluss = [an[reihe[i]] * q for i in range(2)]
        for i in range(2): an[reihe[i]] -= fluss[i]; an[reihe[i + 1]] += fluss[i]
        f = 1 - 0.5 ** (1 / (4 * 52))                 # Ruhelage, Lücke halbiert sich in 4 Jahren
        for a in ANT: an[a] += f * (s.ruhelage[m][a] - an[a])
    # Laune bei der Wahl: Partei des Regierungschefs 0,03 mal Laune, Partner ein Viertel
    koal = s.regierung.get("koalition") or ()
    Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    if koal and not s.regierung.get("uebergang"):
        # v337 (64) In den Zielmilieus eines Koalitionspartners bekommt der Partner den vollen Faktor, der Regierungschef ein Viertel
        ziel = {f: set(z for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]]) if A.TYP.get(p) == "Klientel" for z in A.ZIEL.get(p, [])) for f in koal}   # nur Klientelparteien
        for i, f in enumerate(koal):
            for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]]):
                p = {"Otzma Yehudit": "Otzma"}.get(p, p)
                if p not in W.PARTEIEN: continue
                j = W.PARTEIEN.index(p)
                for g, (m, a) in enumerate(W.GRUPPEN):
                    # Umgekehrt nur bei Freude. Den Erfolg schreiben die Wähler der Klientelpartei zu, die ihn heimgebracht hat,
                    # den Ärger über die Lage dem Regierungschef (S)
                    partner = L[(m, a)] > 0 and any(m in ziel[x] for x in koal[1:])
                    if i == 0: fak = LAUNE_WAHL * ERFOLG_PARTNER if partner else LAUNE_WAHL
                    elif L[(m, a)] > 0: fak = LAUNE_WAHL if m in ziel[f] else LAUNE_WAHL * ERFOLG_PARTNER   # 256 Erfolge gehören der ganzen Regierung
                    else: fak = LAUNE_WAHL * ERFOLG_PARTNER
                    Z[g, j] = fak * L[(m, a)]
    # Stimmung auf Sicherheit Richtung harte Linie nach Anschlägen (Strömungen und Ereignisse), klingt in einem Jahr zur Hälfte ab.
    # Wirkung wie eine Verschiebung des Idealpunkts um delta auf der Achse S, genähert über den Nutzen der Sachfragen.
    st = getattr(s, "stimmung", [])
    for r in st: r[1] += 1 / 52
    st[:] = [r for r in st if r[0] * 0.5 ** r[1] > 0.1]
    # v338 (Befund 100, Entscheidung vom 3. Dezember 2026) die Stimmung stapelt sich nicht, wie bei der Sicherheitslage zählt der
    # stärkste Reiz voll und jeder weitere ein Viertel
    _w = sorted((r[0] * 0.5 ** r[1] for r in st), reverse=True)
    delta = (_w[0] + 0.25 * sum(_w[1:])) if _w else 0.0
    # v338 (Befund 100, Entscheidung vom 4. Dezember 2026) eigene Stimmung der arabischen Bürger aus ihren eigenen Auslösern,
    # Richtung Verhandlungslösung, dieselben Regeln
    st_a = s.__dict__.setdefault("stimmung_arab", [])
    for r in st_a: r[1] += 1 / 52
    st_a[:] = [r for r in st_a if r[0] * 0.5 ** r[1] > 0.1]
    _wa = sorted((r[0] * 0.5 ** r[1] for r in st_a), reverse=True)
    delta_a = (_wa[0] + 0.25 * sum(_wa[1:])) if _wa else 0.0
    # v337 (56) Radikalisierung statt Bonus. Die Spanne jedes Milieus auf S rückt nach rechts, der rechte Rand um die volle
    # Stimmung, der linke um ein Viertel (S). Danach rechnet das Wählermodell normal. Neu gerechnet einmal im Monat.
    if not hasattr(s, "spannen_s0"): s.spannen_s0 = {m: tuple(W.M.D["spannen"][m]["S"][:2]) for m in W.MIL}
    import os
    if "radikal" in os.environ.get("KT_AUS", ""): delta = 0.0; delta_a = 0.0
    # v338 (Lücke 27) weitere Strömungen auf allen Achsen und Polarisierung, gleiche Halbwertszeit von einem Jahr (S)
    if not hasattr(s, "spannen0"): s.spannen0 = {m: {a: tuple(W.M.D["spannen"][m][a][:2]) for a in "SNRWF"} for m in W.MIL}
    sa = getattr(s, "stroemung", {}); po = getattr(s, "polar", {})
    for lst in list(sa.values()) + list(po.values()):
        for r in lst: r[1] += 1 / 52
        lst[:] = [r for r in lst if abs(r[0]) * 0.5 ** r[1] > 0.1]
    # Strömungen stapeln sich nicht (wie die Stimmung auf Sicherheit, Entscheidung vom 3. Dezember 2026). Je Achse und Richtung
    # zählt der stärkste Reiz voll und jeder weitere ein Viertel, sonst treiben Proteste wegen der Sicherheit alle Spannen in zwei
    # Jahren um 25 Punkte nach rechts (Verlaufstest v70)
    dax = {a: stroemung_wert(sa.get(a, [])) for a in "SNRWF"}
    pax = {a: sum(r[0] * 0.5 ** r[1] for r in po.get(a, [])) for a in "SNRWF"}
    sig = (round(delta), round(delta_a), tuple(round(dax[a]) for a in "SNRWF"), tuple(round(pax[a]) for a in "SNRWF"))
    fluegel_verschieben(s, delta, dax)   # Flügel verschieben sich mit den Stimmungen (Punkt 5)
    if s.datum.day <= 7 and sig != getattr(s, "stroemung_gerechnet", None):
        for a in "SNRWF":
            mitte_alle = sum((s.spannen0[m][a][0] + s.spannen0[m][a][1]) / 2 for m in W.MIL) / len(W.MIL)
            for m in W.MIL:
                lo, hi = s.spannen0[m][a]; alt = W.M.D["spannen"][m][a]
                d = dax[a] + pax[a] * (1 if (lo + hi) / 2 >= mitte_alle else -1)   # Lager rücken auseinander
                if a == "S" and m == "Arabische Bürger": lo2, hi2 = lo - delta_a + d, hi - 0.25 * delta_a + d   # v338 (Befund 100)
                elif a == "S": lo2, hi2 = lo + 0.25 * delta + d, hi + delta + d   # v337 (56) Radikalisierung auf S
                else: lo2, hi2 = lo + d, hi + d
                W.M.D["spannen"][m][a] = [max(-100.0, min(100.0, lo2)), max(-100.0, min(100.0, hi2))] + list(alt[2:])
        s.spannen_s0 = {m: s.spannen0[m]["S"] for m in W.MIL}
        W.setze_listen(getattr(s, "listen", None) or W._START_LISTEN); s.stroemung_gerechnet = sig; s.delta_gerechnet = delta
    # Reize für eine einzelne Partei (Sammlung beim Eintritt in eine Einheitsregierung, v328), Faktor wie beim Regierungschef
    for r in s.reize:
        if r[2] in ("regierung", "anteile"): continue
        f = r[2]; wert = r[1] * 0.5 ** (r[3] / (r[4] if len(r) > 4 and r[4] else 1.0))
        for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f, f)]):
            if p not in W.PARTEIEN: continue
            j = W.PARTEIEN.index(p)
            Z[_gruppen_von(r[0]), j] += LAUNE_WAHL * wert   # Laufzeit: alle Gruppen des Milieus auf einmal (gleiches Ergebnis)
    Z = Z + koalitionsaerger(s)                                # v338 (Lücke 88) Ärger über Koalitionspartner
    Z = Z + gespraech_aerger(s)                                # Ärger über ernsthafte Gespräche (Folgeauftrag zu v9, Punkt 4)
    Z = Z + ressort_haftung(s)                                 # Haftung für das Ressort (Punkt 7)
    Z = Z + koalitionserwartung(s)                             # erwartete Koalition bei der Wahlentscheidung (Entscheidung offen)
    if KOAL_WAHL_AN: Z = Z + koalitionswahl(s)                 # Punkt F, koalitionsgerichtetes Wählen (Standard aus)
    from . import themen as TH
    Z = Z + TH.nutzen(s)                                       # aktuelle Themen
    Z = Z + regionales_personal(s)                             # v338 (Abweichung 66)
    # v338 (Abweichung 71) Kandidat wirkt bei Erstwählern anderthalbfach, nach ihrem Anteil seit der letzten Wahl
    es = getattr(s, "erst_seit_wahl", {}) or {}
    if es and W.V.get("cand_p") is not None and np.shape(W.V["cand_p"]) == Z.shape:
        for g, (m, a) in enumerate(W.GRUPPEN): Z[g] += 0.5 * min(1.0, es.get(m, 0.0)) * np.asarray(W.V["cand_p"])[g]
    W.ZUSATZ = Z

def regionales_personal(s):
    """v338 (Abweichung 66, Doc Kandidaten aus dem Milieu, Regionales Personal) Bürgermeister, Vize, Vorsitz des Regionalrats und
    unterlegene Spitzenkandidaten der letzten Kommunalwahl bringen ihrer Partei bei der nationalen Wahl in ihrer Heimatregion einen
    Bonus bei Wählern ihres Milieus. Er rechnet wie der lokale Kandidat, Bürgermeister mal 0,5 mit Bekanntheit 100 und Beliebtheit
    plus 10, die anderen mal 0,25 mit ihren Werten, gerechnet ab Beliebtheit 30. Ü, das Modell rechnet je Milieu landesweit, der
    Bonus zählt deshalb mit dem Anteil der Heimatregion an den Wahlberechtigten des Milieus."""
    import numpy as np
    Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    from . import politiker as PO
    reg = W.M.D["regionen"]
    mil_tot = {m: sum(R["wb"] * R["anteile"].get(m, 0) for R in reg.values()) or 1 for m in W.MIL}
    for q in PO.aktive(s):
        rolle = q.get("amt") if q.get("amt") in ("Bürgermeister", "Vize-Bürgermeister", "Vorsitz Regionalrat") else ("kandidat" if q.get("kommunal_kandidat") else None)
        if not rolle or q.get("partei") not in W.PARTEIEN or q.get("heimat") not in reg or q["milieu"] not in W.MIL: continue
        if rolle == "Bürgermeister": gew, bek, bel = 0.5, 100, min(100, (W._WN.beliebtheit(q, q["milieu"]) if W._WN.AN else q["bel"]) + 10)
        else: gew, bek, bel = 0.25, q["bek"], W._WN.beliebtheit(q, q["milieu"]) if W._WN.AN else q["bel"]
        m = q["milieu"]; anteil_r = reg[q["heimat"]]["wb"] * reg[q["heimat"]]["anteile"].get(m, 0) / mil_tot[m]
        wert = gew * W.P["eta"] * (bel - 30) / 50 * bek / 100 * anteil_r
        j = W.PARTEIEN.index(q["partei"])
        for g, (mm, a) in enumerate(W.GRUPPEN):
            if mm == m: Z[g, j] += W.P["cw_" + a] * wert
    return Z


# ---- Flügel verschieben sich (von Pascal gewünscht, Folgeauftrag zu v7, Punkt 5, Ausgestaltung Entscheidung offen, Werte S) ----
# Muster und Tempo wie bei den Anteilen pragmatisch bis kompromisslos (Doc Laune und Tempo). Jede Woche wechselt der Bruchteil 0,4 %
# je Punkt und Jahr vom verlierenden zum gewinnenden Flügel, die Anteile laufen zur Ruhelage zurück (Lücke halbiert sich in 4 Jahren),
# die Ruhelage folgt den Erstwählern (2,5 % je Jahr). Die Punkte kommen aus den Stimmungen je Achse, die es schon gibt (Stimmung auf
# Sicherheit nach Anschlägen und Krieg, Strömungen auf allen Achsen, etwa Richtung Verhandlungslösung nach einem Friedensprozess),
# dazu drücken schlechte Lebenslagen (Wohnen, Inflation, Arbeitslosigkeit, Armut) auf der Achse Wirtschaft Richtung Sozialstaat.
# Ein Flügel gewinnt, wenn er auf der Achse in der Richtung der Stimmung liegt: Punkte = Summe über die Achsen aus Gewicht der Achse
# im Milieu mal Stimmung mal Lage des Flügels (Mitte seines Teils der Spanne gegen die Mitte der Spanne, −1 bis 1). Für alle Milieus
# mit mehreren Flügeln gleich gerechnet, kein Flügel ist einzeln eingetragen
LEBEN_W = 5.0   # (S) Punkte Stimmung Richtung Sozialstaat je voller Stufe Druck einer Lebenslage, wie die Strömung nach einer Krise
_BEREICH_FLUSS = "fluegel_bereich_fluss" not in os.environ.get("KT_AUS", "").split(",")   # 269
def fluegel_verschieben(s, delta, dax):
    if "fluegel_fluss" in W._os_aus(): return
    D = W.M.D
    if not hasattr(s, "fl_ruhe"): s.fl_ruhe = {m: [f["anteil"] for f in D["fluegel"][m]] for m in W.MIL}; s.fl_stand = {m: list(v) for m, v in s.fl_ruhe.items()}
    from . import land as LD
    neu = False
    for m in W.MIL:
        FL = D["fluegel"][m]
        if len(FL) < 2: continue
        try: dr = LD.druck_milieu(s, m); leben = sum(dr.get(k, 0.0) for k in ("wohnen", "inflation", "arbeitslos", "armut"))
        except Exception: leben = 0.0
        stimmung = {a: dax.get(a, 0.0) for a in "SNRWF"}; stimmung["S"] += delta; stimmung["W"] -= LEBEN_W * leben
        z = []
        for fl in FL:
            x = 0.0
            for a in "SNRWF":
                lo, hi = s.spannen0[m][a] if hasattr(s, "spannen0") else D["spannen"][m][a][:2]
                t0, t1 = fl.get("teil", {}).get(a, (0.0, 1.0))
                lage = (t0 + t1) - 1.0   # Mitte des Teils gegen Mitte der Spanne, −1 bis 1
                # 269 (Nachtrag 4, Punkt A c). Eine Regel für alle Flügel, auch für Flügel in Punkten der Achse (173, 266, 269), Lage
                # ihres Bereichs gegen die Mitte der Spanne, auf −1 bis 1 begrenzt. Vorher hatten sie Lage 0 und wuchsen nie.
                # Schalter KT_AUS=fluegel_bereich_fluss
                if a in fl.get("bereich", {}) and _BEREICH_FLUSS and hi > lo:
                    b0, b1 = fl["bereich"][a]; lage = max(-1.0, min(1.0, ((b0 + b1) / 2 - (lo + hi) / 2) / ((hi - lo) / 2)))
                x += D["gewichte"][m][a] / 100 * stimmung[a] * lage
            z.append(x)
        for i in range(len(FL)):
            for j in range(i + 1, len(FL)):
                d = z[i] - z[j]; gew, verl = (i, j) if d > 0 else (j, i)
                fluss = FL[verl]["anteil"] * 0.004 * abs(d) / 52
                FL[verl]["anteil"] -= fluss; FL[gew]["anteil"] += fluss
        f = 1 - 0.5 ** (1 / (4 * 52))
        for i, fl in enumerate(FL): fl["anteil"] += f * (s.fl_ruhe[m][i] - fl["anteil"])
        if max(abs(fl["anteil"] - s.fl_stand[m][i]) for i, fl in enumerate(FL)) >= 0.005:
            s.fl_stand[m] = [fl["anteil"] for fl in FL]; neu = True
    if neu: W.setze_listen(getattr(s, "listen", None) or W._START_LISTEN)

# ---- Haftung für das Ressort (von Pascal entschieden, Folgeauftrag zu v7, Punkt 7, Werte S) ----
# Die Partei, die das zuständige Ressort führt, haftet bei den Wählern für eine schlechte Kennzahl in ihrem Bereich. Zuständig sind die
# Ressorts der Gesetze, mit denen sich die Kennzahl verbessern lässt (land.VERBESSERT), zu gleichen Teilen je Gesetz. Größe: 15 Punkte
# Ärger bei vollem Druck der Kennzahl im Milieu (land.druck_milieu, 0 bis 1) mal Gewicht der Kennzahl im Milieu (land.KZ_GEWICHT),
# bei der Wahl mal Nutzen je Punkt Laune wie bei der Partei des Regierungschefs. Ein Ressort ohne Halter führt der Regierungschef
HAFT_PUNKTE = 15.0   # (S)
def ressort_druck(s):
    """Druck schlechter Kennzahlen je Ressort und Milieu (0 bis etwa 1 je Kennzahl, mal Gewicht der Kennzahl im Milieu, mal Anteil
    des Ressorts an den Gesetzen, mit denen sich die Kennzahl verbessern lässt). Rückgabe {(Ressort, Milieu, Kennzahl): Wert}."""
    from . import land as LD
    out = {}
    for m in W.MIL:
        try: d = LD.druck_milieu(s, m)
        except Exception: continue
        for k, x in d.items():
            gew = LD.KZ_GEWICHT.get(k, {}).get(m, 0.0)
            if gew <= 0: continue
            ress = [A.G[g]["ressort"] for g, _ in LD.VERBESSERT.get(k, []) if g in A.G]
            for r in ress: out[(r, m, k)] = out.get((r, m, k), 0.0) + x * gew / len(ress)
    return out

def ressort_haftung(s):
    """Entscheidung von Pascal vom 6. Dezember 2026 (zu Bericht v8): gehaftet wird nur für die Verschlechterung seit Amtsantritt. Der
    Stand der Kennzahl an dem Tag, an dem die Fraktion das Ressort übernimmt, ist ihr Bezugswert (KT_AUS=haft_stand: ohne Bezugswert)."""
    Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    koal = tuple(s.regierung.get("koalition") or ())
    if "haftung" in W._os_aus() or not koal or s.regierung.get("uebergang"): return Z
    halter = s.regierung.get("ressorts") or {}
    basis = s.__dict__.setdefault("haft_basis", {}); log = {}
    for (r, m, k), x in ressort_druck(s).items():
        f = halter.get(r) or koal[0]
        b = basis.get((r, m, k))
        if b is None or b[0] != f: b = basis[(r, m, k)] = (f, x)
        d = x if "haft_stand" in W._os_aus() else max(0.0, x - b[1])
        if d <= 0: continue
        gi = _gruppen_von(m)
        for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)]):
            if p in W.PARTEIEN:
                Z[gi, W.PARTEIEN.index(p)] -= LAUNE_WAHL * HAFT_PUNKTE * d; log[(p, k)] = log.get((p, k), 0.0) + HAFT_PUNKTE * d
    s.haftung_stand = {f"{p}|{k}": round(v, 2) for (p, k), v in log.items()}
    if VERSPRECHEN_AN: Z = Z + versprechen_haftung(s, koal)
    return Z

# Frage EE (Folgeauftrag zu v26, Punkt 2 c, neuer Mechanismus, Standard aus, an mit KT_AN=versprechen_haftung, Stärke KT_VERS_PUNKTE,
# Wert S, geeicht nach dem Doc an Kulanu 2019). Eine Partei in der Regierung haftet für eine Kennzahl, die sie zu ihrem Versprechen
# gemacht hat, wie der Halter des ganzen Ressorts. Versprechen heißt, eines ihrer Prioritätsgesetze verbessert die Kennzahl. Gezählt
# wird nur die Verschlechterung seit dem Eintritt in die Regierung (wie bei der Haftung für das Ressort). Vorbild Kahlon, Finanzminister
# mit dem Versprechen, die Wohnkosten zu senken, Kulanu fiel von 7,5 auf 3,5 %, in den Entwicklungsstädten von 7,6 auf 4,2 %
VERSPRECHEN_AN = "versprechen_haftung" in (os.environ.get("KT_AN") or "").split(",")
VERS_PUNKTE = float(os.environ.get("KT_VERS_PUNKTE", "60"))   # (S)
def versprechen_haftung(s, koal):
    from . import land as LD
    Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    basis = s.__dict__.setdefault("vers_basis", {}); log = {}
    dk = {}
    for m in W.MIL:
        try: d = LD.druck_milieu(s, m)
        except Exception: continue
        for k, x in d.items():
            gew = LD.KZ_GEWICHT.get(k, {}).get(m, 0.0)
            if gew > 0: dk[(m, k)] = x * gew
    for f in koal:
        for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)]):
            if p not in W.PARTEIEN: continue
            try: prio = set(A.prioritaeten(p))
            except Exception: continue
            ks = {k for k, gs in LD.VERBESSERT.items() if any(g in prio for g, _ in gs)}
            for (m, k), x in dk.items():
                if k not in ks: continue
                b = basis.get((p, m, k))
                if b is None or b[0] != f: b = basis[(p, m, k)] = (f, x)
                d = max(0.0, x - b[1])
                if d <= 0: continue
                Z[_gruppen_von(m), W.PARTEIEN.index(p)] -= LAUNE_WAHL * VERS_PUNKTE * d; log[(p, k)] = log.get((p, k), 0.0) + VERS_PUNKTE * d
    # wer die Regierung verlässt, beginnt beim nächsten Eintritt neu
    for key in [k_ for k_, v in basis.items() if v[0] not in koal]: basis.pop(key, None)
    s.versprechen_stand = {f"{p}|{k}": round(v, 2) for (p, k), v in log.items()}
    return Z

# ---- Bindung mit Bedingung (Folgeauftrag zu v7, Punkt 3, von Pascal gewünscht, Werte S, Entscheidung offen) ----
# Doc (Pragmatisch, prinzipientreu und kompromisslos): Pragmatische nehmen Zugeständnisse hin, Prinzipientreue bestrafen Koalitionen mit
# Gegnern und Zugeständnisse bei Kernthemen, Kompromisslose lehnen beides grundsätzlich ab. Bei einem Zugeständnis auf einer Kernachse
# des Milieus oder beim Eintritt in eine Regierung des anderen Lagers sinkt die Bindung an diese Partei sofort um den Anteil unten
# (mal Stärke 0 bis 1). Die Obergrenzen 50, 80, 100 bleiben. Gilt für alle Parteien und Milieus
BRUCH = {"prag": 0.05, "prinz": 0.25, "kompr": 0.5}   # (S)
_BRUCH_WL = "bruch_waehlerlager" not in (os.environ.get("KT_AUS") or "").split(",")   # EC, Entscheidung von Pascal im Folgeauftrag zu v26, IM STANDARD
def bindung_bruch(s, partei, m, staerke=1.0, grund=""):
    if "bruch" in W._os_aus() or staerke <= 0 or (m, partei) not in W.PAARE: return
    w = W.fl_werte(m, partei)
    if w.max() <= 0: return
    f = np.array([1.0 - BRUCH[a] * min(1.0, staerke) for a in W.ANT])[:, None]
    W.fl_setzen(m, partei, w * f)
    s.__dict__.setdefault("bruch_log", []).append((s.datum.isoformat(), partei, m, round(float(min(1.0, staerke)), 2), grund))

def bruch_regierung(s, combo, tolerierer=(), nur=None):
    """Eintritt in eine Regierung des anderen Lagers. Anderes Lager heißt, die Mehrheit der Sitze der übrigen Partner gehört nicht zum
    Lager der Fraktion (Lager wie in der Verhandlung, regierung._V.LAGER). Tolerierer zählen halb."""
    alle = [(f, 1.0) for f in combo] + [(f, 0.5) for f in tolerierer]
    for f, wf in alle:
        if f not in _V.F or (nur is not None and f != nur): continue
        rest = [q for q, _ in alle if q != f and q in _V.F]
        tot = sum(_V.SITZE.get(q, 0) for q in rest)
        if tot <= 0: continue
        # Frage EC (Folgeauftrag 2 zu v25, Punkt 1, Vorschlag, Standard aus, an mit KT_AN=bruch_waehlerlager). Für den Bruch der
        # Bindung zählt das Lager, wie es die Wähler sehen (Verhältnis der Wählerschaften mindestens 0, wie vor 207), nicht das
        # politische Lager der Verhandlung. Gemessen, mit 207 bricht die Bindung des Likud je 36 Läufe 61 mal, ohne 207 3 mal
        if _BRUCH_WL: fremd = sum(_V.SITZE.get(q, 0) for q in rest if not (A.lagerwert(f, q) >= 0)) / tot
        else: fremd = sum(_V.SITZE.get(q, 0) for q in rest if not _V.LAGER.get((f, q), False)) / tot
        if fremd <= 0.5: continue
        for x in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)]):
            for m in W.MIL:
                bindung_bruch(s, x, m, wf, "Regierung des anderen Lagers")

def bruch_gesetz(s, parteien, g, d, grund):
    """Zugeständnis bei einem Gesetz. Trifft die Bindung jedes Milieus, für das die Achse des Gesetzes eine Kernachse ist und das die
    andere Richtung will."""
    if not d or g not in A.G: return
    from . import themen as TH
    ax = next(iter(A.G[g]["achsen"]), None)
    for m in W.MIL:
        if (_stufe(m, ax) if ax else "kern") != "kern": continue
        try: hm = TH.haltung_milieu(m, g)
        except Exception: hm = 0
        if hm != -d: continue
        for x in parteien:
            if x: bindung_bruch(s, x, m, 1.0, grund)

# ---- Kosten von Gesprächen über einen Regierungseintritt und des Eintritts (Folgeauftrag zu v9, Punkt 4, Werte S) ----
# Maß ist die ganze Regierung, in die die Partei eintreten würde, mit jedem einzelnen Partner, gerechnet mit den Stufen der Abneigung
# aus dem Ärger über Koalitionen (_stufen_gegen: Identität über die Verhältnisse der Milieus, Sache über den Abstand des Partners auf
# Kern- und Nebenachsen). Wähler: wie der Ärger über Koalitionen, für ernsthafte Gespräche die Hälfte, er klingt mit einer
# Halbwertszeit von einem Jahr ab und entfällt beim Eintritt (dann gilt der volle Ärger über die Koalition, nichts zählt doppelt).
# Gruppen der Partei: Groll gegen die eigene Partei, je Partner 15 je Stufe Abneigung über der ersten (wie bei Bündnissen je Stufe
# +15, eine Abneigung unter einer Stufe zählt nicht), beim Eintritt voll, für Gespräche die Hälfte, zusammen nicht mehr als der Eintritt
GESPRAECH_ANTEIL = 0.5   # (S)
def _groll_regierung(m, partner):
    return 15.0 * sum(max(0.0, _stufen_gegen(m, q) - 1.0) for q in partner if q in _V.FRAKTIONEN and m in _V.SPAN)
def gruppen_gross(f):
    """Gruppen der Partei ab 5 % der Mitglieder. Kleinere zählen hier nicht, sonst entscheidet eine Handvoll Mitglieder aus einem
    fremden Milieu (gemessen, UTJ verließ die Regierung 2015 am ersten Tag, weil ihre Mitglieder aus dem Säkularen Zentrum, Gewicht
    unter 1 %, Groll 80 erreichten)."""
    from . import politiker as PO
    gr = PO.gruppen(f); tot = sum(w for _, _, w in gr) or 1.0
    return [(m, a, w) for m, a, w in gr if w >= 0.05 * tot]
def gespraech(s, f, partner):
    if "gespraech" in W._os_aus() or f not in _V.FRAKTIONEN: return
    from . import politiker as PO
    g = s.__dict__.setdefault("gespraeche", {})
    g[f] = {"partner": tuple(partner), "alter": 0.0}
    schon = s.__dict__.setdefault("gespraech_groll", {})
    for m, a, w in gruppen_gross(f):
        voll = _groll_regierung(m, partner); soll = GESPRAECH_ANTEIL * voll; hat = schon.get((f, m, a), 0.0)
        if soll > hat: PO.gruppen_groll_plus(s, f, m, a, soll - hat); schon[(f, m, a)] = soll
    s.__dict__.setdefault("gespraech_log", []).append((s.datum.isoformat(), f, "+".join(partner)))
def eintritt(s, f, partner):
    """Kosten des Eintritts bei den Gruppen der Partei (voll, abzüglich dessen, was die Gespräche schon gekostet haben) und bei der
    Bindung (Bindung mit Bedingung)."""
    if f not in _V.FRAKTIONEN: return
    from . import politiker as PO
    (s.__dict__.setdefault("gespraeche", {})).pop(f, None)
    if "gespraech" not in W._os_aus():
        schon = s.__dict__.setdefault("gespraech_groll", {})
        for m, a, w in gruppen_gross(f):
            voll = _groll_regierung(m, partner); hat = schon.pop((f, m, a), 0.0)
            if voll > hat: PO.gruppen_groll_plus(s, f, m, a, voll - hat)
    bruch_regierung(s, (f,) + tuple(partner), (), nur=f)
def gespraech_aerger(s):
    """Ärger der Wähler über ernsthafte Gespräche, die Hälfte des Ärgers über die Koalition, mit Abklingen."""
    Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    g = getattr(s, "gespraeche", None)
    if not g or "gespraech" in W._os_aus(): return Z
    koal = tuple(s.regierung.get("koalition") or ())
    for f in list(g):
        d = g[f]; d["alter"] += 1 / 52
        fak = GESPRAECH_ANTEIL * 0.5 ** d["alter"]
        if f in koal or f not in _V.FRAKTIONEN or fak < 0.02: del g[f]; continue
        for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]]):
            if p not in W.PARTEIEN: continue
            j = W.PARTEIEN.index(p)
            kl = 0.5 if A.TYP.get(p) == "Klientel" else 1.0
            for q in d["partner"]:
                if q not in _V.FRAKTIONEN: continue
                for m in W.MIL:
                    if m in _V.SPAN: Z[_gruppen_von(m), j] -= AERGER_STUFE * fak * kl * _stufen_gegen(m, q)
    return Z

# ---- v338 (Lücke 88) Ärger über Koalitionen, solange die Regierung steht ----
AERGER_STUFE = 0.07 * float(__import__("os").environ.get("KT_AERGER_F") or 1.0) * float(__import__("os").environ.get("KT_AERGER_WIRK") or 1.0)   # (S), 297 Messschalter KT_AERGER_F für die Eichung (FAE a), Vorschau und Wirkung gleich, KT_AERGER_WIRK nur die Wirkung (Vorschlag FAM 1) Nutzen je Stufe Abneigung, etwa 5 % des Milieus (0,1 im Nutzen kosten den Likud etwa 1,7 von 25 Punkten)
def _stufen_gegen(m, q):
    """Identität (Verhältnis zu den Milieus seiner Wähler) und Sache (außerhalb der Spanne auf Kernachse bis 1, Nebenachse bis 0,5, voll ab 50 Punkten)."""
    V = _V; zq = A.WZ.get(V.FRAKTIONEN[q][2]) or A.WZ.get(V.HAUPT[q]) or {}
    mems = V.MITGLIEDER.get(q) if V.LISTE_MAX else None
    if mems and len(mems) > 1:   # 297 (FAE b) gemeinsame Liste, das Mitglied mit dem meisten Ärger zählt, wie in der Vorschau
        return max(_stufen_von(m, A.WZ.get("M:" + p) or zq, A.POS[p]) for p in mems if p in A.POS)
    return _stufen_von(m, zq, A.POS[V.HAUPT[q]])
def _stufen_von(m, zq, pq):
    V = _V
    r = sum(zq.get(n, 0.0) * A.REL[m][n] for n in A.MIL)
    st = max(0.0, -r)
    for a, (lo, hi, lvl) in V.SPAN[m].items():
        if not lvl or a not in pq: continue
        d = max(lo - pq[a], pq[a] - hi, 0.0)
        st += lvl * min(1.0, d / 50)
    return st

def koalitionsaerger(s):
    """Jede Wählergruppe bewertet jeden Partner der Partei, die sie wählt. Der Ärger trifft die Wähler beider Partner, Tolerierung
    zählt halb, Klientelparteien halb (wie in der Verhandlung)."""
    import numpy as np, os
    Z = np.zeros((len(W.GRUPPEN), len(W.PARTEIEN)))
    if "koalitionsaerger" in os.environ.get("KT_AUS", ""): return Z
    koal = tuple(s.regierung.get("koalition") or ()); tol = tuple(s.regierung.get("tolerierer") or ())
    if not koal or s.regierung.get("uebergang"): return Z
    # 256 der Ärger über einen Partner legt sich, gerechnet ab dem Tag, an dem beide zusammen regieren
    seit = s.__dict__.setdefault("koal_seit", {}); paare = sorted({tuple(sorted((x, y))) for x in koal + tol for y in koal + tol if x != y})   # feste Reihenfolge, sonst weicht ein geladener Spielstand ab
    for x in [x for x in seit if x not in paare]: del seit[x]
    for x in paare: seit.setdefault(x, s.datum)
    alt_ = {x: 0.5 ** (round((s.datum - d).days / 28) * 28 / 365 / KOAL_HALB) if KOAL_HALB else 1.0 for x, d in seit.items()}
    key = (koal, tol, len(W.PARTEIEN), tuple(sorted(alt_.values())))
    if getattr(s, "_ka_key", None) == key and getattr(s, "_ka_z", None) is not None and s._ka_z.shape == Z.shape: return s._ka_z
    alle = [(f, 1.0) for f in koal] + [(t, 0.5) for t in tol]
    for f, wf in alle:
        if f not in _V.FRAKTIONEN: continue
        for q, wq in alle:
            if q == f or q not in _V.FRAKTIONEN: continue
            w = min(wf, wq) * alt_[tuple(sorted((f, q)))]
            for p in _V.MITGLIEDER.get(f, [_V.HAUPT[f]]):
                if p not in W.PARTEIEN: continue
                j = W.PARTEIEN.index(p)
                # v338 (Lücke 69) Klientelparteien halb, solange ihre Kerninteressen bedient werden (kein Kerninteresse verletzt)
                verletzt = any(A.ki_eigen(p, g) and s.erledigt.get(g) not in (None, A.haltung(p, g)) for g in A.KI_MIL if not A.G.get(g, {}).get("achsen"))
                kl = 0.5 if A.TYP.get(p) == "Klientel" and not verletzt else 1.0
                for g, (m, a) in enumerate(W.GRUPPEN):
                    if m in _V.SPAN: Z[g, j] -= AERGER_STUFE * w * kl * _stufen_gegen(m, q)
    s._ka_key = key; s._ka_z = Z
    return Z


# ---- v338 (Lücke 23, Doc Laune und Tempo Zeile Betrag, Kerninteressen mit Betrag) ----
def _betrag_reiz(v, b):
    """Laune aus einem Betrag v gegen den Bezugswert b (beide als Verhältnis zum Start). Ärger 15 mal Kürzung durch 20 % des
    Bezugswerts, höchstens 15. Freude 7,5 mal x durch (x plus 0,2), x ist die Erhöhung über den Bezugswert als Anteil."""
    x = (v - b) / b
    return 7.5 * x / (x + 0.2) if x >= 0 else -15.0 * min(1.0, -x / 0.2)

BEZUG_START = {("Kindergeld", "Ultraorthodoxe"): 1.15}   # (S) über 140 Schekel, Lapids Kürzung 2013 liegt erst zwei Jahre zurück

TEMPO_BEZUG = {"prag": 2.0, "prinz": 1.0, "kompr": 0.5}   # v338 (Abweichung 23) Pragmatische doppelt, Kompromisslose halb so schnell

def bezug(s, g, m):
    """Bezugswert des Milieus, Mittel der drei Anteile nach ihrem Gewicht im Milieu (v338 Abweichung 23)."""
    s.bezug = getattr(s, "bezug", {})
    an = W.M.D["anteile"].get(m, {}) or {}
    t = sum(an.get(a, 0.0) for a in TEMPO_BEZUG) or 1.0
    return sum(an.get(a, 0.0) / t * s.bezug.setdefault((g, m, a), BEZUG_START.get((g, m), 1.0)) for a in TEMPO_BEZUG) if any(an.get(a) for a in TEMPO_BEZUG) \
        else s.bezug.setdefault((g, m, "prinz"), BEZUG_START.get((g, m), 1.0))

def bezug_woche(s):
    """Der Bezugswert folgt dem aktuellen Wert, die Lücke halbiert sich in etwa einem Jahr, je Anteil mit eigenem Tempo."""
    from . import land as LD
    for k, b in list(getattr(s, "bezug", {}).items()):
        if len(k) != 3: s.bezug.pop(k); continue
        g, m, a = k
        f = 1 - 0.5 ** (TEMPO_BEZUG.get(a, 1.0) / 52)
        if g in A.G: s.bezug[k] = b + f * (LD.verhaeltnis(s, g) - b)

def unter_bezug(s, g, partei, d=0):
    """v338 (Abweichung 23) liegt der Betrag eines Kerninteresses (nach d Stufen) unter dem Bezugswert der Zielmilieus der Partei?
    None ohne Betrag. Eine Stufe ist ein Zehntel des Startwerts je Einwohner."""
    from . import land as LD
    if g not in A.KI_MIL or not LD.ist_betrag(g): return None
    ms = [m for m in A.KI_MIL[g][0] if m in (A.ZIEL.get(partei) or [])]
    if not ms: return None
    v = LD.verhaeltnis(s, g) + 0.1 * d / (LD._bev_faktor(s) if LD.ist_topf(g) else 1.0)
    return v < sum(bezug(s, g, m) for m in ms) / len(ms) - 1e-9


# ---- v338 (Lücke 27, Doc Strömungen und Ereignisse) ----
def stroemung_wert(lst):
    """Strömung einer Achse ohne Stapeln. Je Richtung zählt der stärkste Reiz voll und jeder weitere ein Viertel."""
    out = 0.0
    for vz in (1, -1):
        w = sorted((vz * r[0] * 0.5 ** r[1] for r in lst if vz * r[0] > 0), reverse=True)
        if w: out += vz * (w[0] + 0.25 * sum(w[1:]))
    return out

def stroemung(s, achse, d):
    """Stimmung auf einer Achse verschiebt die Lage aller Milieus um d Punkte, Halbwertszeit ein Jahr (S)."""
    s.stroemung = getattr(s, "stroemung", {}); s.stroemung.setdefault(achse, []).append([float(d), 0.0])

def polarisierung(s, achse, p):
    """Lager rücken auseinander, Milieus über der Mitte um p nach oben, darunter nach unten (S)."""
    s.polar = getattr(s, "polar", {}); s.polar.setdefault(achse, []).append([float(p), 0.0])


def hoffnung(s, m):
    """v338 (Lücke 70, Doc Laune und Tempo Zeile Hoffnung) Freude 5 mal Druck der Gewalt im Milieu, solange die Gewalt über ihrer
    Schwelle liegt und eine Partei mit dem Milieu als Zielmilieu einen Regierungswillen über 0 hat. Nur für die Anteile."""
    from . import land as LD
    if not hasattr(s, "gewalt"): return 0.0
    d = LD.druck_milieu(s, m).get("gewalt", 0.0)
    if d <= 0: return 0.0
    koal = s.regierung.get("koalition") or ()
    kopf = koal[0] if koal else None
    from .koalition import _wille
    for f in _V.F:
        p = _V.HAUPT.get(f)
        if p in A.POS and m in (A.ZIEL.get(p) or []) and _V.SITZE.get(f) and kopf and _wille(f, kopf) > 0: return 5 * d
    return 0.0


def ruhelage_jahr(s):
    """v338 (Lücke 71, Doc Laune und Tempo Ruhelage) Die Ruhelage der Anteile folgt den Erstwählern, die den aktuellen Stand
    mitbringen, etwa 2,5 % je Jahr (Anteil eines Jahrgangs an den Wahlberechtigten, S)."""
    for m in W.MIL:
        an = W.M.D["anteile"][m]; rl = s.ruhelage[m]
        for a in ANT: rl[a] += 0.025 * (an[a] - rl[a])
        if hasattr(s, "fl_ruhe"):   # die Ruhelage der Flügel folgt den Erstwählern genauso (Punkt 5)
            for i, fl in enumerate(W.M.D["fluegel"][m]): s.fl_ruhe[m][i] += 0.025 * (fl["anteil"] - s.fl_ruhe[m][i])
