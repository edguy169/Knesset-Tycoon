"""Lebenslagen-Profil je Milieu, jedes Jahr nachgerechnet (Wie Gruppen wachsen und schrumpfen, Doc v336).
Das Profil liegt in land.PROFIL und wird an Ort und Stelle geändert, damit Laune, Beteiligung und Bevölkerung es lesen.
Vereinfachungen sind mit Ü markiert."""
import copy
from . import land as LD

def neu(s):
    s.profil0 = copy.deepcopy(LD.PROFIL)
    s.profil_stufen0 = {g: LD.stufen(s, g) for g in ("Renteneintrittsalter", "Renteneintrittsalter Frauen")}
    s.leben0 = sum(s.leben.values()) / len(s.leben) if getattr(s, "leben", None) else 82.9

def _opt(s, g):
    try: return LD._opt_index(s, g)
    except Exception: return None

def jahr(s):
    P, P0 = LD.PROFIL, s.profil0
    al_q = s.land["arbeitslos"] / 5.3
    leben = sum(s.leben.values()) / len(s.leben) if getattr(s, "leben", None) else s.leben0
    # Rentenalter: Änderung seit dem letzten Jahr in Stufen. v338 (Lücke 228) eine Stufe ist ein Jahr für ein Geschlecht und zählt
    # als halbe Stufe, so fällt je Jahr Erhöhung die Hälfte des Zugangs aus
    d_rente = 0.0
    for g in ("Renteneintrittsalter", "Renteneintrittsalter Frauen"):
        rs = LD.stufen(s, g); d_rente += rs - s.profil_stufen0.get(g, rs); s.profil_stufen0[g] = rs
    zugang_f = max(0.0, 1.0 - d_rente)   # +1 Jahr: fällt aus, −1 Jahr: doppelt
    hoch = LD.verhaeltnis(s, "Hochschulbudget"); geb = LD.verhaeltnis(s, "Studiengebühren")
    kinder = LD.verhaeltnis(s, "Kindergeld")
    dienst = LD.verhaeltnis(s, "Wehrdienstdauer")
    wu = _opt(s, "Wehrdienst für Ultraorthodoxe")
    for m, p in P.items():
        p0 = P0[m]
        # Arbeitslose sofort nach Quote, Arbeitnehmer und Selbstständige gleichen aus, Verhältnis wie 2015
        al = p0["al"] * al_q; diff = al - p["al"]; p["al"] = al
        erw = p["an"] + p["se"]
        if erw > 0:
            k = (erw - diff) / erw; p["an"] *= k; p["se"] *= k
        # Rentner: Zugang 1/90 der Erwerbstätigen, Abgang so, dass 2015 stabil, mit der Lebenserwartung sinkend
        abg0 = (p0["an"] + p0["se"]) / 90 / max(p0["re"], 0.1)
        abgang = abg0 * 1.1 ** (s.leben0 - leben)
        p["re"] += (p["an"] + p["se"]) / 90 * zugang_f - p["re"] * abgang
        # Studierende: Ziel 2015 mal Hochschulbudget, Gebühren hoch −0,1, ein Viertel des Wegs je Jahr (Ü, statt Zu- und Abgang)
        ziel = p0["st"] * hoch * geb ** -0.1
        if m == "Ultraorthodoxe":
            # v338 (Abweichung 74, Doc 1879) Abgang aus Jeschiwa und Kollel in die Arbeit, Rate vom Start mal Bildungsstand durch
            # Start, mal Faktor des Wehrdienstes (Pflicht 1,1, Freistellung oder Berufsarmee 0,95), mal Bremse der Förderung
            # religiöser Einrichtungen (Start durch jetzt) hoch 0,5, zusammen 0,5 bis 2. Ü über den Zielwert, mehr Abgang heißt
            # weniger Studierende, der Abgang geht in die Arbeit
            wd = {0: 1.1, 1: 1.0, 2: 0.95}.get(2 if s.erledigt.get("Berufsarmee") == 1 else wu, 1.0)
            fr = LD.verhaeltnis(s, "Förderung religiöser Einrichtungen") ** -0.5 if "Förderung religiöser Einrichtungen" in LD.A.G else 1.0
            fak_ab = max(0.5, min(2.0, getattr(s, "bildung", {}).get(m, 100.0) / 100 * wd * fr))
            ziel /= fak_ab
        alt_st = p["st"]
        p["st"] += (ziel - p["st"]) / 4
        if m == "Ultraorthodoxe" and p["st"] < alt_st: p["an"] += alt_st - p["st"]
        # Eltern: Ziel nach Geburtenrate, über das Kindergeld genähert (Ü), ein Achtzehntel des Wegs
        # v338 (Lücke 203) Ziel der Eltern aus der Geburtenrate des Milieus gegen den Start
        from . import bevoelkerung as _BV
        gq = getattr(s, "geburt", {}).get(m, _BV.GEBURT0.get(m, 1.0)) / _BV.GEBURT0.get(m, 1.0)
        p["el"] += (p0["el"] * gq - p["el"]) / 18
        # Soldaten und Reservisten: Dienstmonate durch Start, ein Fünftel des Wegs. Ultraorthodoxe 0, 2 oder 10
        if m == "Ultraorthodoxe" and wu is not None: ziel_so = {0: 10.0, 1: 2.0, 2: 0.0}.get(wu, 2.0)
        else: ziel_so = p0["so"] * dienst
        # v338 (Lücke 74) bei einer Berufsarmee die Zahl der Berufssoldaten statt der Wehrpflichtigen (S, ein Viertel des Starts je Stufe)
        if s.erledigt.get("Berufsarmee") == 1:
            ziel_so = p0["so"] * 0.25 * {"halbe Zahl": 0.5, "doppelte Zahl": 2.0}.get(LD.opt_name(s, "Zahl der Berufssoldaten"), 1.0)
        p["so"] += (ziel_so - p["so"]) / 5
        # v338 (Lücke 74) Abgang aus nicht erwerbstätig in Arbeit, Rate vom Start mal (Kinderbetreuung durch Start) hoch 0,25, mal 1,05
        # bei Arbeitspflicht in der Grundsicherung (S, 2 % des Rests je Jahr)
        rest = max(0.0, 100 - sum(p[k] for k in ("an", "se", "al", "re", "st", "el", "so")))
        if rest > 0:
            fak = LD.verhaeltnis(s, "Kinderbetreuung") ** 0.25 if "Kinderbetreuung" in LD.A.G else 1.0
            if LD.opt_name(s, "Arbeitspflicht in der Grundsicherung") == "ja": fak *= 1.05
            p["an"] += rest * 0.02 * (fak - 1)   # ohne Politik bleibt der Stand von 2015 (die Startrate hält ihn)
