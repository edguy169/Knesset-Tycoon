"""Gesetze, Farben, Abstimmungen und Takt (Konzept v322: Farben der Partner, Reihenfolge der Gesetze, Gesetz als Datensatz).
Übergangsform: Haltung, Wunsch und Prioritäten aus den Daten des Verhandlungstests."""
import datetime
from .regierung import _V
import sys
A = sys.modules["abgeleitet"]

TOLERANZ = {"pragmatisch": -20, "prinzipientreu": -10, "kompromisslos": 0}
BETRAG_SCHRITT = 10.0   # (S) Übergang, eine Stufe bei Beträgen verschiebt den Achsenwert um 10

def richtung(f, g, erledigt):
    """Wohin will die Fraktion f das Gesetz bewegen (+1, -1, 0)? Erledigte Kerninteressen zählen für die Seite, die gewonnen hat, nicht mehr."""
    h = A.haltung(_V.HAUPT[f], g)
    if any(e["betrag"] for e in A.G[g]["achsen"].values()) or g in A.WIRKUNG: return h  # Beträge sind nie erledigt
    return 0 if erledigt.get(g) == h and h != 0 else h

def wert(f, g, d, erledigt):
    """Wert eines Gesetzes in Richtung d für f (Farben der Partner). Rückgabe (Wert, schwarz)."""
    p = _V.HAUPT[f]; h = richtung(f, g, erledigt)
    if h == 0 or h == d: return 0.0, False
    if A.ki_eigen(p, g): return -30.0, True
    if g == "Sperrklausel" and d > 0 and p in getattr(A, "SPERR_ROT", ()): return -30.0, True   # v338 Eigennutz wie Kerninteresse
    ax = list(A.G[g]["achsen"]) or ["R"]
    st = max(A.w(p, a) for a in ax)
    k = {3: 20, 2: 10, 1: 0}[st]
    typ = _V.CH[f]["typ"]
    if typ == "Überzeugter" and st == 3: return -3 * k, True
    if typ in ("Karrierist", "Egoist", "Strippenzieher"): k *= 0.5
    return -float(k), False

def farbe(f, g, d, erledigt, stufe):
    v, schwarz = wert(f, g, d, erledigt)
    if schwarz: return "schwarz", v
    if v >= 0: return "grün", v
    tol = TOLERANZ[_V.CH[f]["anteil"]] * {1: 1.0, 2: 0.5}.get(stufe, 0.0)
    return ("orange" if v >= tol else "rot"), v

def anwenden(g, d, erledigt):
    """Das Gesetz geht durch und bewegt sich eine Stufe in Richtung d."""
    ax = A.G[g]["achsen"]
    if g in A.WIRKUNG: erledigt[g] = erledigt.get(g, 0) + d; return      # v338 Betrag ohne Achse, Stufen zählen weiter
    if not ax and (g in A.KI or g in A.FEST): erledigt[g] = d; return
    for a, e in ax.items():
        if e["betrag"]: e["start"] += d * BETRAG_SCHRITT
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
