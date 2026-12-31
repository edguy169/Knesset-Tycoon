"""Gesetze, Farben, Abstimmungen und Takt (Konzept v322: Farben der Partner, Reihenfolge der Gesetze, Gesetz als Datensatz).
Übergangsform: Haltung, Wunsch und Prioritäten aus den Daten des Verhandlungstests."""
import datetime
from .regierung import _V
import sys
A = sys.modules["abgeleitet"]

TOLERANZ = {"pragmatisch": -20, "prinzipientreu": -10, "kompromisslos": 0}
BETRAG_SCHRITT = 10.0   # Doc 4142, 10 % mehr oder weniger ändern den Wert um 10 Punkte (Achse Wirtschaft)
# v338 (Lücke 205, Doc Beträge) jeder Betrag hat zwei Ankerpunkte und eine eigene Steigung, gedeckelt bei −100 und +100. Punkte je
# Schritt (ein Zehntel des Startbetrags) aus den Ankerpunkten. Wehrdienstdauer in Schritten von 2 Monaten zwischen 24 und 36,
# Mindestalter für Haft zählt als Absenkung (ein Schritt plus heißt 1,4 Jahre niedriger, Richtung Ordnung)
BETRAG_PUNKTE = {("Verteidigungsbudget", "S"): 80 / 11 * 5.6,              # 45 Mrd. −60, 56 Mrd. +20
                 ("Förderung religiöser Einrichtungen", "R"): 12.0,         # 0 −100, 1 Mrd. +20
                 ("Öffentliche Diplomatie und Diaspora", "N"): 8.0,         # 0 −60, 130 Mio. +20
                 ("Baubudget für Gemeinden in Judäa und Samaria", "S"): 8.0, # 0 −60, Start +20
                 ("Kindergeld", "R"): 2.5,                                  # je 10 % 2,5 Punkte Richtung religiös
                 ("Wehrdienstdauer", "S"): 10 / 12 * 2, ("Wehrdienstdauer", "F"): 27 / 12 * 2,   # je Monat 10/12 und 27/12
                 ("Mindestalter für Haft", "F"): 20 * 1.4,                  # 16 −40, 12 +40
                 ("Renteneintrittsalter", "W"): 5.0}   # v338 (Lücke 228) ein Schritt ist ein Jahr für ein Geschlecht, Mittel beider
BETRAG_GROESSE = {"Wehrdienstdauer": 2 / 3.2,    # Schritt in Zehnteln des Startbetrags
                  "Renteneintrittsalter": 0.5}   # v338 (Lücke 228) ein Jahr für die Hälfte (ein Geschlecht)
BETRAG_GRENZEN = {"Wehrdienstdauer": (-4, 2)}    # 24 bis 36 Monate bei Start 32

def rentenalter():
    """v338 (Lücke 228, Doc 3913, 1878) Männer und Frauen getrennt, Start 67 und 62, Schritt ein Jahr. Ü: Erhöhen hebt zuerst das
    Alter der Frauen, Senken zuerst das der Männer, abwechselnd. Rückgabe (Männer, Frauen)."""
    e = A.G.get("Renteneintrittsalter", {}).get("achsen", {}).get("W")
    n = e.get("n", 0) if e else 0
    if n >= 0: return 67 + n // 2, 62 + (n + 1) // 2
    return 67 - (-n + 1) // 2, 62 - (-n) // 2

def punkte(g, a): return BETRAG_PUNKTE.get((g, a), BETRAG_SCHRITT * A.betrag_vz(g, a))   # v338 (Befund 104) Richtung je Achse

def betrag_nach(g, a, e, d):
    """Achsenwert eines Betrags nach d weiteren Schritten, gedeckelt bei ±100."""
    s0 = e.get("start0", e["start"]); n = e.get("n", 0) + d
    return max(-100.0, min(100.0, s0 + n * punkte(g, a)))

def richtung(f, g, erledigt):
    """Wohin will die Fraktion f das Gesetz bewegen (+1, -1, 0)? Erledigte Kerninteressen zählen für die Seite, die gewonnen hat, nicht mehr."""
    h = A.haltung(_V.HAUPT[f], g)
    if any(e["betrag"] for e in A.G[g]["achsen"].values()) or g in A.WIRKUNG or g in A.KI_BETRAG_OHNE_ACHSE: return h  # Beträge sind nie erledigt
    return 0 if erledigt.get(g) == h and h != 0 else h

import os as _os_sh
STAND_HALTEN = "stand_halten" not in (_os_sh.environ.get("KT_AUS") or "").split(",")
def will_stand(p, g, d):
    """455 (Berichtigung nach Doc Farben der Partner und Abstimmungen Schritt 7, Fund von Pascal vom 26. Dezember 2026). A.haltung gibt 0,
    wenn der heutige Stand schon die Wunschstufe ist. Das ist nicht egal, jeder Schritt d führt dann von der Wunschstufe weg. Egal bleibt ein
    Gesetz bei einer Haltung o aus der Tabelle der Kerninteressen, bei Beträgen und bei Haltungen, die das Land bestimmt."""
    if not STAND_HALTEN or A.haltung(p, g) != 0: return False
    ax = A.G[g]["achsen"]
    if not ax or any(e["betrag"] for e in ax.values()): return False
    e = next(iter(ax.values())); i = e["start"] + d
    if not 0 <= i < len(e["opts"]): return False
    if p in (A.SPIELER_ZIEL.get(g) or ()): return True   # die gewählte Stufe ist der heutige Stand
    if g in A.FEST or g in A.KI or g in A.WIRKUNG or p in A.HALTUNG_DYN.get(g, ()) or p not in A.POS: return False
    if A.FEST_ZIEL.get(g, {}).get(p) is not None: return True
    def ab(j): return sum(A.w(p, a) * (x["opts"][j][1] - A.POS[p][a]) ** 2 for a, x in ax.items())
    return ab(i) > ab(e["start"]) + 1e-6

def wegachsen(p, g, d):
    """Achsen, auf denen der Schritt von der Position der Partei wegführt, wenn sie den heutigen Stand will. Sonst leer, dann zählen alle."""
    if not will_stand(p, g, d) or p not in A.POS: return []
    return [a for a, e in A.G[g]["achsen"].items() if abs(e["opts"][e["start"] + d][1] - A.POS[p][a]) > abs(e["opts"][e["start"]][1] - A.POS[p][a])]

def staat_schwarz(p, g, d):
    """87 (1.1.2) Ein Schritt zum palästinensischen Staat oder Rückzug ist für Parteien, die den Stand halten oder annektieren wollen
    (Nation ab 40), schwarz."""
    if g != "Zukunft von Judäa und Samaria" or d >= 0 or p not in A.POS or A.POS[p]["N"] < 40: return False
    a_, e_ = next(iter(A.G[g]["achsen"].items()))
    return e_["start"] + d <= 2

def stimmrichtung(p, g, d, erledigt=None):
    """Haltung einer Partei zu einem Schritt in Richtung d, −d heißt dagegen. Wer beim Kerninteresse schon gewonnen hat, will nichts mehr
    ändern, ist gegen die Rücknahme aber weiter."""
    if staat_schwarz(p, g, d): return -d
    h = A.haltung(p, g)
    if h == -d: return -d if STAND_HALTEN or erledigt is None or erledigt.get(g) != h else 0
    if h == 0: return -d if will_stand(p, g, d) else 0
    if any(e["betrag"] for e in A.G[g]["achsen"].values()) or g in A.WIRKUNG or g in A.KI_BETRAG_OHNE_ACHSE: return h
    return 0 if erledigt is not None and erledigt.get(g) == h else h

def wert(f, g, d, erledigt):
    """Wert eines Gesetzes in Richtung d für f (Farben der Partner). Rückgabe (Wert, schwarz)."""
    p = _V.HAUPT[f]; h = stimmrichtung(p, g, d, erledigt)
    if staat_schwarz(p, g, d): return -30.0, True
    if h == d: return 0.0, False
    if h == 0:
        # Wer das Gesetz nicht selbst will, rechnet die Reize über rote Linien als Kosten (Doc Kerninteressen, Zeile Computer),
        # 10 je Punkt auf der Skala des Gewichts, Stärke 3 zählt so 30 wie ein verletztes Kerninteresse
        try:
            from . import personen as _PE, rotelinien as _RL
            return -10.0 * _RL.kosten(_PE._SPIEL[0], g, d), False
        except Exception: return 0.0, False
    if A.ki_eigen(p, g):
        # v338 (Lücke 179) bei Kerninteressen mit Stufen nach dem Abstand zur Wunschstufe, schwarz erst beim vollen Abstand
        ax_ = A.G[g]["achsen"]
        if ax_:
            a_, e_ = next(iter(ax_.items()))
            if not e_["betrag"]:
                n_ = len(e_["opts"]) - 1
                wunsch = min(range(n_ + 1), key=lambda i: abs(e_["opts"][i][1] - A.POS[p][a_])) if p in A.POS else (n_ if h > 0 else 0)
                i_v = e_["start"]; i_n = max(0, min(n_, i_v + d))
                aus = ((i_n - wunsch) ** 2 - (i_v - wunsch) ** 2) / max(1, n_) ** 2
                if aus <= 0: return 0.0, False
                return -30.0 * aus, abs(i_n - wunsch) >= n_
        # v338 (Abweichung 23) bei Beträgen zählt für Klientelparteien erst die Kürzung unter den Bezugswert als verletztes
        # Kerninteresse, darüber wie eine Kernachse (Ü −20, nicht schwarz)
        try:
            from . import personen as _PE, milieus as _MI
            s_ = _PE._SPIEL[0]
            if s_ is not None and A.TYP.get(p) == "Klientel" and _MI.unter_bezug(s_, g, p, d) is False: return -20.0, False
        except Exception: pass
        return -30.0, True
    if g == "Sperrklausel" and d > 0 and p in getattr(A, "SPERR_ROT", ()): return -30.0, True   # v338 Eigennutz wie Kerninteresse
    ax = wegachsen(p, g, d) or list(A.G[g]["achsen"]) or ["R"]
    st = max(A.w(p, a) for a in ax)
    k = {3: 20, 2: 10, 1: 0}[st]
    typ = _V.CH[f]["typ"]
    if typ == "Überzeugter" and st == 3: return -3 * k, True
    if typ in ("Karrierist", "Egoist", "Strippenzieher"): k *= 0.5
    if typ == "Loyalist" and _gruppe_groll(f, g, d, erledigt): k *= 2   # v338 (Lücke 174) doppelt, wenn eine eigene Gruppe Groll bekommt
    return -float(k), False

def _gruppe_groll(f, g, d, erledigt):
    """Bekommt eine Gruppe der Fraktion Groll, weil das Gesetz auf einer Achse von ihrer Position wegführt?"""
    from . import politiker as _PO
    ax = A.G[g]["achsen"]
    for a, e in ax.items():
        if e["betrag"]: vorher, nach = e["start"], betrag_nach(g, a, e, d)
        else:
            i = max(0, min(len(e["opts"]) - 1, e["start"] + d)); vorher, nach = e["opts"][e["start"]][1], e["opts"][i][1]
        for m, an, w in _PO.gruppen(f):
            if m not in _PO.W.M.D["spannen"]: continue
            pos = _PO._gruppen_pos(m, an, a)
            if abs(nach - pos) > abs(vorher - pos): return True
    return False

# ---- Änderung 150 (Entscheidung AW von Pascal, 7. Dezember 2026) Wert eines Ressorts im Zusammenhang der Koalition ----
RESSORT_GRUEN = 0.5   # (S) Anteil des Gewichts, den ein Gesetz dem Ressort gibt, wenn kein Partner etwas dagegen hat (es käme auch
                      # in der Verhandlung oder aus einem fremden Ressort, das eigene Ressort bleibt der sichere und schnellere Weg)
_RW_STAND = [None]; _RW_FARBE = {}; _RW_WERT = {}; _RW_SCHNELL = {}; _RW_GEW = {}
_RW_PE = [None]
def _rw_stand():
    if _RW_PE[0] is None:
        from . import personen as _PE; _RW_PE[0] = _PE
    s = _RW_PE[0]._SPIEL[0] if getattr(_RW_PE[0], "_SPIEL", None) else None
    return s, (id(s), getattr(s, "datum", None), len(getattr(s, "erledigt", None) or {}))
import os as _os_wg
WUNSCH_GEW = float(_os_wg.environ.get("KT_WUNSCH_GEW", "3"))   # (S)
_RK_AUS = "ressort_kontext" in _os_wg.environ.get("KT_AUS", ""); _WG_AUS = "wunsch_gewicht" in _os_wg.environ.get("KT_AUS", "")   # Laufzeit, einmal gelesen
def ressortwert_in(f, combo):
    """Ein Gesetz gibt einem Ressort nur Wert, wenn die Koalition es durchlassen würde (kein Partner rot oder schwarz), ein Ressort
    bricht kein Veto der Partner. Hat ein Partner Bedenken (orange), zählt es voll, dort braucht es das eigene Ressort (aus einem
    fremden Ressort müsste dessen Inhaber zustimmen, Befund 122). Hat keiner etwas dagegen, zählt es halb (S), es käme auch über die
    Verhandlung oder aus einem fremden Ressort. Ohne Partner (Opposition) bleibt der alte Wert. Schalter KT_AUS=ressort_kontext.
    Gibt (die drei ersten Ressorts, Werte) zurück wie A.wunschressorts."""
    import os
    p = _V.HAUPT.get(f)
    if p is None or _RK_AUS: return A.wunschressorts(p) if p else ([], {})
    s, stand = _rw_stand()
    if _RW_STAND[0] != stand: _RW_STAND[0] = stand; _RW_FARBE.clear(); _RW_WERT.clear(); _RW_SCHNELL.clear(); _RW_GEW.clear()
    k0 = (f, p, combo if isinstance(combo, tuple) else tuple(combo))   # schneller Weg, die Funktion läuft in jeder Koalitionssumme
    if k0 in _RW_SCHNELL: return _RW_SCHNELL[k0]
    partner = tuple(sorted(h for h in combo if h != f and h in _V.HAUPT))
    key = (f, p, tuple(_V.HAUPT[h] for h in partner))
    if key in _RW_WERT: _RW_SCHNELL[k0] = _RW_WERT[key]; return _RW_WERT[key]
    erl = (getattr(s, "erledigt", None) or {}) if s is not None else {}
    v = {r: 0.0 for r in A.RESSORTS}
    if p not in _RW_GEW:   # Gewicht und Richtung je Gesetz und der höchste Wert ohne Zusammenhang, je Partei einmal je Stand
        _RW_GEW[p] = ([(g, e, w_, A.haltung(p, g)) for g, e in A.G.items() for w_ in [A.gewicht_gesetz(p, g)] if w_ > 0], max(A.ressortwert(p).values()) or 1.0)
    rot_, org_ = set(), set()
    for h in partner:
        k2 = (p, h, _V.HAUPT[h])
        if k2 not in _RW_FARBE:   # je Paar einmal, welche Gesetze der Partei dieser Partner sperrt und bei welchen er Bedenken hat
            r1, o1 = set(), set()
            for g, e, w, d in _RW_GEW[p][0]:
                if not d: continue
                try: c = farbe(h, g, d, erl, 1)[0]
                except Exception: c = "grün"
                if c in ("rot", "schwarz"): r1.add(g)
                elif c == "orange": o1.add(g)
            _RW_FARBE[k2] = (r1, o1)
        rot_ |= _RW_FARBE[k2][0]; org_ |= _RW_FARBE[k2][1]
    for g, e, w, d in _RW_GEW[p][0]:
        fak = 1.0
        if d and partner: fak = 0.0 if g in rot_ else (1.0 if g in org_ else RESSORT_GRUEN)
        if e["ressort"] in v: v[e["ressort"]] += w * fak
        if g in A.ZUSTIMMUNG: v[A.ZUSTIMMUNG[g]] += w * fak
        if A.finanz_zustimmung(g, d): v["Finanzen"] += w * fak   # Änderung 152 (AZ Schritt 1)
    if not any(v.values()): return A.wunschressorts(p)   # alles blockiert, dann zählt der alte Wert (die Partei will trotzdem ein Amt)
    # 162 (BN zweiter Teil, von Pascal entschieden, Umrechnung S). Das Gewicht des Ressorts zählt auch im Wunsch, WUNSCH_GEW Punkte je
    # Gewichtspunkt mal Ämtergewicht des Chefs (Karrierist 2, Egoist und Strippenzieher 1,5, Loyalist 1, Überzeugter und Volkstribun
    # 0,5). Vorher gewann ein Ressort mit Gewicht 2 und vielen Gesetzen gegen Verteidigung mit 3. Schalter KT_AUS=wunsch_gewicht
    if WUNSCH_GEW and not _WG_AUS:
        try: ag = _V.TYPGEW[_V.CH[f]["typ"]][1]
        except Exception: ag = 1.0
        for r in v: v[r] += WUNSCH_GEW * A.GEWICHT.get(r, 1) * ag
    if A.WR_AUSNAHME.get(p) in v: v[A.WR_AUSNAHME[p]] = max(v.values()) + 0.01
    # dritter Eintrag, der höchste Wert ohne Zusammenhang. Daran wird der Wert eines Ressorts gemessen, ein gesperrtes Gesetz macht
    # sein Ressort weniger wert und die anderen nicht wertvoller (sonst trat Yisrael Beiteinu 2015 in 4 von 6 Läufen statt UTJ ein)
    _RW_WERT[key] = (sorted(A.RESSORTS, key=lambda r: -v[r])[:3], v, _RW_GEW[p][1])
    _RW_SCHNELL[k0] = _RW_WERT[key]
    return _RW_WERT[key]
_V.WR_KONTEXT[0] = ressortwert_in; _V.WR_STAND[0] = lambda: _rw_stand()[1]

def _huerde(g, d):
    if g in A.GRUND61: return True
    from . import koalition as _KO
    return _KO.mehrheit_noetig(g, d) > 0

def farbe(f, g, d, erledigt, stufe):
    v, schwarz = wert(f, g, d, erledigt)
    if schwarz: return "schwarz", v
    # v338 (Abweichung 11, Doc Farben) bei Grundgesetzen und Gesetzen mit Hürde weder Toleranz noch halber Wert, jeder negative Wert schwarz
    # 155 wer das Gesetz nur wegen eines Schadens im Ausland ungern sieht und selbst keine Haltung dazu hat, droht nicht mit Austritt
    if v < 0 and _huerde(g, d) and stimmrichtung(_V.HAUPT[f], g, d, erledigt) != 0:
        typ = _V.CH[f]["typ"]
        return "schwarz", (v * 2 if typ in ("Karrierist", "Egoist", "Strippenzieher") else v)
    if v >= 0: return "grün", v
    tol = TOLERANZ[_V.CH[f]["anteil"]] * {1: 1.0, 2: 0.5}.get(stufe, 0.0)
    return ("orange" if v >= tol else "rot"), v

def anwenden(g, d, erledigt):
    """Das Gesetz geht durch und bewegt sich eine Stufe in Richtung d."""
    ax = A.G[g]["achsen"]
    if g in A.WIRKUNG or g in A.KI_BETRAG_OHNE_ACHSE: erledigt[g] = erledigt.get(g, 0) + d; return      # v338 Betrag ohne Achse, Stufen zählen weiter (Befund 105)
    if not ax and (g in A.KI or g in A.FEST): erledigt[g] = d; return
    for a, e in ax.items():
        if e["betrag"]:
            e.setdefault("start0", e["start"]); e["start"] = betrag_nach(g, a, e, d); e["n"] = e.get("n", 0) + d
        else: e["start"] = max(0, min(len(e["opts"]) - 1, e["start"] + d))
    if g in A.KI: erledigt[g] = d

def auswahl(f, ressorts, erledigt):
    """Das oberste Gesetz der Prioritäten von f in seinen Ressorts (Übergang: Prioritäten aus dem Verhandlungstest)."""
    p = _V.HAUPT[f]
    kand = [g for g in A.prioritaeten(p) if (A.G[g]["ressort"] in ressorts or ressorts == "alle") and richtung(f, g, erledigt) != 0]
    if not kand:   # sonst das wichtigste Gesetz in den eigenen Ressorts
        kand = sorted([g for g in A.G if (A.G[g]["ressort"] in ressorts or ressorts == "alle") and richtung(f, g, erledigt) != 0],
                      key=lambda g: -A.gewicht_gesetz(p, g))
    return kand


def erledigt_ja(s, g): return (getattr(s, "erledigt", {}) or {}).get(g) == 1

def bedingung_ok(s, g, d):
    """v338 (Lücke 91, Doc Gesetzesliste) Ausreise aus Gaza und Rückkehr nach Gaza nur unter Kontrolle, ein palästinensischer Staat nur
    mit laufenden Friedensverhandlungen und einer Autonomiebehörde über ihrem Kipppunkt, die Trennung der religiösen Gerichte nur,
    wenn die Zivilehe für alle gilt. Geprüft wird die Option, zu der das Gesetz einen Schritt geht."""
    if g in ("Wehrdienstdauer", "Wehrdienst für Ultraorthodoxe", "Zivildienst für arabische Bürger") and erledigt_ja(s, "Berufsarmee"):
        return False   # v338 (Lücke 209) bei einer Berufsarmee entfallen sie
    ax = A.G[g]["achsen"]
    if not ax: return True
    e = next(iter(ax.values()))
    if e["betrag"]:
        lo, hi = BETRAG_GRENZEN.get(g, (-999, 999))   # v338 (Lücke 205) Wehrdienstdauer 24 bis 36 Monate
        return lo <= e.get("n", 0) + d <= hi
    i = e["start"] + d
    if not 0 <= i < len(e["opts"]): return False
    ziel = e["opts"][i][0]
    E = getattr(s, "einsatz", None)
    kontrolle = bool(E) and E.get("umfang") == "Kontrolle" and E.get("ziel") == "Hamas"
    if g == "Ausreise der Palästinenser" and ziel != "nein" and not kontrolle and getattr(s, "_ausreise_gaza", True): return False
    if g == "Abzugsgesetz von 2005" and ziel == "ganz aufgehoben mit Rückkehr nach Gaza" and not kontrolle: return False
    if g == "Zukunft von Judäa und Samaria" and ziel in ("Staat in den Grenzen von 1967", "Staat mit den Siedlungsblöcken"):   # v338 (Lücke 199) Rückzug ohne Abkommen geht allein
        fv = A.G.get("Friedensverhandlungen mit der Autonomiebehörde")
        laeuft = fv and fv["achsen"]["S"]["opts"][fv["achsen"]["S"]["start"]][0] == "ja"
        if not laeuft or (getattr(s, "kipp", {}) or {}).get("pa_aus"): return False
    if g == "Religiöse Gerichte" and ziel == "Trennung von Religion und Staat":
        z = A.G.get("Zivilehe")
        if not z or not z["achsen"]["R"]["opts"][z["achsen"]["R"]["start"]][0].startswith("für alle"): return False
    return True
