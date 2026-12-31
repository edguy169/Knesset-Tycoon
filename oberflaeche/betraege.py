"""Stand und Optionen der Gesetze für die Anzeige. Beträge stehen im Kern nur als Schritte von einem Zehntel, hier werden daraus Schekel,
Prozent, Monate oder Jahre. Startbeträge aus dem Konzept (Gesetze je Ressort) und kern/land.py."""
import sys
from kern import land as LD, gesetze as GZ
from . import namen as N
A = sys.modules["abgeleitet"]
# Gesetz -> (Startbetrag, Einheit). Einheit mrd, schekel, prozent, liter, monate, jahre, wochen, anteil (Prozent des Stands von 2015)
START = {**{g: (x, "mrd") for g, x in LD.BUDGET.items()}, "Mehrwertsteuer": (18, "prozent"), "Unternehmenssteuer": (26.5, "prozent"), "Einkommensteuer niedrig und mittel": (31, "prozent"),
         "Einkommensteuer hoch": (48, "prozent"), "Grunderwerbsteuer für Investoren": (5, "prozent"), "Kaufsteuer auf Autos": (83, "prozent"), "Kraftstoffsteuer": (3.06, "liter"),
         "Gesundheitssteuer untere Stufe": (3.1, "prozent"), "Gesundheitssteuer obere Stufe": (5, "prozent"), "Mindestlohn": (4650, "schekel"), "Kindergeld": (140, "schekel"), "Altersrente": (1500, "schekel"),
         "Studiengebühren": (10000, "schekel"), "Mutterschaftsurlaub": (14, "wochen"), "Wehrdienstdauer": (32, "monate"), "Mindestalter für Haft": (14, "jahre"),
         "Nationalversicherung untere Stufe": (100, "anteil"), "Nationalversicherung obere Stufe": (100, "anteil"), "Zuzahlungen": (100, "anteil"), "Zahl der Berufssoldaten": (100, "anteil")}

def steigt(g, r):
    """495 Steigt der angezeigte Betrag bei einem Schritt in Richtung r? Beim Haftalter führt ein Schritt plus zu einem niedrigeren Alter."""
    return (r > 0) != (g == "Mindestalter für Haft")
def art(g):
    if g not in A.G: return "text"
    ax = A.G[g]["achsen"]
    if g == "Berufsarmee": return "ja_nein"
    return "betrag" if LD.ist_betrag(g) or not ax else "auswahl"
def betrag(s, g, mehr=0):
    """Betrag nach den bisherigen Schritten, mehr zusätzliche Schritte"""
    if g in GZ.RENTE: return {"e": "jahre", "x": GZ.rentenalter()[GZ.RENTE.index(g)] + mehr}   # 83
    b, e = START.get(g, (100, "anteil")); ax = A.G[g]["achsen"]; n = (next(iter(ax.values())).get("n", 0) if ax else (getattr(s, "erledigt", {}) or {}).get(g, 0)) + mehr
    if g == "Wehrdienstdauer": return {"e": e, "x": b + 2 * n}
    if g == "Mindestalter für Haft": return {"e": e, "x": round(b - 1.4 * n, 1)}
    x = b * max(0.0, 1 + .1 * n)
    if e in ("mrd", "schekel"): x = x * 1e9 if e == "mrd" else x; return {"e": "geld", "x": x}
    return {"e": e, "x": round(x, 2)}
def optionen(g, spr="de"):
    if g == "Berufsarmee": return ["§nein§", "§ja§"]
    ax = A.G[g]["achsen"]
    return [N.option(g, o[0], spr) for o in next(iter(ax.values()))["opts"]] if art(g) == "auswahl" else []
def stand(s, g, spr="de"):
    a = art(g)
    if a == "betrag": return {"betrag": betrag(s, g)}
    if a == "ja_nein": return {"i": 1 if (getattr(s, "erledigt", {}) or {}).get(g) == 1 else 0}
    return {"i": next(iter(A.G[g]["achsen"].values()))["start"]}
def wunschstufe(p, g):
    """Stufe, die der Position der Partei am nächsten liegt, wie abgeleitet._wunsch (bei Beträgen −1, 0, +1)"""
    if art(g) != "auswahl": return A.haltung(p, g)
    if p in A.SPIELER_ZIEL.get(g, ()): return A.SPIELER_ZIEL[g][p]   # 208 selbst festgelegt
    ax = A.G[g]["achsen"]; e0 = next(iter(ax.values())); s0 = e0["start"]; h = A.haltung(p, g)
    fest = A.FEST_ZIEL.get(g, {}).get(p)
    if fest is not None: return next((i for i, o in enumerate(e0["opts"]) if o[0] == fest), s0)
    ideal = min(range(len(e0["opts"])), key=lambda i: (round(sum(A.w(p, a) * (ax[a]["opts"][i][1] - A.POS[p][a]) ** 2 for a in ax), 6), abs(i - s0)))
    # weicht die Haltung von der Position ab, gilt die Haltung, eine Stufe in ihre Richtung
    r = 0 if ideal == s0 else 1 if ideal > s0 else -1
    return ideal if r == h or h == 0 and ideal == s0 else max(0, min(len(e0["opts"]) - 1, s0 + h))
