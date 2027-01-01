"""Lage im Land (Zustandsdaten 2015, Wirkungen je Gesetz, Zwischenfälle, Proteste). Konzept v324.
Stand Stufe 4a. Alle Zahlen aus dem Doc, Übergänge sind mit (Ü) markiert und stehen in der Befundliste."""
import random
import math, datetime, os
from . import waehler as W
from .regierung import _V
from . import spieler as SP
from . import ansehen as _ANS, beliebtheit as _BEa
import sys
A = sys.modules["abgeleitet"]

WOCHE = 1 / 52
def _h(jahre): return 1 - 0.5 ** (WOCHE / jahre)          # Anteil der Lücke, der in einer Woche schließt

MIL = ["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Ultraorthodoxe",
       "Russischsprachige", "Arabische Bürger", "Drusen"]
PROFIL = {  # Lebenslagen-Profile 2015 in % (Wählermodell)
 "Säkulares Zentrum": dict(an=59, se=9, al=3, re=18, st=8, el=35, so=12),
 "Säkulare Peripherie": dict(an=54, se=8, al=6, re=15, st=5, el=40, so=12),
 "Traditionelle": dict(an=56, se=8, al=5, re=17, st=5, el=42, so=11),
 "Nationalreligiöse": dict(an=58, se=8, al=3, re=9, st=10, el=55, so=18),
 "Ultraorthodoxe": dict(an=41, se=4, al=3, re=6, st=25, el=70, so=2),
 "Russischsprachige": dict(an=51, se=4, al=5, re=33, st=4, el=22, so=6),
 "Arabische Bürger": dict(an=41, se=7, al=6, re=7, st=6, el=60, so=0),
 "Drusen": dict(an=48, se=7, al=6, re=9, st=6, el=52, so=12)}
ARMUT0 = {"Säkulares Zentrum": 5, "Säkulare Peripherie": 16, "Traditionelle": 10, "Nationalreligiöse": 10,
          "Ultraorthodoxe": 48.7, "Russischsprachige": 17.7, "Arabische Bürger": 53.3, "Drusen": 30}
GEWALT0 = {m: 0.7 for m in MIL}; GEWALT0["Arabische Bürger"] = 3.5; GEWALT0["Drusen"] = 1.5
LEBEN0 = {m: 82.9 for m in MIL}; LEBEN0["Arabische Bürger"] = 79.1; LEBEN0["Drusen"] = 79.1

# ---- Hebel der Gesetze (Wirkungen je Gesetz, Hebelregel) ----
EL = {"leicht": 0.1, "": 0.25, "stark": 0.5}          # Elastizität bei Beträgen
ST = {"leicht": 0.025, "": 0.05, "stark": 0.10}       # Ziel je Stufe
PP = {"leicht": 0.1, "": 0.25, "stark": 0.5}          # Wachstum in Punkten je Verdopplung oder Stufe
AL = {"leicht": 1.0, "": 1.5, "stark": 3.0}           # Arbeitslose je 100.000 und Woche je Stufe
# v338 (Befund 105, Fehlerprüfung Richtungen v1) bei Stufengesetzen zählt die Richtung im Index der Optionen. Läden am Schabbat,
# Gasrahmen, Arbeitspflicht und Cannabis stehen mit „frei“, „ja“ und „legal“ vorn, deshalb hier das umgekehrte Vorzeichen
WACHSTUM = [("Mehrwertsteuer", -1, "leicht", 1), ("Einkommensteuer niedrig und mittel", -1, "leicht", 1),
            ("Einkommensteuer hoch", -1, "leicht", 1), ("Unternehmenssteuer", -1, "", 1),
            ("Wohnungsbau", 1, "", 1), ("Schulbudget", 1, "", 4), ("Hochschulbudget", 1, "", 4),
            ("Kinderbetreuung", 1, "", 1), ("Läden am Schabbat", -1, "leicht", 1),
            ("Preisaufsicht für Grundprodukte", -1, "leicht", 1), ("Wehrdienstdauer", -1, "leicht", 1),
            ("Gasrahmen", -1, "", 4), ("Forschung und Innovation", 1, "", 4), ("Straßen und Bahn", 1, "leicht", 1)]
ARBEITSLOS = [("Arbeitslosengeld und Grundsicherung", 1, "leicht"), ("Mindestlohn", 1, "leicht"),
              ("Renteneintrittsalter", 1, ""), ("Renteneintrittsalter Frauen", 1, ""), ("Subventionen", -1, ""), ("Arbeitspflicht in der Grundsicherung", 1, ""),
              ("Kinderbetreuung", -1, ""), ("Wehrdienstdauer", -1, "")]
# Armut: Gesetz, Richtung, Lebenslage (a aus dem Profil) oder Zielgruppe (Milieus mit a = 1), Zusatz
ARMUT = [("Kindergeld", -1, "el", None), ("Altersrente", -1, "re", None), ("Arbeitslosengeld und Grundsicherung", -1, "al", None),
         ("Mindestlohn", -1, "an", None), ("Mehrwertsteuer", 1, None, MIL), ("Zuzahlungen", 1, None, MIL),
         ("Rentenzuschlag für Einwanderer", -1, "re", ["Russischsprachige"]),
         ("Förderprogramm für arabische und drusische Gemeinden", -1, None, ["Arabische Bürger", "Drusen"]),
         ("Zuweisungen an die Städte", -1, None, ["Säkulare Peripherie"]),
         ("Eingliederungshilfe für Einwanderer", -1, None, ["Russischsprachige"])]
GEWALT_STUFEN = [("Strafmaß", -0.05), ("Befugnisse von Polizei und Sicherheitsdienst", -0.025),
                 ("Mindestalter für Haft", -0.025), ("Cannabis", 0.05)]
# Budgets in Mrd. Schekel 2015 (Doc, sonst (S))
BUDGET = {"Verteidigungsbudget": 56.1, "Budget der Nachrichtendienste": 7.0,   # Änderung 151 (Entscheidung AY 1), Betrag in Schritten von 10 %
 "Schulbudget": 50.0, "Gesundheitsbudget": 29.0, "Hochschulbudget": 9.2,
          "Altersrente": 25.0, "Arbeitslosengeld und Grundsicherung": 10.0, "Kindergeld": 6.0, "Wohnungsbau": 5.0,
          "Subventionen": 5.0, "Kinderbetreuung": 3.0, "Mutterschaftsurlaub": 3.0, "Förderung religiöser Einrichtungen": 1.0,   # v338 (Lücke 227) Doc etwa 1 Mrd.
          "Baubudget für Gemeinden in Judäa und Samaria": 1.0, "Eingliederungshilfe für Einwanderer": 1.5,
          "Ausgleich für Reservisten": 1.0, "Rentenzuschlag für Einwanderer": 1.0, "Zuweisungen an die Städte": 4.0,
          "Förderprogramm für arabische und drusische Gemeinden": 3.0,
          # v338 (Lücke 8) Polizei Doc, Rest (S)
          "Polizeibudget": 10.0, "Forschung und Innovation": 1.6, "Straßen und Bahn": 14.0, "Förderung erneuerbarer Energien": 0.3,
          "Öffentliche Diplomatie und Diaspora": 0.13, "Bebauungspläne für arabische und drusische Orte": 0.5}   # v338 (Abweichung 48) (S)
STEUER = {"Mehrwertsteuer": 76.0, "Einkommensteuer niedrig und mittel": 45.0, "Einkommensteuer hoch": 15.0,
          "Unternehmenssteuer": 25.0, "Gesundheitssteuer untere Stufe": 10.0, "Gesundheitssteuer obere Stufe": 10.0,
          "Nationalversicherung untere Stufe": 12.0, "Nationalversicherung obere Stufe": 13.0,
          "Kaufsteuer auf Autos": 8.0, "Kraftstoffsteuer": 17.2,   # v338 (Lücke 227) Doc 17,2 Mrd.
           "Grunderwerbsteuer für Investoren": 2.0, "Zuzahlungen": 2.0,
          "Studiengebühren": 0.0}
# Nachtrag 4, Punkt B3 (Paket kleine Ministerien, KT_AN=kleine_ministerien). Haushalt 2015 in Mrd. Schekel. Landwirtschaft 1,65 (CBS,
# ordentlicher Haushalt des Landwirtschaftsministeriums 2015, 1.649 Mio.), Tourismus 0,36 (CBS, 2016 363,8 Mio.), Wissenschaft 0,4 (S,
# kleines Ministerium ohne Innovationsbehörde, die steht unter Forschung und Innovation), Kultur und Sport 1,0 (S, Regev erhielt 2015 und
# 2016 zusätzlich 309 Mio. für Kultur und 127 Mio. für Sport, Globes, Staat und nationale Einrichtungen gaben 2021 etwa 1,5 Mrd. aus)
if A.KLEINE_MIN:
    BUDGET.update({"Landwirtschaftsbudget": 1.65, "Tourismusbudget": 0.36, "Wissenschaftsbudget": 0.4, "Kultur- und Sportbudget": 1.0})
    WACHSTUM.append(("Landwirtschaftsbudget", 1, "leicht", 1))   # Tourismus und Forschung eigens unten (Sicherheitslage, Bestand)
RATING = ["BB", "BB+", "BBB-", "BBB", "BBB+", "A-", "A", "A+", "AA-", "AA"]
RZINS = {"AA": 3, "AA-": 3.5, "A+": 4, "A": 4.5, "A-": 5, "BBB+": 6, "BBB": 7.5, "BBB-": 9, "BB+": 10.5, "BB": 12}   # v338 (Lücke 196) darunter je Stufe 1,5 mehr

# ---- Sicherheit ----
EINHEIT0 = {"Iran": 75, "Hamas": 45, "Hisbollah": 50, "Judäa und Samaria": 35}
BEZ0 = {"USA": 55, "EU": 35, "Russland": 55, "Golfstaaten": 30, "Ägypten und Jordanien": 55, "Autonomiebehörde": 50}
ORG = {"Säkulares Zentrum": 1, "Säkulare Peripherie": 0.6, "Traditionelle": 0.5, "Nationalreligiöse": 1, "Ultraorthodoxe": 1,
       "Russischsprachige": 0.2, "Arabische Bürger": 0.7, "Drusen": 0.8}
GEWALTNEIGUNG = {"Säkulares Zentrum": 0.1, "Säkulare Peripherie": 0.3, "Traditionelle": 0.4, "Nationalreligiöse": 0.6,
                 "Ultraorthodoxe": 0.5, "Russischsprachige": 0.0, "Arabische Bürger": 0.6, "Drusen": 0.4}

def neu(s):
    s.start_achsen = {g: {a: e["start"] for a, e in A.G[g]["achsen"].items()} for g in A.G}
    s.land = dict(wachstum=2.5, wlage=66.3, arbeitslos=5.3, inflation=-1.0, leitzins=0.1, defizit=2.15, schuld=64.8,
                  bip=1140.0, rating="A+", zins_schnitt=30.6 / (0.648 * 1140) * 100, versorgung=60.0, welt=0.0,
                  aufklaerung=70.0, trend=0.0, ausgaben=325.7, einnahmen=268.5, einsatz=None)
    s.armut = dict(ARMUT0); s.gewalt = dict(GEWALT0); s.leben = dict(LEBEN0)
    s.bedrohung = {e: {"basis": float(v), "reize": []} for e, v in EINHEIT0.items()}
    s.beziehung = {e: {"grund": float(v), "reize": []} for e, v in BEZ0.items()}
    s.status = {"washington": "Demokraten", "syrien": "Bürgerkrieg", "atomabkommen": False}
    s.spannung = {m: 0.0 for m in MIL}; s.proteste = {}; s.sperre = {}; s.monatsbilanz = {"tote": 0, "anschlaege": 0}
    s.anlaesse = []; s.stimmung = []; s.einsatz = None; s.armee = 70.8

# ---- Hilfen ----
A.BUDGETGESETZE.update(BUDGET)   # Änderung 152, Budgetgesetze brauchen für Schritte nach oben die Zustimmung der Finanzen
def stufen(s, g):
    """Schritte seit dem Start. Bei Beträgen zählt ein Zehntel des Betrags als Schritt, bei Kerninteressen ohne Achse das Ergebnis.
    v338 (Abweichung 77, Doc Inkrafttreten) bis zum Inkrafttreten wirkt aufs Land noch der alte Stand."""
    ik = getattr(s, "inkraft", None)
    if ik and g in ik:
        if s.datum < ik[g][0]: return ik[g][1]
        del ik[g]
    if g in DIENST and berufsarmee(s): return 0.0   # v338 (Lücke 209) neutral, die Wirkung der Berufsarmee kommt eigens
    return _stufen_roh(s, g)

def inkraft_merken(s, g):
    """Vor dem Beschluss aufrufen. Regeln gelten ab der nächsten Woche, Beträge ab dem nächsten Monatsersten."""
    if g not in A.G: return
    alt = _stufen_roh(s, g)
    if ist_betrag(g) or g in A.WIRKUNG:
        j, m = (s.datum.year + 1, 1) if s.datum.month == 12 else (s.datum.year, s.datum.month + 1)
        ab = datetime.date(j, m, 1)
    else: ab = s.datum + datetime.timedelta(weeks=1)
    ik = s.__dict__.setdefault("inkraft", {})
    if g not in ik: ik[g] = (ab, alt)

def _stufen_roh(s, g):
    if g not in A.G: return 0.0
    ax = A.G[g]["achsen"]
    if not ax: return float(s.erledigt.get(g, 0))
    a, e = next(iter(ax.items()))
    if e["betrag"]:   # v338 (Lücke 205) Schritte zählen, ein Schritt ist ein Zehntel des Betrags (Wehrdienstdauer 2 Monate)
        from . import gesetze as _GZ
        return e.get("n", 0) * _GZ.BETRAG_GROESSE.get(g, 1.0)
    return (e["start"] - s.start_achsen[g][a])

def _opt_index(s, g):
    a, e = next(iter(A.G[g]["achsen"].items()))
    ik = getattr(s, "inkraft", None)
    if ik and g in ik and s.datum < ik[g][0]: return int(round(s.start_achsen[g][a] + ik[g][1]))   # v338 (Abweichung 77)
    return e["start"]

def ist_betrag(g): return g in A.G and any(e["betrag"] for e in A.G[g]["achsen"].values()) or (g in A.G and not A.G[g]["achsen"])
def _bev_faktor(s):
    """Einwohner gegen den Start, über die Wahlberechtigten aller Regionen (Ü)."""
    jetzt = sum(R["wb"] for R in W.M.D["regionen"].values())
    if not getattr(s, "wb0", None): s.wb0 = jetzt
    return jetzt / s.wb0 if s.wb0 else 1.0

# 320 (1. Januar 2027) Nur Budgets sind ein Topf, den sich mehr Menschen teilen. Ein Steuersatz, das Kindergeld je Kind, eine Rente oder ein Alter
# ändert sich nicht, weil das Land wächst. Vorher sank auch die Mehrwertsteuer mit jedem neuen Einwohner, dem Staat fehlten nach zehn Jahren
# über 40 Milliarden im Jahr, ab 2019 war fast kein Gesetz mehr bezahlbar, und jedes Defizit über 3 % ärgerte alle Milieus
JE_PERSON = {"Kindergeld", "Arbeitslosengeld und Grundsicherung", "Altersrente", "Mutterschaftsurlaub", "Ausgleich für Reservisten", "Eingliederungshilfe für Einwanderer", "Rentenzuschlag für Einwanderer"}
def ist_topf(g): return g in BUDGET and g not in JE_PERSON and g not in ("Verteidigungsbudget", "Budget der Nachrichtendienste")
def verhaeltnis(s, g):
    """unter 10 % zählt als 10 %. v338 (Lücke 105) Beträge zählen je Einwohner, das Verteidigungsbudget ganz, weil die Bedrohung
    nicht mit der Bevölkerung wächst. Die Beträge stehen schon in Schekel von 2015 (Achsenschritte, Ü)."""
    v = 1 + 0.1 * stufen(s, g)
    if g in A.G and ist_topf(g) and any(e["betrag"] for e in A.G[g]["achsen"].values()): v /= _bev_faktor(s)
    return max(0.1, v)

def faktor(s, g, rtg, wort):
    """Hebelregel als Faktor auf ein Ziel."""
    if ist_betrag(g): return verhaeltnis(s, g) ** (rtg * EL[wort])
    return 1 + rtg * ST[wort] * stufen(s, g)

def reize_summe(reize, nur_rot=False):
    """v338 (Befund 98, Entscheidung vom 3. Dezember 2026) Reize desselben Auslösers stapeln sich nicht, wie bei der Sicherheitslage
    zählt der stärkste voll und jeder weitere ein Viertel. Der Auslöser steht als drittes Feld im Reiz, Reize ohne Auslöser zählen voll."""
    frei = 0.0; je = {}
    for r in reize:
        if nur_rot and not (len(r) > 1 and r[1]): continue
        x = max(0.0, r[0]) if nur_rot else r[0]
        if len(r) > 2 and r[2]: je.setdefault(r[2], []).append(x)
        else: frei += x
    for xs in je.values():
        xs.sort(key=abs, reverse=True); frei += xs[0] + 0.25 * sum(xs[1:])
    return frei

def bedrohung(s, e): b = s.bedrohung[e]; return max(0.0, min(100.0, b["basis"] + reize_summe(b["reize"]) + getattr(s, "dauerreiz", {}).get(e, 0.0)))
def beziehung(s, e): b = s.beziehung[e]; return max(0.0, min(100.0, b["grund"] + reize_summe(b["reize"]) - getattr(s, "dauerreiz", {}).get(e, 0.0)))
def reiz_bedrohung(s, e, wert, rot=False, ausloeser=None): s.bedrohung[e]["reize"].append([wert, rot, ausloeser])   # rot: aus einer roten Linie, zählt für den Rückhalt
def reiz_beziehung(s, e, staerke): s.beziehung[e]["reize"].append([{1: 5, 2: 15, 3: 30}.get(abs(staerke), 5) * (1 if staerke > 0 else -1)])
def stimmung_arab(s, wert):
    """v338 (Befund 100, Entscheidung vom 4. Dezember 2026) Radikalisierung je Milieu. Die arabischen Bürger haben eigene Auslöser und
    rücken Richtung Verhandlungslösung, bei großen Einsätzen gegen Palästinenser und Hisbollah, roten Linien der palästinensischen
    Seite, Ereignissen am Tempelberg und Diskriminierung durch Polizeigewalt oder Abriss (Vorbilder Oktober 2000, Mai 2021)."""
    s.__dict__.setdefault("stimmung_arab", []).append([float(wert), 0.0])

def aerger(s, m, wert, gegen="regierung"): s.reize.append([m, -abs(wert), gegen])
def freude(s, m, wert, gegen="regierung"): s.reize.append([m, abs(wert), gegen])

# ---- Wirtschaft ----
def wirtschaft(s):
    L = s.land
    ziel = 3.5
    for g, r, w, jahre in WACHSTUM:
        if g not in A.G: continue
        if g == "Gasrahmen" and not gas_foerdert(s): continue   # v338 (Befund 105, Doc 4331) Wachstum erst ab Förderbeginn
        x = math.log2(verhaeltnis(s, g)) if ist_betrag(g) else stufen(s, g)
        ziel += r * PP[w] * x
    if A.KLEINE_MIN:
        # Nachtrag 4, B3 b. Tourismus hebt das Wachstum leicht (0,1 je Verdopplung), mal einem Faktor der Sicherheitslage, voll bis
        # Lage 30, nichts ab 80, dazwischen linear (S, Faktor statt Schwelle)
        if "Tourismusbudget" in A.G:
            lm = sum(s.lage.values()) / max(1, len(s.lage)) if getattr(s, "lage", None) else 30.0
            ziel += PP["leicht"] * math.log2(verhaeltnis(s, "Tourismusbudget")) * max(0.0, min(1.0, (80.0 - lm) / 50.0))
        # B3 c. Der Bestand Forschung (Start 60, S) hebt das Wachstum, 0,25 je Verdopplung gegen den Start (Hebelregel mittel)
        ziel += PP[""] * math.log2(max(1.0, L.get("forschung", 60.0)) / 60.0)
    if max(s.spannung.values()) > 60: ziel -= 0.5
    ziel -= L.get("eu_abzug", 0.0)
    if (getattr(s, "kipp", {}) or {}).get("golf_abkommen"): ziel += 0.1   # v338 (Lücke 212) Handel mit den Golfstaaten (S)
    # v338 (Abweichung 48) der Ausgleich für Reservisten hält bei großen Einsätzen das Wachstum stabiler (Hebelregel ohne Zusatz)
    if L["einsatz"] == "gross": ziel -= 2.0 * max(1.0, last(s, "groß")) * (verhaeltnis(s, "Ausgleich für Reservisten") ** -0.25 if "Ausgleich für Reservisten" in A.G else 1.0)
    # v338 (Lücke 54) begrenzter Einsatz 0,2 und Kontrolle 1 Punkt je Jahr, Leitzins je Punkt über oder unter 2 % 0,1 Punkte
    ziel -= 0.2 * sum(e["umfang"] == "begrenzt" for e in einsaetze(s)) + 1.0 * last(s, "Kontrolle")
    ziel -= 0.1 * (L["leitzins"] - 2)
    ziel += L["welt"]; L["welt"] *= 0.5 ** (WOCHE * (2 if L["welt"] < -1 else 1))   # 325 eine Weltkrise klingt doppelt so schnell ab (2008 und 2020 waren nach einem Jahr vorbei)
    L["wachstum"] += _h(1) * (ziel - L["wachstum"])
    # v338 (Lücke 215) minus das echte Bevölkerungswachstum der Woche aus den Wahlberechtigten
    bf = _bev_faktor(s); bf_alt = s.__dict__.get("_bf_letzt", bf); s._bf_letzt = bf
    L["wlage"] *= (1 + L["wachstum"] / 100 / 52) / (bf / bf_alt if bf_alt else 1.0)
    d = sum(r * AL[w] * stufen(s, g) for g, r, w in ARBEITSLOS if g in A.G)
    L["al_gesetze"] = L.get("al_gesetze", 0.0) + d / 100000 * 100 / 2                  # Hebel der Gesetze (Ü Bezug)
    ziel = 5.3 - 0.4 * (L["wachstum"] - 3.5) + L["al_gesetze"]                          # Okun (v329, S)
    L["arbeitslos"] = max(2.0, L["arbeitslos"] + _h(1) * (ziel - L["arbeitslos"]))
    L["inflation"] += (2 - L["leitzins"]) * 0.25 / 52
    # v338 (Lücke 121, Doc Preise und Inflation) Mehrwertsteuer, Kraftstoffsteuer, Kaufsteuer auf Autos und Mindestlohn heben die Preise,
    # die Preisaufsicht senkt sie. Jede Stufe (bei Beträgen jede Verdopplung) wirkt als Schock von 0,25 Punkten, der sich wie ein
    # Schock von außen in einem Jahr halbiert (S, Hebelregel ohne Zusatz)
    stand = s.__dict__.setdefault("_infl_stand", {})
    for g, r in INFLATION:
        if g not in A.G: continue
        x = math.log2(verhaeltnis(s, g)) if ist_betrag(g) else stufen(s, g)
        dx = x - stand.get(g, x); stand[g] = x
        if dx: L["inflation"] += r * 0.25 * dx; L["infl_schock"] = L.get("infl_schock", 0.0) + r * 0.25 * dx
    if L.get("infl_schock"):   # v338 (Lücke 106) ein Inflationsschock von außen halbiert sich in einem Jahr
        x = L["infl_schock"] * _h(1); L["inflation"] -= x; L["infl_schock"] -= x

# Mrd. Schekel je Stufe Richtung höherer Option (S): Strafmaß Richtung Mindeststrafen über die Gefängnisse, Öffentlicher Verkehr
# am Schabbat Richtung landesweit leicht (Index sinkt Richtung landesweit, deshalb negativ)
STUFEN_AUSGABEN = {"Strafmaß": 0.3, "Öffentlicher Verkehr am Schabbat": -0.2}

def gas_beziehung(s):
    """v338 (Abweichung 48) mit der Förderung werden Gaslieferungen an Ägypten und Jordanien möglich, das hebt die Beziehung einmal
    um 5 (S), solange der Friedensvertrag gilt."""
    # v338 (Lücke 223) unter 10 liegen neue Abkommen mit Ägypten und Jordanien auf Eis
    if gas_foerdert(s) and not s.status.get("gas_aj") and not getattr(s, "kipp", {}).get("frieden_gekuendigt") and beziehung(s, "Ägypten und Jordanien") >= 10:
        s.status["gas_aj"] = True; s.beziehung["Ägypten und Jordanien"]["grund"] += 5; s.melde("Gaslieferungen an Ägypten und Jordanien beginnen")

def gas_foerdert(s):
    """Gasrahmen ja, die Förderung beginnt nach einigen Jahren (historisch 2020, Beschluss Dezember 2015, also 4 Jahre, S)."""
    if "Gasrahmen" not in A.G or opt_name(s, "Gasrahmen") != "ja": return False
    seit = s.__dict__.setdefault("gas_seit", s.datum)
    return s.datum >= seit.replace(year=seit.year + 4)

INFLATION = [("Mehrwertsteuer", 1), ("Kraftstoffsteuer", 1), ("Kaufsteuer auf Autos", 1), ("Mindestlohn", 1), ("Preisaufsicht für Grundprodukte", -1)]
if A.KLEINE_MIN: INFLATION.append(("Landwirtschaftsbudget", -0.5))   # Nachtrag 4, B3 a, Lebensmittelpreise leicht ↓ (S, halbe Hebelregel)

def quartal(s):
    L = s.land
    if L["inflation"] > 3: L["leitzins"] += 0.25
    elif L["inflation"] < 1: L["leitzins"] = max(0.1, L["leitzins"] - 0.25)

def defizit_laufend(s, mehr=0.0):
    """Defizit des laufenden Jahres in Prozent des BIP nach dem heutigen Stand der Gesetze, gerechnet wie am Jahresende, ohne
    etwas zu verändern. mehr sind zusätzliche Ausgaben oder fehlende Einnahmen in Mrd. Schekel im Jahr."""
    L = s.land; wl = L["wlage"] / 66.3; bev = _bev_faktor(s)
    steuern = 268.5 * wl * bev + sum(v * (verhaeltnis(s, g) - 1) * wl * bev for g, v in STEUER.items() if g in A.G)
    hilfe = 10.0 * (1.0 if beziehung(s, "USA") >= 40 else beziehung(s, "USA") / 40)
    reg_ = W.M.D["regionen"]; mt = {m: sum(R["wb"] * R["anteile"].get(m, 0) for R in reg_.values()) for m in MIL}
    erw = sum(mt[m] * (PROFIL[m]["an"] + PROFIL[m]["se"]) for m in MIL) / max(1.0, sum(mt.values()))
    steuern += 60.0 * wl * bev * (erw / getattr(s, "_erwerb0", erw) - 1)
    ein = steuern + hilfe + 0.019 * 1140.0 * wl * bev
    aus = (325.7 - 30.6) * bev + sum(v * (verhaeltnis(s, g) - 1) for g, v in BUDGET.items() if g in A.G)
    if s.erledigt.get("Berufsarmee") == 1: aus += 8.0 * bev
    aus += L.get("kzk_kosten", 0.0)
    for g, mrd in STUFEN_AUSGABEN.items():
        if g in A.G: aus += mrd * stufen(s, g) * bev
    if opt_name(s, "Kernfächer an ultraorthodoxen Schulen") == "volle Förderung": aus += 0.5 * bev
    if getattr(s, "cannabis_ab", None) and s.datum >= s.cannabis_ab: ein += 1.0 * bev
    if gas_foerdert(s): ein += 2.0 * bev
    schuld_mrd = L["schuld"] / 100 * L["bip"]
    aus += schuld_mrd * (L["zins_schnitt"] if schuld_mrd > 0 else 2.0) / 100
    return (aus + mehr - ein) / (1140.0 * wl * bev) * 100

def kosten_schritt(s, g, d):
    """Was ein Schritt des Gesetzes g in Richtung d den Haushalt im Jahr kostet, in Mrd. Schekel (0, wenn er nichts kostet oder
    Geld bringt). Budgets und Steuern ein Zehntel ihres Betrags je Schritt, das Budget der Nachrichtendienste nach seinen Stufen."""
    if g in BUDGET: return 0.1 * BUDGET[g] if d > 0 else 0.0
    if g in STEUER: return 0.1 * STEUER[g] * (s.land["wlage"] / 66.3) * _bev_faktor(s) if d < 0 else 0.0
    return 0.0

def bezahlt(s, g, d):
    """Ein Schritt, der den Haushalt belastet, ist bezahlt, wenn das Defizit des laufenden Jahres mit ihm unter 3 % bleibt. Die
    Regierung rechnet mit dem laufenden Haushalt und nicht mit dem Abschluss des Vorjahrs."""
    k = kosten_schritt(s, g, d)
    return k <= 0 or defizit_laufend(s, k) < 3.0

def jahresende(s):
    """Haushalt, Schuld, Rating und Folge des Defizits."""
    L = s.land
    wl = L["wlage"] / 66.3
    bev = _bev_faktor(s)                                 # v338 (Lücke 215) Einwohner aus den Wahlberechtigten gegen den Start
    # Einnahmen aus dem Spiel (v329, Bank of Israel 2015, Anteile am BIP): Steuern 23,5 % des BIP (268,5 Mrd.) über Einwohner,
    # Wirtschaftslage und Sätze, Zuschüsse aus dem Ausland (Militärhilfe der USA, etwa 10 Mrd.) über die Beziehung,
    # sonstige Einnahmen 1,9 % des BIP
    steuern = 268.5 * wl * bev + sum(v * (verhaeltnis(s, g) - 1) * wl * bev for g, v in STEUER.items() if g in A.G)
    hilfe = 10.0 * (1.0 if beziehung(s, "USA") >= 40 else beziehung(s, "USA") / 40)     # (S) unter 40 wackelt die Hilfe
    sonst = 0.019 * 1140.0 * wl * bev
    # v338 (Lücke 194) Einkommensteuer nach den Erwerbstätigen in den Lebenslagen der Milieus gegen den Start
    reg_ = W.M.D["regionen"]; mt = {m: sum(R["wb"] * R["anteile"].get(m, 0) for R in reg_.values()) for m in MIL}
    erw = sum(mt[m] * (PROFIL[m]["an"] + PROFIL[m]["se"]) for m in MIL) / max(1.0, sum(mt.values()))
    erw0 = s.__dict__.setdefault("_erwerb0", erw)
    steuern += 60.0 * wl * bev * (erw / erw0 - 1)
    ein = steuern + hilfe + sonst
    L["steuern"], L["hilfe_usa"], L["sonstige"] = steuern, hilfe, sonst
    aus = (325.7 - 30.6) * bev + sum(v * (verhaeltnis(s, g) - 1) for g, v in BUDGET.items() if g in A.G)
    if s.erledigt.get("Berufsarmee") == 1: aus += 8.0 * bev   # v338 Sold der Berufsarmee (S)
    aus += L.pop("kzk_kosten", 0.0)   # v338 (Lücke 79)
    # v338 (Abweichung 48, Doc Wirkungen je Gesetz) Pfeile auf Ausgaben und Einnahmen bei Gesetzen mit Stufen (Mrd. je Stufe, S)
    for g, mrd in STUFEN_AUSGABEN.items():
        if g in A.G: aus += mrd * stufen(s, g) * bev
    if opt_name(s, "Kernfächer an ultraorthodoxen Schulen") == "volle Förderung": aus += 0.5 * bev   # volle Förderung kostet (S)
    if getattr(s, "cannabis_ab", None) and s.datum >= s.cannabis_ab: ein += 1.0 * bev; L["einnahmen"] = ein   # Cannabis legal, Steuer (S)
    if gas_foerdert(s): ein += 2.0 * bev; L["einnahmen"] = ein   # Gasrahmen, Förderung bringt Einnahmen (S)
    schuld_mrd = L["schuld"] / 100 * L["bip"]
    L["bip"] = 1140.0 * wl * bev     # v338 (Lücke 215) mit der echten Bevölkerung, real über die Wirtschaftslage
    zinsen = schuld_mrd * (L["zins_schnitt"] if schuld_mrd > 0 else 2.0) / 100   # v338 (Lücke 226) Guthaben des Staates bringt 2 %
    aus += zinsen
    alt_q = L["schuld"]
    L["defizit"] = (aus - ein) / L["bip"] * 100
    L["schuld"] = (schuld_mrd + aus - ein) / L["bip"] * 100
    L["ausgaben"], L["einnahmen"] = aus, ein
    p = 0
    p -= (L["schuld"] > 70) + (L["defizit"] > 3) + (L["wachstum"] < 1) + (L["einsatz"] == "gross") + (max(s.spannung.values()) > 60)
    p += (L["schuld"] < alt_q) + (L["defizit"] < 3) + (L["wachstum"] > 3)
    i = RATING.index(L["rating"])
    if abs(p) >= 4: i += 2 * (1 if p > 0 else -1)
    elif abs(p) >= 2: i += 1 if p > 0 else -1
    L["rating"] = RATING[max(0, min(len(RATING) - 1, i))]
    ziel = RZINS[L["rating"]] + (L["leitzins"] - 2)
    L["zins_schnitt"] += (1 - 0.5 ** 0.25) * (ziel - L["zins_schnitt"])
    s.melde(f"Haushalt {s.datum.year}: Defizit {L['defizit']:.1f} %, Schuld {L['schuld']:.1f} %, Rating {L['rating']}, "
            f"Wachstum {L['wachstum']:.1f} %, Inflation {L['inflation']:.1f} %, Arbeitslos {L['arbeitslos']:.1f} %")
    if L["defizit"] > 3:
        for m in MIL: aerger(s, m, 4.0)      # (Ü) minus 4 % des Originals als Ärger gegen die Regierung
        for q in list(getattr(s, "zufrieden", {}) or {}): s.zufrieden[q] = max(0.0, s.zufrieden[q] - 20)   # v338 (Lücke 54) minus 20 Punkte
    elif L["defizit"] < 0:   # v338 (Lücke 54) Überschuss plus 1 % und plus 20 Punkte (S)
        for m in MIL: freude(s, m, 1.0)
        for q in list(getattr(s, "zufrieden", {}) or {}): s.zufrieden[q] = min(100.0, s.zufrieden[q] + 20)
    s.rating_pflicht = L["defizit"] > 4   # v338 (Lücke 54) Pflicht im nächsten Haushalt

# ---- Soziales, Gesundheit ----
def soziales(s):
    L = s.land
    for m in MIL:
        z = ARMUT0[m]
        for g, r, lage, ziel in ARMUT:
            if g not in A.G: continue
            if ziel is not None and m not in ziel: continue
            a = PROFIL[m][lage] / 100 if lage else 1.0
            z *= verhaeltnis(s, g) ** (r * 0.25 * a)
        # v338 (Lücke 132) mal (Anteil der Arbeitslosen und nicht Erwerbstätigen im Profil des Milieus durch Start) hoch 0,5,
        # nicht erwerbstätig sind Studierende und Jeschiwa (st, Ü), so senken Kernfächer und Kinderbetreuung die Armut
        ne0 = s.__dict__.setdefault("_ne0", {}).setdefault(m, PROFIL[m]["al"] + PROFIL[m]["st"])
        z *= ((PROFIL[m]["al"] + PROFIL[m]["st"]) / ne0) ** 0.5 if ne0 else 1.0
        # Preisaufsicht senkt die Armut nach der Hebelregel (ohne Zusatz, Stufen)
        if "Preisaufsicht für Grundprodukte" in A.G: z *= max(0.1, 1 - ST[""] * stufen(s, "Preisaufsicht für Grundprodukte"))
        s.armut[m] += _h(1) * (z - s.armut[m])
        zg = GEWALT0[m] * (s.armut[m] / ARMUT0[m]) ** 0.5
        if "Polizeibudget" in A.G: zg *= verhaeltnis(s, "Polizeibudget") ** -0.5     # v338 Chalfin und McCrary
        for g, p in GEWALT_STUFEN:
            if g == "Cannabis" and getattr(s, "cannabis_ab", None) and s.datum < s.cannabis_ab: continue   # v338 (Lücke 77) nach 9 Monaten
            if g in A.G: zg *= 1 + p * stufen(s, g)
        s.gewalt[m] += _h(1) * (zg - s.gewalt[m])
    # v338 Zustand von Straßen und Bahn (Start 60, S), Anteil der Erneuerbaren (Start 2 %) und Ausstoß (Start 100, S)
    L.setdefault("infra", 60.0); L.setdefault("erneuerbar", 2.0); L.setdefault("ausstoss", 100.0)
    zi = min(100.0, 60 * verhaeltnis(s, "Straßen und Bahn") ** 0.5); L["infra"] += _h(2) * (zi - L["infra"])
    if A.KLEINE_MIN and "Wissenschaftsbudget" in A.G:   # Nachtrag 4, B3 c, Bestand Forschung wie Straßen und Bahn (wächst und verfällt)
        L.setdefault("forschung", 60.0); zf = min(100.0, 60 * verhaeltnis(s, "Wissenschaftsbudget") ** 0.5); L["forschung"] += _h(2) * (zf - L["forschung"])
    ze = min(60.0, 2.0 * verhaeltnis(s, "Förderung erneuerbarer Energien") ** 1.5 * (1 + 0.1 * (s.datum.year - 2015)))
    L["erneuerbar"] += _h(2) * (ze - L["erneuerbar"])
    za = 100 * (L["wlage"] / 66.3) * (100 - L["erneuerbar"]) / 98
    # v338 (Abweichung 76) Gas ersetzt Kohle und senkt den Ausstoß je Einheit Verbrennung (S 15 %), Kraftstoffsteuer und Kaufsteuer auf
    # Autos senken den Verkehr leicht (Hebelregel leicht, Elastizität 0,1 negativ)
    if gas_foerdert(s): za *= 0.85
    za *= faktor(s, "Kraftstoffsteuer", -1, "leicht") * faktor(s, "Kaufsteuer auf Autos", -1, "leicht")
    L["ausstoss"] += _h(1) * (za - L["ausstoss"])
    if s.erledigt.get("Berufsarmee") == 1: L["welt"] += 0.5 * WOCHE / 52   # mehr Arbeitskräfte (S)
    # v338 (Lücke 46) Aufklärung folgt dem Budget der Nachrichtendienste, Lücke halbiert sich in 2 Jahren, Ziel 70 mal Wurzel aus
    # Budget durch 7 Mrd. (S)
    g = "Budget der Nachrichtendienste"
    if g in A.G:
        za = 70 * verhaeltnis(s, g) ** 0.5   # Änderung 151, Betrag statt drei Stufen (echt 7,5 Mrd. 2016, 8,6 Mrd. geplant für 2018)
        # v338 (Abweichung 48) Befugnisse ohne Erlaubnis heben die Aufklärung leicht (je Stufe 2,5 %, Hebelregel)
        if "Befugnisse von Polizei und Sicherheitsdienst" in A.G: za *= faktor(s, "Befugnisse von Polizei und Sicherheitsdienst", 1, "leicht")
        za = min(100.0, za); L["aufklaerung"] += _h(2) * (za - L["aufklaerung"])
    # v338 (Lücke 75) Versorgung nach Bedarf, mehr Rentner brauchen mehr (Anteil der Rentner 2015 durch jetzt hoch 0,5, S)
    # v338 (Abweichung 75, Doc Versorgung) Budget je Bedarf, Bedarf ist Einwohner plus 2 mal Rentner. Das Budget zählt schon je
    # Einwohner, also mal Einwohner durch Bedarf gegen den Start. Rentneranteil nach den Wahlberechtigten der Milieus
    reg_ = W.M.D["regionen"]; mt = {m: sum(R["wb"] * R["anteile"].get(m, 0) for R in reg_.values()) for m in MIL}
    re_jetzt = sum(mt[m] * PROFIL[m]["re"] / 100 for m in MIL) / max(1.0, sum(mt.values()))
    re0 = getattr(s, "_re0", None) or re_jetzt; s._re0 = re0
    je_bedarf = verhaeltnis(s, "Gesundheitsbudget") * (1 + 2 * re0) / (1 + 2 * re_jetzt)
    zv = min(100.0, 60 * je_bedarf ** 0.25 * verhaeltnis(s, "Zuzahlungen") ** -0.1)
    if L["einsatz"] == "gross": zv -= 10
    L["versorgung"] += _h(1) * (zv - L["versorgung"])
    L["trend"] += 0.2 * (9.9 - L["trend"]) / 9.9 / 52
    for m in MIL:
        zl = LEBEN0[m] + L["trend"] + 0.2 * (L["versorgung"] - 60) - 0.05 * (s.armut[m] - ARMUT0[m])
        s.leben[m] += _h(4) * (zl - s.leben[m])

# ---- Sicherheit ----
def _abkling(liste, jahre=1.0):
    for r in liste: r[0] *= 0.5 ** (WOCHE / jahre)
    liste[:] = [r for r in liste if abs(r[0]) > 0.05]

def _bremse(s, e):
    """Bremsen und Beschleuniger beim Aufrüsten (Doc Zwischenfälle). v338 (Lücke 168) Verteidigungsbudget leicht auch in Judäa und
    Samaria, dieselben Bremsen gelten beim Wiederaufbau."""
    ab = s.status["atomabkommen"]; bez_aj = beziehung(s, "Ägypten und Jordanien")
    brems = 1.0
    if e in ("Hisbollah", "Iran") and kzk(s): brems *= 1 - 0.5 * s.land["aufklaerung"] / 100
    if e in ("Hamas", "Hisbollah"):
        iran = bedrohung(s, "Iran")
        if iran > 75: brems *= 1 + (iran - 75) / 25
        if ab: brems *= 1.25
    if e in ("Hamas", "Hisbollah", "Judäa und Samaria"): brems *= (verhaeltnis(s, "Verteidigungsbudget") ** -0.1)
    if e == "Hamas":
        brems *= {"öffnen": 1.25, "vollständig": 0.9}.get(opt_name(s, "Abriegelung von Gaza"), 1.0)   # v338 (Lücke 48)
        if bez_aj < 20: brems *= 1 + (20 - bez_aj) / 20
        if bez_aj > 55: brems *= 1 - (bez_aj - 55) / 90
    return brems

def sicherheit(s, rnd):
    for e in s.bedrohung.values(): _abkling(e["reize"])
    for e in s.beziehung.values(): _abkling(e["reize"])
    ab = s.status["atomabkommen"]; bez_aj = beziehung(s, "Ägypten und Jordanien")
    # 159 (BD) Aufbau der Hamas geeicht, 0,065 statt 0,12 je Woche (S), damit sie die Sollstärke 52 meist um 2021 erreicht.
    # 231 (Folgeauftrag zu v25, neu geeicht, unkritisch, eingeschaltet, Frage). Mit dem heutigen Stand erreichte sie die Sollstärke mit
    # 0,065 schon 2019 und 2020, der Überfall kam 2021 und 2022. Proben bis Mitte 2024 mit je 16 Läufen, 0,055 Sollstärke meist 2020,
    # Überfall 2022 und 2023, 0,045 Sollstärke 2021 bis 2022, Überfall erst ab 2023 und in 11 von 16 Läufen nicht bis Mitte 2024. Mit 0,05
    # gemessen (v246) kippt die Prüfung der Startwahl (Mittel rechts 48,94 statt 49,03, Anspruch ab 49, ein Lauf weicht eine Woche nach
    # der Wahl ab). Entscheidung von Pascal im Folgeauftrag zu v26, 231 ja, zusammen mit EC, IM STANDARD 0,05
    for e, a in (("Hamas", 0.12 if "ueberfall_zustand" in os.environ.get("KT_AUS", "") else float(os.environ.get("KT_HAMAS_A", "0.05"))), ("Hisbollah", 0.12), ("Iran", 0.54), ("Judäa und Samaria", 0.6)):
        b = s.bedrohung[e]
        if e == "Iran" and ab and s.datum < datetime.date(2025, 10, 18): continue   # v338 (Lücke 47) Stillstand bis Oktober 2025
        E_k = gegen(s, e)
        if E_k and E_k["umfang"] == "Kontrolle" and E_k["ziel"] == e: continue   # v338 (Lücke 114) unter Kontrolle kein Aufrüsten
        if e == "Hisbollah" and s.status.get("syrien") == "nach dem Bürgerkrieg": a_e = 0.5   # Landweg fällt nach dem Sturz Assads
        else: a_e = 1.0
        rote = reize_summe(b["reize"], nur_rot=True)   # v338 (Befund 98) ohne Stapeln desselben Auslösers
        rueck = {"Judäa und Samaria": 0.5, "Hamas": 0.75}.get(e)
        rueck = 1.0 if rueck is None else min(1.0, rueck + (1 - rueck) * rote / 15)
        brems = _bremse(s, e)
        b["basis"] += a * a_e * rueck * (100 - b["basis"]) / 100 * brems
        if e == "Judäa und Samaria":
            b["basis"] -= 0.836 * s.land["aufklaerung"] / 70 * b["basis"] / 100
        b["basis"] = max(0.0, min(100.0, b["basis"]))
    zwischenfaelle(s, rnd)
    einsatz(s, rnd); einheit_pruefen(s)

def _anlass(s, staerke, ziel, rakete=False, welle=False, grund=None, tote=None):
    if staerke >= 20:   # 322 nicht mehr immer die Todesstrafe, und auch nach Raketen
        from . import themen; themen.nach_anschlag(s, random.Random(f"{s.datum}|{ziel}|{s.__dict__.get('startwert', 0)}|antwort"), ziel, 4 * (1 if staerke < 50 else 2))
    # v338 (Lücke 258, Doc Sicherheitslage) jeder Zwischenfall setzt seine Stärke als Reiz, Raketen über die Abwehr. Die Regel
    # stärkster Reiz voll, jeder weitere ein Viertel (regionen) verhindert das Stapeln
    if staerke > 0: lage_reiz(s, ziel, staerke, rakete=rakete, welle=welle)
    """Zwischenfall auf der Skala des Anlasses merken (Stärke 0 bis 100, letzte 4 Wochen) und die Stimmung auf Sicherheit
    Richtung harte Linie schieben (Strömungen und Ereignisse). Ärger gegen die Regierung gibt es nur über ihre Antwort (v325)."""
    s.anlaesse.append([s.datum, ziel, staerke, welle, {"art": "rakete" if rakete else "welle" if welle else "anschlag", "grund": grund, "tote": tote}])   # 153, 158 was geschah und ob es eine Vergeltung ist
    k = ("stimmung", ziel)
    if staerke >= 20 and not (s.sperre.get(k) and s.datum < s.sperre[k]):
        s.sperre[k] = s.datum + datetime.timedelta(weeks=4)
        s.stimmung.append([{1: 5, 2: 15, 3: 30}[1 if staerke < 50 else (2 if staerke < 100 else 3)], 0.0])
        # v338 (Lücke 213, Doc Strömungen) ein Anschlag schiebt auch Richtung Ordnung, ein Drittel davon (S)
        from . import milieus as _MI; _MI.stroemung(s, "F", {1: 2, 2: 5, 3: 10}[1 if staerke < 50 else (2 if staerke < 100 else 3)])

def anlass_seit(s, ziel, wochen):
    grenze = s.datum - datetime.timedelta(weeks=wochen)
    return max([a[2] for a in s.anlaesse if a[1] == ziel and a[0] > grenze] or [0.0])

def schwere_wort(a): return "leicht" if a <= 25 else "mittel" if a <= 45 else "schwer"   # 160 eine Skala für alle Anzeigen
def anlass(s, ziel):
    """Höchste Stärke der letzten vier Wochen plus 5 je weiterem Zwischenfall ab Stärke 20, höchstens 100.
    v338 (Entscheidung vom 4. Dezember 2026) eine Anschlagswelle stapelt sich nicht. Die Stärke einer Woche kleiner Anschläge
    enthält ihre Zahl schon über den Logarithmus, weitere Wochen derselben Welle zählen deshalb nicht noch einmal +5. Das +5 gilt
    für eigene Ereignisse (großer Anschlag, Raketenrunde)."""
    grenze = s.datum - datetime.timedelta(weeks=4)
    # 159 (Berichtigung). Was während eines Einsatzes gegen dieses Ziel geschah (seine Vergeltung), ist nach dessen Ende kein Anlass
    # für den nächsten Einsatz. Vorher begann eine Woche nach dem Ende eines Einsatzes der nächste, der Anlass waren die Raketen
    # der Vergeltung (Lauf 0, 2018, vier Einsätze in Folge bis zum großen). Schalter KT_AUS=anlass_ende
    ab = (getattr(s, "anlass_ab", None) or {}).get(ziel) if "anlass_ende" not in os.environ.get("KT_AUS", "") else None
    if ab and ab > grenze: grenze = ab
    al = sorted([a for a in s.anlaesse if a[1] == ziel and a[0] > grenze], key=lambda a: -a[2])
    if not al: return 0.0
    return min(100.0, al[0][2] + 5 * len([a for a in al[1:] if a[2] >= 20 and not (len(a) > 3 and a[3])]))

def _wichtig(s, a, w):
    try:
        from . import wichtigkeit; wichtigkeit.anlass(s, a, w)
    except AttributeError: pass

def _anschlag_aerger(s, staerke, ort, rakete=False, welle=False, grund=None):
    tote = None
    if not rakete:   # 29 Tote nur für die Anzeige, mit eigenem Zufall, der Ablauf des Spiels bleibt gleich
        r = random.Random(f"{s.datum}|{ort}|{s.monatsbilanz.get('anschlaege', 0)}")
        tote = r.randint(0, max(1, round((staerke - 8) / 4))); s.monatsbilanz["tote"] = s.monatsbilanz.get("tote", 0) + tote
    _wichtig(s, "S", 0.004 * staerke)   # v337 (Lücke 6) Anschlag oder Rakete, Stärke 100 hebt Sicherheit um 0,4 (S)
    return _anlass(s, staerke, ort, rakete, welle, grund, tote)

def _alt_aerger(s, staerke, ort):
    """Ärger gegen die Regierung nach Stärke des Ereignisses, 2,5 bis 15 (Laune und Tempo).
    (Ü) Stärke 10 bis 100 linear auf 2,5 bis 15. Kleine Anschläge (Stärke 10) zählen nur in der Monatsbilanz,
    Wellen und Runden höchstens einmal in 4 Wochen je Einheit."""
    if staerke <= 10: return
    k = ("aerger", ort)
    if staerke < 50 and s.sperre.get(k) and s.datum < s.sperre[k]: return
    s.sperre[k] = s.datum + datetime.timedelta(weeks=4)
    w = 2.5 + (min(staerke, 100) - 10) / 90 * 12.5
    for m in MIL:
        if m == "Arabische Bürger": continue
        aerger(s, m, w)

# ---- Änderung 151 (Entscheidung AY 3 von Pascal, 7. Dezember 2026) Zurückhalten ----
# Was eine Einheit aufbaut (Fähigkeit, die Basis der Bedrohung), ist getrennt von dem, was sie sichtbar tut (Aktivität, also Wellen,
# Raketen und eigene Raketenrunden). Wer einen großen Schlag vorbereitet, fährt die sichtbare Aktivität zurück. Das senkt die
# Aufmerksamkeit Israels und damit die Wirkung der Aufklärung gegen genau diese Einheit. Gilt für alle Einheiten gleich. Vorbild, die
# Hamas hielt sich im August 2022 und im Mai 2023 aus den Runden des Islamischen Dschihad heraus, Israel hielt sie für abgeschreckt.
# Es entsteht dadurch kein zusätzlicher Schlag, vorbereitet wird nur, was ohnehin kommt (Gegenprobe Hisbollah 2015 bis 2023).
# 159 (BC und BD, von Pascal entschieden, Werte S). Sollstärke, ab der eine Einheit einen großen Überfall vorbereitet. Darunter baut
# sie still auf (Doc, 2015 hielt die Hamas still und rüstete auf), darüber bereitet sie zwei Jahre vor und schlägt zu, sobald sie stark
# genug ist. Kein Datum. Zum Start nur die Hamas (Ü, Aufbau nach dem Krieg 2014, Plan nach dem Mai 2021, Überfall Oktober 2023)
UEB_SOLL = {"Hamas": float(os.environ.get("KT_SOLL", "52"))}
# 167 (BS, von Pascal entschieden, Wert S). Auch die Hisbollah hat eine Sollstärke und bereitet darüber einen Überfall vor (Vorbild der
# Plan der Radwan-Einheit zur Eroberung Galiläas, die Tunnel dafür deckte Israel im Dezember 2018 auf). Darunter hält sie still, wie
# an der Nordgrenze 2006 bis 2023. Gegenprobe kein Krieg mit der Hisbollah 2015 bis 2023. Schalter KT_AUS=soll_hisbollah
if "soll_hisbollah" not in os.environ.get("KT_AUS", ""): UEB_SOLL["Hisbollah"] = float(os.environ.get("KT_SOLL_H", "70"))
UEB_VERLUST = 0.3    # (S) Anteil der Fähigkeit, den ein aufgedeckter Plan kostet
AKT_ZURUECK = 0.25   # (S) Anteil der sichtbaren Aktivität während der Vorbereitung
TARNUNG = 0.75       # (S) Wirkung der Aufklärung gegen eine Einheit, die sich zurückhält
VORB_WOCHEN = 26     # (S) Vorbereitung eines großen Anschlags
def haelt_zurueck(s, e):
    import os
    b = s.bedrohung.get(e) or {}
    if "zurueckhalten" in os.environ.get("KT_AUS", ""): return False
    # 159 (BD). Eine Einheit mit Sollstärke hält auch still, solange sie darunter liegt und neu aufbaut
    if e in UEB_SOLL and b.get("basis", 0.0) < UEB_SOLL[e] and "ueberfall_zustand" not in os.environ.get("KT_AUS", ""): return True
    return bool(b.get("vorb")) or bool(b.get("vorb_bis") and s.datum < b["vorb_bis"])
def aufklaerung_gegen(s, e): return s.land["aufklaerung"] * (TARNUNG if haelt_zurueck(s, e) else 1.0)

def zwischenfaelle(s, rnd):
    import os
    aufk = s.land["aufklaerung"] / 100
    _zur = "zurueckhalten" not in os.environ.get("KT_AUS", "")
    for e in ("Judäa und Samaria", "Hamas", "Hisbollah"):
        B = bedrohung(s, e); akt = AKT_ZURUECK if haelt_zurueck(s, e) else 1.0
        if e == "Judäa und Samaria" or B >= 55:
            q = (B - 25) if e == "Judäa und Samaria" else (B - 55)
            if q > 0:
                x = (0.006 * q * q * (1 - aufk / 2) + 4 * 0.0004 * q * q * (1 - 0.8 * aufk)) * akt
                st = 10 if x < 1 else min(30, 10 * (1 + math.log2(x)))
                if x >= 1 or rnd.random() < x:
                    s.monatsbilanz["anschlaege"] += 1; _anschlag_aerger(s, st, e, welle=True)
                    if st > 10: s.melde(f"Anschlagswelle {e}, Stärke {st:.0f}")
        if True:
            gross = s.sperre.get(("gross", e)); be = s.bedrohung[e]; jetzt = False
            if be.get("geplant"):
                if s.datum >= be["vorb_bis"]: jetzt = True; be.pop("geplant", None); be.pop("vorb_bis", None)
            elif e in UEB_SOLL and haelt_zurueck(s, e) and "soll_hisbollah" not in os.environ.get("KT_AUS", ""):
                pass   # 167 (BS). Eine Einheit mit Sollstärke, die stillhält (Aufbau oder Vorbereitung des Überfalls), beschließt keinen großen Anschlag
            elif (not gross or s.datum >= gross) and B > 40 and rnd.random() < 0.01 * (B - 40) / 52:
                # der Entschluss fällt wie bisher, der Schlag kommt nach der Vorbereitung, in der sich die Einheit zurückhält
                if _zur: be["geplant"] = True; be["vorb_bis"] = s.datum + datetime.timedelta(weeks=VORB_WOCHEN)
                else: jetzt = True
            if jetzt:
                st = 50 + 50 * min(1.0, max(0.0, (B - 40) / 60)) * rnd.random()
                durch = max(0.0, min(0.9, (s.land["aufklaerung"] * (TARNUNG if _zur else 1.0) - (B - 55)) / 100))
                if rnd.random() < durch:
                    # v338 (Lücke 149) Freude 0,1 mal Stärke, halbiert in 3 Wochen
                    _ANS.sicherheit(s, "vereitelt"); s.melde(f"Großer Anschlag vereitelt ({e})"); [s.reize.append([m, 0.1 * st, "regierung", 0.0, 3 / 52]) for m in MIL if m != "Arabische Bürger"]
                else:
                    s.melde(f"Großer Anschlag ({e}), Stärke {st:.0f}"); _anschlag_aerger(s, st, e)
                    # Versagen (v326): ein großer Anschlag hätte verhindert werden müssen, Ärger 0,15 mal Stärke gegen die Regierung,
                    # Halbierung in einem Jahr, unabhängig von der Antwort
                    for m in MIL:
                        if m != "Arabische Bürger": s.reize.append([m, -0.15 * st, "regierung", 0.0, 1.0])
                    s.versagen_bis = s.datum + datetime.timedelta(days=365)
                s.sperre[("gross", e)] = s.datum + datetime.timedelta(days=730); s.bedrohung[e]["basis"] *= 0.8
    s.runde = getattr(s, "runde", {})
    for e, schw in (("Hamas", 45), ("Hisbollah", 65)):
        E = gegen(s, e)
        if E and E["umfang"] == "Kontrolle" and E["ziel"] == e: s.runde[e] = 0; continue   # v338 (Lücke 115) unter Kontrolle keine Raketen
        B = bedrohung(s, e); akt = AKT_ZURUECK if haelt_zurueck(s, e) else 1.0
        # v338 (Lücke 200) je Woche höchstens eine Rakete je Einheit, eine laufende Runde oder zweite Front ersetzt die leichte
        if (B >= 55 or e == "Hamas") and not s.runde.get(e) and not (e == "Hisbollah" and s.status.get("zweite_front")):
            if rnd.random() < 0.006 * B * akt:   # v338 (Abweichung 47) leichte Rakete mit Stärke 5
                s.monatsbilanz["raketen"] = s.monatsbilanz.get("raketen", 0) + 1; _anschlag_aerger(s, 5, e, rakete=True); continue
        # v338 (Lücke 47) eine Runde hält mit Chance 50 % je Woche an, höchstens 4 Wochen, außer Israel antwortet. Die zweite Front
        # der Hisbollah nach dem Überfall hat keine Grenze, sie endet erst mit einem Angriff auf die Hisbollah oder dem Ende in Gaza
        zweite = e == "Hisbollah" and s.status.get("zweite_front")
        if zweite:
            if (E and E["ziel"] == "Hisbollah") or not (E and E["ziel"] == "Hamas" and E["umfang"] in ("groß", "Kontrolle")):
                if s.status.get("zweite_front_lief"): s.status["zweite_front"] = False; s.melde("Die zweite Front der Hisbollah endet")
            else:
                s.status["zweite_front_lief"] = True; _anschlag_aerger(s, 0.6 * B, e, rakete=True); continue
        r = s.runde.get(e, 0)
        if r:
            if (E and E["ziel"] == e) or r >= 4 or rnd.random() >= 0.5: s.runde[e] = 0
            else: s.runde[e] = r + 1; _anschlag_aerger(s, 0.6 * B, e, rakete=True)
            continue
        if B > schw and rnd.random() < 0.4 * (B - schw) / 52 * akt:
            s.melde(f"Raketenrunde {e}, Stärke {0.6 * B:.0f}"); _anschlag_aerger(s, 0.6 * B, e, rakete=True); s.runde[e] = 1
    # Huthis, leichte Raketen 0,5 je Woche, solange ein großer Einsatz in Gaza oder gegen den Iran läuft, zählen beim Iran
    if E and E["umfang"] in ("groß", "Kontrolle") and E["ziel"] in ("Hamas", "Iran") and s.status.get("okt7") and rnd.random() < 0.5:
        s.monatsbilanz["raketen"] = s.monatsbilanz.get("raketen", 0) + 1; _anschlag_aerger(s, 5, "Iran", rakete=True)
    # Grenzanschläge bei Ägypten und Jordanien unter 20 (Ü über den Sinai der Hamas zugerechnet, S)
    bez = beziehung(s, "Ägypten und Jordanien")
    # v338 (Abweichung 47) Druck x = 0,005 mal (20 minus Beziehung), unter 1 mit Chance x Stärke 10, ab 1 jede Woche 10 mal (1 plus log2 x)
    x = 0.005 * (20 - bez) if bez < 20 else 0.0
    if x > 0 and (x >= 1 or rnd.random() < x):
        st = 10 if x < 1 else min(30, 10 * (1 + math.log2(x)))
        s.monatsbilanz["anschlaege"] += 1; _anschlag_aerger(s, st, "Hamas"); s.melde("Anschlag an der Grenze zu Ägypten oder Jordanien")

# ---- Innere Spannung, Proteste, Unruhen ----
UNRUHE_EMP = float(os.environ.get("KT_UNRUHE_EMP", "1.0"))   # 281
def spannung(s, L):
    import os
    frisch = "spannung_frisch" not in os.environ.get("KT_AUS", "")
    if frisch:
        # v338 (Befund 98, Vorschlag) der Anstieg der Bedrohung aus Judäa und Samaria ist ein frischer Reiz bei den arabischen Bürgern,
        # 0,5 Ärger gegen die Regierung je Punkt Anstieg, statt des Stands minus 35
        # Gezählt wird nur ein Anstieg über die Marke des letzten Reizes, die Marke sinkt mit dem Stand und halbiert den Abstand
        # in einem Jahr (Ü), sonst zählte jedes Auf und Ab erneut
        # Er wirkt nur auf die Spannung, nicht auf die Laune, gezählt wird der Anstieg über eine Marke, die mit dem Stand sinkt und den
        # Abstand in einem Jahr halbiert (Ü), sonst zählte jedes Auf und Ab erneut
        b_js = bedrohung(s, "Judäa und Samaria"); b0 = s.__dict__.setdefault("bedrohung_js_vorher", b_js)
        sr = s.__dict__.setdefault("spannung_js", [])
        if b_js > b0: sr.append([s.datum, 0.5 * (b_js - b0)]); b0 = b_js
        else: b0 = b_js + (b0 - b_js) * 0.5 ** (1 / 52)
        s.bedrohung_js_vorher = b0
        sr[:] = [x for x in sr if (s.datum - x[0]).days < 91]
    for m in MIL:
        an = W.M.D["anteile"][m]
        if frisch:
            # v338 (Befund 98, Vorschlag) nur frischer Ärger der letzten 3 Monate wie beim Auslöser von Protesten, alter Ärger wirkt nur
            # noch über die Laune bei der Wahl, die Beteiligung und die Anteile
            aerg = sum(-r[1] for r in s.reize if r[0] == m and r[1] < 0 and r[2] == "regierung" and (r[3] if len(r) > 3 else 0) < 0.25)
            fr = sum(r[1] for r in s.reize if r[0] == m and r[1] > 0 and r[2] == "regierung" and (r[3] if len(r) > 3 else 0) < 0.25)
            if m == "Arabische Bürger": aerg += sum(x[1] for x in s.spannung_js)
            # 281 (Pascal, 31. Dezember 2026, unter einer rechten Regierung gibt es für die arabischen Bürger genug Gründe für Unruhen, radikaler
            # an der Urne macht das nicht) Straße und Wahl sind zweierlei. Frischer Ärger wird umso eher zu Gewalt, je empörter das Milieu ist,
            # bei voller Empörung UNRUHE_EMP mal so stark dazu (S). Ohne frischen Anlass bleibt es auch bei Empörung ruhig
            v = (an["kompr"] + an.get("boykott", 0)) * 100 + 1.5 * aerg * (1.0 + UNRUHE_EMP * (getattr(s, "empoerung", None) or {}).get(m, 0.0) / 100.0) - fr
            v += spannung_gesetze(s).get(m, 0.0)
            s.spannung[m] = max(0.0, v); continue
        # v338 (Befund 98, Entscheidung vom 3. Dezember 2026) nur Ärger und Freude gegen die Regierung, wie beim Auslöser von Protesten
        aerg = sum(-r[1] * 0.5 ** ((r[3] if len(r) > 3 else 0) / 1.0) for r in s.reize if r[0] == m and r[1] < 0 and r[2] == "regierung")
        fr = sum(r[1] * 0.5 ** ((r[3] if len(r) > 3 else 0) / 1.0) for r in s.reize if r[0] == m and r[1] > 0 and r[2] == "regierung")
        v = (an["kompr"] + an.get("boykott", 0)) * 100 + 1.5 * aerg - fr
        if m == "Arabische Bürger": v += bedrohung(s, "Judäa und Samaria") - 35
        v += spannung_gesetze(s).get(m, 0.0)   # v338 (Lücke 48)
        s.spannung[m] = max(0.0, v)

_PROTEST_DECKEL = "protest_deckel" not in (os.environ.get("KT_AUS") or "").split(","); PROTEST_DECKEL = 10.0   # 220 (DQ, Entscheidung im Folgeauftrag zu v24, im Standard nach Punkt A, S), aus mit KT_AUS=protest_deckel
DEMO_EMP = float(os.environ.get("KT_DEMO_EMP", "1.0"))   # 281, 0 wie vorher
def proteste(s, rnd):
    for m in MIL:
        # 281 (Pascal, 31. Dezember 2026, „ein Ben Gvir bringt auch deine Oma zur Demo“) Sonst demonstrieren Prinzipientreue und Kompromisslose, mit
        # der Empörung kommen auch die Pragmatischen dazu
        an = W.M.D["anteile"][m]; hart = an["prinz"] + an["kompr"] + DEMO_EMP * an["prag"] * (getattr(s, "empoerung", None) or {}).get(m, 0.0) / 100.0
        aerg = sum(-r[1] for r in s.reize if r[0] == m and r[1] < 0 and len(r) > 5 and r[5] == "beschluss" and r[3] < 0.25)   # frischer Ärger aus Beschlüssen (Doc), v337 nur Beschlüsse
        # v338 (Lücke 79) auch Drohungen gegen ein Kerninteresse lösen Proteste aus, als Ärger mit der Empörungsstärke (5 je Punkt Drohung)
        aerg += sum(-r[1] * 10 for r in s.reize if r[0] == m and r[2] == "anteile" and r[1] < 0 and len(r) > 3 and r[3] < 0.25)
        k = ("gesetz", m)
        if k in s.proteste:
            if aerg <= 5: del s.proteste[k]; s.melde(f"Protest {m} endet"); continue
            # v338 (Lücke 256) sofort zu Ende, wenn das Gesetz zurückgenommen wird
            pg = (getattr(s, "protest_gesetz", {}) or {}).get(k)
            if pg and pg[0] in A.G and (stufen(s, pg[0]) - pg[2]) * pg[1] < 0:
                del s.proteste[k]; s.melde(f"Protest {m} endet, {pg[0]} ist zurückgenommen"); continue
            g_p = (getattr(s, "letzter_aerger", {}) or {}).get(m, (None,))[0]
            if g_p in A.G: from . import themen as _THP; _THP.setze_thema(s, g_p, "Protest", 1)   # v338 (Lücke 72) Thema so lange wie der Protest
            # Partner mit dem Milieu als Zielmilieu werden unzufriedener, 2 je Woche (v329, S)
            for f in (s.regierung.get("koalition") or ())[1:]:
                if m in A.ZIEL.get(_V.HAUPT[f], []) and f in getattr(s, "zufrieden", {}):
                    # Frage DQ (Vorschlag, Standard aus, KT_AN=protest_deckel). Ein Protest kostet einen Partner höchstens
                    # PROTEST_DECKEL Punkte (S), wie 216 einmal je Fall statt Woche für Woche
                    if _PROTEST_DECKEL:
                        pa_ = s.__dict__.setdefault("protest_abzug", {}); e_ = pa_.get((k, f))
                        if e_ is None or e_[1] != s.proteste[k]: e_ = pa_[(k, f)] = [0.0, s.proteste[k]]
                        if e_[0] >= PROTEST_DECKEL: continue
                        e_[0] += 2
                    s.zufrieden[f] -= 2
            continue
        if aerg > 5 and rnd.random() < 0.02 * (aerg - 5) * ORG[m] * hart / 0.4:
            gr_ = aerg * hart / max(0.01, an["prinz"] + an["kompr"])   # 281 mit den Pragmatischen wird die Demo größer
            st_ = 1 if gr_ < 15 else (2 if gr_ < 30 else 3)   # v338 (Lücke 79) Größe 1 bis 3 nach Ärger (S)
            s.protest_stufe = getattr(s, "protest_stufe", {}); s.protest_stufe[k] = st_
            s.proteste[k] = s.datum; s.melde(f"Protest {m} (Ärger {aerg:.0f}, Stufe {st_})" + (", Generalstreik und Verweigerung" if st_ == 3 and m == "Säkulares Zentrum" else ""))
            g = (getattr(s, "letzter_aerger", {}) or {}).get(m, (None,))[0]
            d_g = (getattr(s, "letzter_aerger", {}) or {}).get(m, (None, 0))[1]
            if g in A.G: s.__dict__.setdefault("protest_gesetz", {})[k] = (g, d_g, stufen(s, g))   # v338 (Lücke 256)
            ax = next(iter(A.G[g]["achsen"]), None) if g in A.G and A.G[g]["achsen"] else None
            if ax: _wichtig(s, ax, 0.1)   # v337 (Lücke 6) Protest hebt die Achse seines Gesetzes (S)
            if ax in ("R", "N", "F"): from . import milieus as _MI; _MI.polarisierung(s, ax, 3)   # v338 (Lücke 27) Streit polarisiert (S)
        sp = s.spannung[m]
        if m in getattr(s, "unruhen", {}): continue
        # v338 (Befund 98, Entscheidung vom 3. Dezember 2026) nach dem Ende von Unruhen 6 Monate Pause für das Milieu (Ü, wie bei Kennzahlen)
        if s.datum < getattr(s, "unruhe_pause", {}).get(m, s.datum): continue
        if sp > 70 and rnd.random() < (sp - 70) / 30 * 0.25 * GEWALTNEIGUNG[m]:
            unruhen_beginnen(s, m, rnd)

def woche(s, rnd):
    regionen(s); armee(s); wirtschaft(s); soziales(s); lebenslagen(s); sicherheit(s, rnd); proteste_kennzahlen(s, rnd); gewalt_innen(s, rnd); spannung(s, None); proteste(s, rnd); unruhen_woche(s); gewalt_wichtigkeit(s); generalstreik(s); kzk_kosten(s, rnd); grundwert_usa(s); gas_beziehung(s)
    if s.datum.month in (1, 4, 7, 10) and s.datum.day <= 7: quartal(s)
    if s.datum.month == 12 and s.datum.day > 24: jahresende(s)

# ---- Militäreinsatz (Verteidigung) ----
WERTE = {"Zurückhaltung": (60, -10, -60, -85), "begrenzt": (100, 60, 40, -60), "groß": (140, 140, 65, -10),
         "Kontrolle": (180, 150, 110, 80)}   # v338 (Lücke 45) Kontrolle nur für Gaza und den Libanon
# 166 (BL, von Pascal entschieden, Werte S). Eine rechte Regierung beantwortet eine Raketenrunde mittlerer Stärke mit einer Waffenruhe.
# Der Likud (Sicherheit 65) hält bis etwa Anlass 34 zurück, wählt bis etwa 49 begrenzt und darüber groß. Dafür reichen die Werte der
# Zurückhaltung allein nicht (jede Partei nimmt die nächstgelegene Option, bei 30 lag begrenzt mit 60 fast auf dem Likud), geändert
# sind vier Werte: Zurückhaltung bei 30 und 50 von −10 und −60 auf 55 und −20, begrenzt bei 30 und 50 von 60 und 40 auf 100 und 60.
# Vorbild 2018 und 2019, etwa zehn Runden endeten mit einer Waffenruhe. Yisrael Beiteinu (75) will ab Anlass 31 begrenzt und das
# Jüdische Heim (80) immer, daher der Ärger aus 158. Schalter KT_AUS=waffenruhe_mitte
if "waffenruhe_mitte" not in os.environ.get("KT_AUS", ""):
    WERTE["Zurückhaltung"] = (60, 55, -20, -85); WERTE["begrenzt"] = (100, 100, 60, -60)
# v338 (Lücke 45) Erwartete Verluste je Woche nach Ziel und Umfang (S, nach der Tabelle 2006 bis 2014), gewürfelt
VERLUSTE = {("Hamas", "begrenzt"): 0.5, ("Hamas", "groß"): 10, ("Hamas", "Kontrolle"): 3, ("Hisbollah", "begrenzt"): 1,
            ("Hisbollah", "groß"): 25, ("Hisbollah", "Kontrolle"): 2, ("Judäa und Samaria", "begrenzt"): 0.3,
            ("Judäa und Samaria", "groß"): 3, ("Iran", "begrenzt"): 0.2, ("Iran", "groß"): 1,
            # v338 (Abweichung 78, Doc 3514) Krieg mit Ägypten und Jordanien in der Größenordnung von 1973 (etwa 2.700 Tote in
            # knapp drei Wochen, S je Woche groß 900, begrenzt 100)
            ("Ägypten und Jordanien", "begrenzt"): 100, ("Ägypten und Jordanien", "groß"): 900}   # v331: groß kippt beim Likud erst ab etwa 45   # Stärke 0, 30, 50, 100
STAERKEN = (0, 30, 50, 100)
def wert_option(o, a):
    w = WERTE[o]
    for i in range(3):
        if a <= STAERKEN[i + 1]:
            t = (a - STAERKEN[i]) / (STAERKEN[i + 1] - STAERKEN[i]); return w[i] + t * (w[i + 1] - w[i])
    return w[-1]

def _verteidiger(s):
    h = (s.regierung.get("ressorts") or {}).get("Verteidigung")
    koal = s.regierung.get("koalition") or ()
    return h or (koal[0] if koal else None)

def kzk(s):
    """Kampf zwischen den Kriegen gegen Hisbollah und Iran ab Bedrohung 50, außer die Partei steht klar Richtung Verhandlungslösung."""
    f = _verteidiger(s)
    if not f or s.land["aufklaerung"] <= 60: return False
    if SP.fuehrt(f): return dauerbefehl(s, f)
    return A.POS[_V.HAUPT[f]]["S"] > -20

def dauerbefehl(s, f):
    """Verdeckte Einsätze und der Kampf zwischen den Kriegen laufen als Dauerbefehl. Beim Spieler gilt, was er festgelegt hat, ohne
    Festlegung dieselbe Regel nach der Position wie beim Computer (Vorschlag)."""
    x = (getattr(s, "dauerbefehle", None) or {}).get(SP.fuehrt(f))
    return x if x is not None else A.POS[_V.HAUPT[f]]["S"] >= -20

# 57 (Pascal, 31. Dezember 2026) Mehrere Einsätze zugleich, je Gegner einer. s.einsaetze hält alle, s.einsatz den schwersten (für alles, was nur
# wissen will, ob Krieg ist). Kosten, Verluste und die Last für die Armee addieren sich, ab dem zweiten großen Einsatz um die Hälfte mehr
LAST = {"begrenzt": 0, "Kontrolle": 1, "groß": 2}; LAST_MEHR = 0.5
def einsaetze(s):
    l = s.__dict__.get("einsaetze")
    if l is None: l = s.einsaetze = [s.einsatz] if getattr(s, "einsatz", None) else []
    if not l and getattr(s, "einsatz", None): l.append(s.einsatz)   # von außen gesetzt
    return l
def gegen(s, ziel):
    """Der Einsatz gegen diesen Gegner, sonst None."""
    return next((e for e in einsaetze(s) if e["ziel"] == ziel), None)
def _fuehrend(s):
    s.einsatz = max(einsaetze_roh(s), key=lambda e: LAST.get(e["umfang"], 0), default=None)
    s.land["einsatz"] = {"groß": "gross", "Kontrolle": "kontrolle"}.get(s.einsatz["umfang"], "begrenzt") if s.einsatz else None
def einsaetze_roh(s): return s.__dict__.setdefault("einsaetze", [])
def last(s, umfang):
    """Wie schwer Einsätze dieses Umfangs zusammen wiegen, jeder einmal, ab dem zweiten anderthalbmal."""
    n = sum(e["umfang"] == umfang for e in einsaetze(s)); return n + LAST_MEHR * max(0, n - 1)

def einsatz_beginnen(s, f, ziel, wahl, a, usa=True, wer=None):
    """Einsatz beginnen, für Computer und Spieler dieselben Folgen. a ist der Anlass."""
    l = einsaetze(s); alt = gegen(s, ziel)
    if alt: s.wiederaufbau.append([ziel, alt["zerstoert"]]); l.remove(alt)   # aus dem laufenden wird ein anderer Umfang
    E = {"ziel": ziel, "umfang": wahl, "start": s.bedrohung[ziel]["basis"], "zerstoert": 0.0, "wochen": 0,
                 "usa": usa and ziel == "Iran" and s.status.get("washington") == "Republikaner" and beziehung(s, "USA") > 70}
    # v338 (Lücke 150) treten die USA an der Seite Israels in einen Angriffskrieg ein, zählt das für ihre laufende Amtszeit
    l.append(E); _fuehrend(s)
    if E["usa"]: s.status["us_krieg_amt"] = s.status.get("washington_amt", 0)
    _wichtig(s, "S", 0.5 if wahl in ("groß", "Kontrolle") else 0.2)   # v337 (Lücke 6) Krieg oder größerer Einsatz (S)
    if wahl in ("groß", "Kontrolle"): rating_sofort(s)   # v338 (Lücke 54)
    if wahl in ("groß", "Kontrolle"): s.stimmung.append([15.0, 0.0])   # v338 (Lücke 213) Krieg schiebt Richtung harte Linie (S)
    if wahl in ("groß", "Kontrolle") and ziel in ("Hamas", "Hisbollah", "Judäa und Samaria"): stimmung_arab(s, 15.0)   # v338 (Befund 100)
    if wahl in ("groß", "Kontrolle") and ziel in ("Hamas", "Hisbollah", "Judäa und Samaria"):
        from . import verhaeltnisse; verhaeltnisse.krieg(s)   # v338 (Lücke 28)
    s.melde(f"{wer or f} beginnt einen {wahl}en Einsatz gegen {ziel} (Anlass {a:.0f})")

def einsatz_zustimmung(s, f, kopf, ziel, wahl, a, stand="Zurückhaltung"):
    """Will der Ministerpräsident einen Einsatz, den der Verteidigungsminister nicht will, gilt dessen Toleranz nach dem Anteil seines Chefs."""
    ps = A.POS[_V.HAUPT[f]]["S"]
    if SP.fuehrt(f): return SP.frage_jetzt(SP.fuehrt(f), "veto", "Veto", {"was": "einsatz", "von": kopf, "ziel": ziel, "umfang": wahl, "eigene_wahl": stand}, ["zulassen", "veto"])[0] == "zulassen"
    return abs(wert_option(wahl, a) - ps) - abs(wert_option(stand, a) - ps) <= {"pragmatisch": 20, "prinzipientreu": 10, "kompromisslos": 0}[_V.CH[f]["anteil"]]

def einsatz_beenden(s, ziel=None):
    E = gegen(s, ziel) if ziel else s.einsatz
    if not E: return
    b = E["ziel"]
    s.melde(f"Einsatz gegen {b} endet nach {E['wochen']} Wochen, Bedrohung {bedrohung(s, b):.0f}")
    s.wiederaufbau.append([b, E["zerstoert"]]); s.einsaetze = [e for e in einsaetze(s) if e["ziel"] != b]; s.einsatz = None; _fuehrend(s)
    s.__dict__.setdefault("anlass_ab", {})[b] = s.datum   # 159, die Vergeltung dieses Einsatzes ist kein neuer Anlass

def einsatz_optionen(ziel): return [o for o in WERTE if o != "Kontrolle" or ziel in ("Hamas", "Hisbollah")]

def ministerstreit(s, kopf, f, art, will_mp, will_vm, a):
    """96 (Pascal) Ministerpräsident und Verteidigungsminister streiten öffentlich, nach einem Veto (veto) oder wenn der Minister überstimmt wird
    (ueberstimmt). Jedes Milieu steht zu dem, dessen Antwort ihm näher liegt. Nach dem zweiten Mal in einem Jahr darf der Ministerpräsident den
    Partner entlassen, beim Überstimmen hat dessen Partei einen guten Grund zu gehen. Für Spieler und Computer gleich."""
    from . import politiker as PO, beliebtheit as BE
    import sys as _sy
    W_ = _sy.modules["kern.waehler"]; cm, cv = PO.chef(s, _V.HAUPT.get(kopf)), PO.chef(s, _V.HAUPT.get(f))
    log = s.__dict__.setdefault("ministerstreit", []); log[:] = [x for x in log if (s.datum - x[0]).days <= 365]; log.append((s.datum, art, kopf, f))
    fuer = {}
    for m in MIL:
        lo, hi = W_.M.D["spannen"][m]["S"][:2]; mi = (lo + hi) / 2; dm, dv = abs(wert_option(will_mp, a) - mi), abs(wert_option(will_vm, a) - mi)
        if abs(dm - dv) < 5: continue
        g = 1 if dm < dv else -1; fuer[m] = g
        for c, x in ((cm, g), (cv, -g)):
            if c: BE.stoss_milieu(c, m, x * STREIT_WIRKUNG * float(c.get("bek") or 0) / 100)
    n = streit_zahl(s, kopf, f, art)
    s.melde(f"Streit zwischen {kopf} und {f} über die Antwort auf den Angriff, " + ("Veto" if art == "veto" else "überstimmt") + (", zum zweiten Mal in einem Jahr" if n >= 2 else ""))
    if n < 2: return
    if art == "ueberstimmt": s.__dict__.setdefault("austritt_grund", {})[f] = s.datum + datetime.timedelta(weeks=26)
    elif not SP.fuehrt(kopf) and cm and cm.get("anteil") != "pragmatisch": s.regierung["rauswurf_streit"] = f   # der Computer nutzt es, wenn die Mehrheit bleibt
STREIT_WIRKUNG = 1.0   # wie ein Monat guter oder schlechter Regierungsbilanz
def streit_zahl(s, kopf, f, art): return sum(1 for t, x, k, q in getattr(s, "ministerstreit", None) or [] if (x, k, q) == (art, kopf, f) and (s.datum - t).days <= 365)

def einsatz_groll(s, wahl, a, ziel, opts):
    # 158 (BH, von Pascal entschieden). Ein Partner, der eine härtere Antwort wollte als die beschlossene, verliert Zufriedenheit
    # wie bei einem widerwillig getragenen Gesetz, 5 je Stufe (S). Gilt für alle Partner außer der Partei des Ministerpräsidenten.
    # Vorbild November 2018, Lieberman trat wegen der Waffenruhe zurück. Gegenprobe Bennett, er forderte die Verteidigung und
    # blieb. Schalter KT_AUS=einsatz_groll
    if "einsatz_groll" not in os.environ.get("KT_AUS", ""):
        _rang = list(WERTE)
        for q in (s.regierung.get("koalition") or ())[1:]:
            if q not in getattr(s, "zufrieden", {}): continue
            pq = A.POS[_V.HAUPT[q]]["S"]; wq = min(opts, key=lambda o: abs(wert_option(o, a) - pq))
            dq = _rang.index(wq) - _rang.index(wahl)
            if dq > 0:
                # Änderung 181 (CM, Entscheidung von Pascal vom 8. Dezember 2026, Schalter KT_AUS=einsatz_groll_welle). Dieselbe Welle zählt einmal. Folgt
                # die nächste Entscheidung gegen dasselbe Ziel innerhalb von vier Wochen (das Fenster des Anlasses), ist es dieselbe
                # Welle und der Partner verliert nicht noch einmal, wie beim Anlass (Entscheidung vom 4. Dezember 2026, eine
                # Anschlagswelle stapelt sich nicht). Gemessen Lauf 4, neun Entscheidungen in sechs Monaten, das Jüdische Heim fällt
                # von 60 auf 20 und stimmt im April 2016 gegen die Bestätigung. Gegenprobe Bennett 2015 und 2016, er blieb
                if "einsatz_groll_welle" not in (os.environ.get("KT_AUS") or "").split(","):
                    _lw = s.__dict__.setdefault("einsatz_groll_zuletzt", {}); _vor = _lw.get((q, ziel)); _lw[(q, ziel)] = s.datum
                    if _vor is not None and (s.datum - _vor).days <= 28: continue
                s.zufrieden[q] = max(0.0, s.zufrieden[q] - 5 * dq)
                s.__dict__.setdefault("einsatz_groll_log", []).append((s.datum.isoformat(), q, wq, wahl, ziel, round(s.zufrieden[q], 1)))   # nur Messung

def _einsatz_woche(s, rnd, E):
    if E:                                                   # laufender Einsatz
        b = s.bedrohung[E["ziel"]]; grenze = E["start"] * (0.75 if E["umfang"] == "begrenzt" else 0.4)
        # 159 (BC). Trifft ein begrenzter Einsatz eine Einheit, die sich zurückhält, nur zu einem Viertel, dann gilt das auch für das
        # Ganze, er endet nach einem Viertel des Schadens (Grenze 93,75 % statt 75 % der Fähigkeit beim Beginn). Vorher lief er
        # viermal so lange, bis dieselben 25 % zerstört waren, im Lauf 0 dauerten begrenzte Einsätze 14 Wochen
        if E["umfang"] == "begrenzt" and haelt_zurueck(s, E["ziel"]) and "ueberfall_zustand" not in os.environ.get("KT_AUS", ""): grenze = E["start"] * (1 - 0.25 * AKT_ZURUECK)
        usa = 1.5 if E.get("usa") else 1.0                  # v338 (Lücke 45) mit den USA sinkt die Bedrohung durch den Iran stärker
        if E["umfang"] == "Kontrolle":
            # v338 (Lücke 114, Doc Wiederaufbau) unter Kontrolle bleibt die Basis bei höchstens 10, ohne Aufrüsten und Wiederaufbau.
            # Bis dahin baut die Kontrolle ab wie ein großer Einsatz (Ü)
            ab = min(30 * s.armee / 70.8 * b["basis"] / 100, max(0.0, b["basis"] - 10)) if b["basis"] > 10 else 0.0
            if b["basis"] - ab > 10 and ab < 0.5: ab = b["basis"] - 10
            s.wiederaufbau = [z for z in getattr(s, "wiederaufbau", []) if z[0] != E["ziel"]]
        else:
            ab = min((15 if E["umfang"] == "begrenzt" else 30) * usa * s.armee / 70.8 * b["basis"] / 100, max(0.0, b["basis"] - grenze))   # bis zu 30 von 100 je Woche (v330)
        # Änderung 151 (AY 3). Ein begrenzter Einsatz gegen eine Einheit, die sich zurückhält, trifft vor allem die kleinen Gruppen,
        # die an ihrer Stelle schießen, ihre eigene Fähigkeit leidet nur zu einem Viertel (S). Vorbild August 2022 und Mai 2023,
        # Israel griff den Islamischen Dschihad an, die Hamas war nicht das Ziel
        if E["umfang"] == "begrenzt" and haelt_zurueck(s, E["ziel"]): ab *= AKT_ZURUECK
        b["basis"] -= ab; E["zerstoert"] += ab; E["wochen"] += 1
        # v338 (Lücke 45) Verluste je Woche nach Ziel und Umfang, Erwartungswert mit dem Zustand der Armee und der Bedrohung, gewürfelt
        ew = VERLUSTE.get((E["ziel"], E["umfang"]), 1.0) * (70.8 / max(20.0, s.armee)) * (0.5 + b["basis"] / 100) * (0.5 if E.get("usa") else 1.0)
        if E["ziel"] in ("Hisbollah", "Iran") and s.status.get("russland_syrien") and beziehung(s, "Russland") < 40: ew *= 1.5   # v338 (Lücke 79) Russland macht Syrien teurer (S)
        tote = int(round(ew * rnd.lognormvariate(0, 0.6)))
        s.monatsbilanz["tote"] += tote; E["tote"] = E.get("tote", 0) + tote; E["tote_woche"] = tote
        # Vergeltung nach der aktuellen Bedrohung (Kontrolle ohne Raketen)
        if E["umfang"] != "Kontrolle" and E["ziel"] in ("Hamas", "Hisbollah", "Iran"):
            # v338 (Lücke 110) jede Woche ein Zwischenfall des Ziels mit der Stärke 0,6 mal aktuelle Bedrohung, als Rakete über die Abwehr
            st = 0.6 * bedrohung(s, E["ziel"]) * (0.5 if s.beziehung and beziehung(s, "USA") > 40 and E["ziel"] == "Iran" else 1.0)
            if st > 5: s.monatsbilanz["raketen"] = s.monatsbilanz.get("raketen", 0) + 1; _anschlag_aerger(s, st, E["ziel"], rakete=True, grund="einsatz")
        if E["umfang"] == "Kontrolle":
            if E["wochen"] % 52 == 0: s.melde(f"Kontrolle über {E['ziel']} dauert an, {E['tote']} Tote bisher")
            return   # Kontrolle endet nicht von selbst (Ü)
        # Ende nach dem Kriegsziel der Partei mit dem Ressort (v329): je härter ihre Linie bei Sicherheit, desto weiter will sie
        # die Bedrohung senken. Ziel = 60 minus 0,5 mal Position (S), mit 65 also etwa 27, mit -10 etwa 65, also Ruhe.
        # Fertig ist der Einsatz, wenn das Ziel oder die Grenze des Umfangs erreicht ist, oder bei Parteien links der Mitte,
        # sobald 2 Wochen kein Anlass ab 20 kam
        f = _verteidiger(s); ps = A.POS[_V.HAUPT[f]]["S"] if f else 0
        ziel = max(5.0, 60 - 0.5 * ps)
        ruhe = anlass_seit(s, E["ziel"], 2) < 20
        # beim Spieler endet er an der Grenze des Umfangs oder wenn er ihn beendet, das Kriegsziel setzt er selbst
        if b["basis"] <= grenze + 0.5 or (not SP.fuehrt(f) and (bedrohung(s, E["ziel"]) <= ziel or (ps < 0 and ruhe and E["wochen"] >= 2))): einsatz_beenden(s, E["ziel"])

def einsatz(s, rnd):
    for E in list(einsaetze(s)): _einsatz_woche(s, rnd, E)
    _fuehrend(s)
    for z in [z for z in getattr(s, "wiederaufbau", []) if not gegen(s, z[0])]:                # das Zerstörte kommt zurück, die Hälfte in vier Monaten
        x = min(z[1], z[1] * (1 - 0.5 ** (1 / 17)) * _bremse(s, z[0]))   # v338 (Lücke 168) mal denselben Bremsen
        s.bedrohung[z[0]]["basis"] += x; z[1] -= x
    s.wiederaufbau = [z for z in getattr(s, "wiederaufbau", []) if z[1] > 0.1]
    f = _verteidiger(s)
    if not f: return
    for ziel in ("Hamas", "Hisbollah", "Judäa und Samaria", "Iran") + (("Ägypten und Jordanien",) if s.status.get("krieg_aj") else ()):
        if gegen(s, ziel): continue   # je Gegner ein Einsatz
        a = anlass(s, ziel)
        k = ("entscheidung", ziel)
        praeventiv = ziel == "Iran" and bedrohung(s, "Iran") >= 80 and not (s.sperre.get(("praeventiv", "Iran")) and s.datum < s.sperre[("praeventiv", "Iran")])
        if praeventiv and SP.fuehrt(f): praeventiv = False   # ohne Anlass greift der Spieler nur aus eigenem Entschluss an
        if (a < 20 and not praeventiv) or (s.sperre.get(k) and s.datum < s.sperre[k]): continue
        s.sperre[k] = s.datum + datetime.timedelta(weeks=4)
        ps = A.POS[_V.HAUPT[f]]["S"]
        opts = einsatz_optionen(ziel)   # v338 (Abweichung 78) gegen Ägypten und Jordanien begrenzt oder groß
        wahl = min(opts, key=lambda o: abs(wert_option(o, a) - ps))
        if SP.fuehrt(f): wahl = SP.frage_jetzt(SP.fuehrt(f), "einsatz", "Verteidigung", {"ziel": ziel, "schwere": schwere_wort(a), "rolle": "verteidigung"}, opts)[0]
        if ziel == "Iran" and praeventiv and wahl != "groß" and ps >= 50:
            wahl = "groß"; s.sperre[("praeventiv", "Iran")] = s.datum + datetime.timedelta(days=730)   # v338 (Lücke 45) Angriff auf den Iran ab 80 (S)
        # Der Ministerpräsident kann über seine Regel für alle Ressorts eingreifen, braucht aber die Zustimmung des
        # Verteidigungsministers (Veto). Zustimmung wie bei den Farben, Toleranz nach Anteil des Chefs (Ü), widerwillig kostet 5 (S)
        kopf = (s.regierung.get("koalition") or (None,))[0]; durch = None   # 471 hat der Ministerpräsident entschieden, nennt die Meldung ihn
        if kopf and kopf != f:
            pm = A.POS[_V.HAUPT[kopf]]["S"]
            wmp = min(opts, key=lambda o: abs(wert_option(o, a) - pm))   # v338 (Lücke 218) Kontrolle nur Gaza und Libanon
            if SP.fuehrt(kopf): wmp = SP.frage_jetzt(SP.fuehrt(kopf), "einsatz", "Verteidigung", {"ziel": ziel, "schwere": schwere_wort(a), "rolle": "ministerpraesident", "vorschlag": wahl}, opts)[0]
            if wmp != wahl:
                tol = {"pragmatisch": 20, "prinzipientreu": 10, "kompromisslos": 0}[_V.CH[f]["anteil"]]
                mehr = abs(wert_option(wmp, a) - ps) - abs(wert_option(wahl, a) - ps)
                # 185 (CO a, Entscheidung von Pascal vom 8. Dezember 2026). Eine weichere Antwort setzt der Ministerpräsident auch gegen
                # den Verteidigungsminister durch, der Minister hat sein Veto nur gegen eine härtere. Er verliert dann Zufriedenheit
                # nach 158 (Groll über die Antwort). Vorbild 13. November 2018, das Kabinett beschloss die Waffenruhe gegen
                # Lieberman, er trat zurück. Gegenprobe Bennett blieb. Schalter KT_AUS=mp_weicher
                _co_a = "mp_weicher" not in (os.environ.get("KT_AUS") or "").split(",") and list(WERTE).index(wmp) < list(WERTE).index(wahl)
                if SP.fuehrt(f) and not _co_a:   # eine härtere Antwort braucht die Zustimmung des Spielers als Verteidigungsminister
                    mehr = tol + 1 if SP.frage_jetzt(SP.fuehrt(f), "veto", "Veto", {"was": "einsatz", "von": kopf, "ziel": ziel, "umfang": wmp, "eigene_wahl": wahl}, ["zulassen", "veto"])[0] == "veto" else 0.0
                if mehr <= tol or _co_a:
                    _weicher = list(WERTE).index(wmp) < list(WERTE).index(wahl) and "einsatz_groll" not in os.environ.get("KT_AUS", "")   # dann zählt 158
                    if mehr > 0 and f in getattr(s, "zufrieden", {}) and not _weicher: s.zufrieden[f] -= 5
                    if _co_a and mehr > tol:
                        # 190 (CR, Entscheidung von Pascal vom 8. Dezember 2026). Wird ein Minister in seinem eigenen Ressort gegen sein
                        # Veto überstimmt, zählt das für seine Partei wie eine gebrochene Zusage, minus 30, zusätzlich zu 158. Mit 158
                        # allein (5 je Stufe) fiel Yisrael Beiteinu von 60 auf 50 und blieb. Schalter KT_AUS=minister_ueberstimmt
                        if "minister_ueberstimmt" not in (os.environ.get("KT_AUS") or "").split(",") and f in getattr(s, "zufrieden", {}):
                            s.zufrieden[f] = max(0.0, s.zufrieden[f] - 30)
                        ministerstreit(s, kopf, f, "ueberstimmt", wmp, wahl, a)
                        durch = f"Ministerpräsident ({kopf}) setzt {wmp} statt {wahl} gegen den Verteidigungsminister ({f}) durch"; wahl = wmp
                    else:
                        durch = f"Ministerpräsident ({kopf}) setzt {wmp} statt {wahl} durch" + ("" if _co_a and SP.fuehrt(f) else f", {f} stimmt zu"); wahl = wmp   # 159 wer nicht gefragt wurde, hat auch nicht zugestimmt
                else:
                    s.melde(f"{f} blockiert {wmp}, den der Ministerpräsident will"); ministerstreit(s, kopf, f, "veto", wmp, wahl, a)
        if durch: s.melde(f"{durch}, nach dem Angriff ({ziel}, Anlass {a:.0f})")
        einsatz_groll(s, wahl, a, ziel, opts); _ANS.einsatz(s, a, wahl)   # 69
        bewerten(s, a, wahl)
        s.__dict__.setdefault("antworten", {})[ziel] = (s.datum, wahl)   # 33 Anzeige auf der Verteidigungsseite
        if wahl == "Zurückhaltung":
            if not durch: s.melde(f"{f} hält sich nach dem Angriff ({ziel}, Anlass {a:.0f}) zurück")
        else:
            einsatz_beginnen(s, f, ziel, wahl, a, wer=kopf if durch else None)
        break
    # verdeckter Einsatz gegen den Iran ab Bedrohung 80, einmal im Jahr. v338 (Lücke 45) dazu der Kampf zwischen den Kriegen
    # gegen Hisbollah und Iran ab Bedrohung 50 als Dauerbefehl, außer die Partei steht klar Richtung Verhandlungslösung (unter −20, S)
    ps_v = A.POS[_V.HAUPT[f]]["S"]
    if SP.fuehrt(f):
        if not dauerbefehl(s, f): return
        ps_v = 0.0
    ziele_v = [("Iran", 80, 10)] + ([("Hisbollah", 50, 3), ("Iran", 50, 3)] if ps_v >= -20 else [])
    for z, ab, st in ziele_v:
        k = ("verdeckt", z, ab)
        if bedrohung(s, z) < ab or s.land["aufklaerung"] <= 60 or (s.sperre.get(k) and s.datum < s.sperre[k]): continue
        s.sperre[k] = s.datum + datetime.timedelta(days=365 if ab == 80 else 91)
        verdeckt(s, z, ab, st, rnd)

def verdeckt(s, z, ab, st, rnd):
    """Ein verdeckter Schlag gegen z, für Computer und Spieler. ab 80 ist der große gegen das Atomprogramm, sonst einer der vielen kleinen."""
    if rnd.random() < s.land["aufklaerung"] / 100:
        s.bedrohung[z]["basis"] -= st
        if ab == 80:
            _ANS.sicherheit(s, "verdeckt"); s.melde("Verdeckter Einsatz gegen " + ("das Atomprogramm des Irans" if z == "Iran" else z))
            # v338 (Lücke 210) Vergeltung wie bei begrenzten Einsätzen, ein Zwischenfall mit 0,6 mal Bedrohung (Ü einmal, der
            # Kampf zwischen den Kriegen hat seine eigene Vergeltung in kzk)
            st_v = 0.6 * bedrohung(s, z)
            if st_v > 5: s.monatsbilanz["raketen"] = s.monatsbilanz.get("raketen", 0) + 1; _anschlag_aerger(s, st_v, z, rakete=True, grund="verdeckt")
        if z in ("Hisbollah", "Hamas", "Judäa und Samaria") and rnd.random() < 0.05: anschlag_von_aussen(s, rnd)   # v338 (Lücke 49)
    elif ab == 80:
        # v338 (Lücke 210) fliegt er auf, zählt er wie ein begrenzter Einsatz, Bewertung der Wähler und rote Linien
        _ANS.sicherheit(s, "aufgeflogen"); s.melde(f"Verdeckter Einsatz gegen {z} fliegt auf"); _anschlag_aerger(s, 10, z, grund="verdeckt")
        bewerten(s, anlass(s, z), "begrenzt")
        from . import rotelinien as _RL; _RL.einmal_begrenzt(s, z)
    # (Ü) beim Kampf zwischen den Kriegen bleibt ein Fehlschlag ohne Folgen, er ist ein Dauerbefehl aus vielen kleinen Schlägen

ANTWORT_FREUDE = float(os.environ.get("KT_ANTWORT", "0.4"))   # (S) 323 Anteil am Ärger über die falsche Antwort
def bewerten(s, a, wahl):
    """Jedes Milieu will die nächstgelegene Option und bewertet danach die Entscheidung wie einen Beschluss auf der Achse
    Sicherheit. Große Einsätze bringen Sammlung hinter der Regierung, 0,15 mal Anlass, Halbierung in drei Wochen."""
    import kern.milieus as MI
    vc = wert_option(wahl, a)
    # 326 (Pascal, 1. Januar 2027: „wenn die Regierung 2023 nichts gemacht hätte, hätte Bibi rechts der Mitte noch ca. 3 Wähler gehabt“) Die Antwort
    # wiegt mit dem Angriff, bis Anlass 50 einfach, beim Überfall (100) vierfach (S)
    schwere = 1.0 + 3.0 * max(0.0, min(1.0, (a - 50) / 50.0))
    for m in MIL:
        lo, hi = W.M.D["spannen"][m]["S"][:2]; c = (lo + hi) / 2
        best = min(WERTE, key=lambda o: abs(wert_option(o, a) - c)); vb = wert_option(best, a)
        aus = max(-1.0, ((vb - c) ** 2 - (vc - c) ** 2) / 100 ** 2)
        st_ = MI._stufe(m, "S")
        if wahl == "begrenzt":
            # v338 (Befund 98, Entscheidung vom 3. Dezember 2026) ein begrenzter Einsatz zählt wie bei den roten Linien eine Stärke
            # schwächer und halb so stark, Razzien und Luftschläge sind Alltag
            r = aus * 0.5 * {"kern": MI.STUFE_AERGER["neben"], "neben": MI.STUFE_AERGER["rand"], "rand": 0.0}[st_]
        else: r = aus * MI.STUFE_AERGER[st_]
        r *= schwere
        if r < -0.05: s.reize.append([m, r, "regierung"])
        # 323 (1. Januar 2027) Wer genau so antwortet, wie ein Milieu es will, gewinnt dort auch, mit dem Anlass mehr. Vorher konnte eine
        # Regierung auf einen Angriff nur falsch oder gar nicht falsch reagieren, Härte wie Zurückhaltung brachte ihr nie etwas
        elif best == wahl and a >= 20: s.reize.append([m, MI.STUFE_AERGER[st_] * ANTWORT_FREUDE * min(1.0, a / 50.0) * schwere, "regierung"])
        versagen = getattr(s, "versagen_bis", None) and s.datum < s.versagen_bis
        # v338 (Lücke 185) tritt eine Einheitsregierung zusammen, geht die Sammlung an die Eintretenden, nicht an die alte Regierung
        einheit_kommt = wahl in ("groß", "Kontrolle") and a >= 50 and bool(_einheit_neu(s))
        if wahl in ("groß", "Kontrolle") and m != "Arabische Bürger" and not versagen and not einheit_kommt: s.reize.append([m, 0.15 * a, "regierung", 0.0, 3 / 52])
    if wahl in ("groß", "Kontrolle") and a >= 50: einheitsregierung(s, a)

# ---- Druck durch schlechte Kennzahlen (Wählermodell) ----
VERBESSERT = {"arbeitslos": [("Subventionen", 1), ("Kinderbetreuung", 1)],
              "inflation": [("Mehrwertsteuer", -1)],
              "wachstum": [("Unternehmenssteuer", -1), ("Wohnungsbau", 1), ("Forschung und Innovation", 1)],
              "armut": [("Arbeitslosengeld und Grundsicherung", 1), ("Kindergeld", 1), ("Mindestlohn", 1)],
              "versorgung": [("Gesundheitsbudget", 1)],
              "defizit": [("Mehrwertsteuer", 1), ("Einkommensteuer hoch", 1), ("Unternehmenssteuer", 1), ("Subventionen", -1), ("Kindergeld", -1), ("Öffentliche Diplomatie und Diaspora", -1)],   # 324
              "wohnen": [("Wohnungsbau", 1), ("Grunderwerbsteuer für Investoren", 1), ("Mietrecht", 1)],
              "sicherheit": [("Verteidigungsbudget", 1), ("Budget der Nachrichtendienste", 1)],
              "gewalt": [("Polizeibudget", 1), ("Strafmaß", 1)], "infra": [("Straßen und Bahn", 1)], "ausstoss": [("Förderung erneuerbarer Energien", 1)],
              # v338 (Lücke 94) weitere Kennzahlen
              "armee": [("Verteidigungsbudget", 1), ("Zahl der Berufssoldaten", 1)], "rating": [("Mehrwertsteuer", 1)],
              "spannung": [("Förderprogramm für arabische und drusische Gemeinden", 1)], "uni": [("Hochschulbudget", 1)]}
def _d(wert, ab, voll): return max(0.0, min(1.0, (wert - ab) / (voll - ab)))
def druck(s):
    L = s.land
    out = {"arbeitslos": _d(L["arbeitslos"], 6, 10), "inflation": _d(L["inflation"], 3, 8),
           "wachstum": _d(-L["wachstum"], -1, 2), "versorgung": _d(-L["versorgung"], -50, -30),
           "armut": max(_d(s.armut[m] - ARMUT0[m], 2, 8) for m in MIL),
           "defizit": 1.0 if L["defizit"] > 4 and defizit_laufend(s) > 3 else 0.0,   # 324 ein Sparpaket aus mehreren Schritten, bis das laufende Jahr wieder unter 3 % liegt           # Pflicht über 4 %
           "wohnen": max(druck_milieu(s, m)["wohnen"] for m in MIL), "sicherheit": max(druck_milieu(s, m)["sicherheit"] for m in MIL),
           "gewalt": max(druck_milieu(s, m)["gewalt"] for m in MIL), "infra": _d(-L.get("infra", 60.0), -50, -30),
           "ausstoss": _d(L.get("ausstoss", 100.0), 110, 130),   # v338, Ausstoß (S)
           "armee": _d(-s.armee, -50, -30), "rating": max(0.0, min(1.0, (RATING.index("A") - RATING.index(L["rating"])) / 3)),   # v338 (Lücke 165) Schwelle unter A, voll drei Stufen darunter
           "spannung": _d(max(s.spannung.values()) if s.spannung else 0, 60, 70), "uni": _d(-60 * verhaeltnis(s, "Hochschulbudget") ** 0.5 * faktor(s, "Studiengebühren", 1, "leicht"), -50, -30)}   # v338 (Abweichung 48) Gebühren bringen den Universitäten Einnahmen
    return out

def druck_gesetze(s, ressorts, f=None):
    """Gesetze, die eine schlechte Kennzahl verbessern, mit Richtung. Ab halbem Druck (6 mal Druck ab 3) stehen sie vor den Prioritäten (Ü).
    Dazu der Anreiz, Protestierende zufriedenzustellen (v329): protestiert ein Zielmilieu der Partei, steht die Rücknahme
    des Beschlusses, über den es sich ärgert, ganz vorn, auch gegen die eigene Haltung, weil es um das eigene Überleben geht."""
    out = []
    wert = s.__dict__.setdefault("_druck_wert", {}); wert.clear()   # Gewicht des Drucks je Schritt, 6 mal Druck (Doc, Zeile Regierung)
    if f is not None:
        # Druck aus dem Ausland (v332): fällt die Beziehung zu den USA wegen einer roten Linie unter 45, bekommt die Rücknahme
        # des auslösenden Gesetzes Druck wie eine schlechte Kennzahl (S)
        from . import rotelinien as RL
        # Rücknahme des auslösenden Gesetzes (Doc Zustandsdaten 2015, rote Linien). Hat eine rote Linie mehrere Auslöser, zählt nur
        # das Gesetz, das gerade im auslösenden Zustand steht. Vorher räumte der Druck wegen des Baubudgets die Außenposten
        RUECK = {"Gelder einbehalten": [("Gelder der Autonomiebehörde", -1, lambda: RL._opt(s, "Gelder der Autonomiebehörde") == 2)],
                 "Siedlungsausbau": [("Außenposten", -1, lambda: RL._opt(s, "Außenposten") == 2),
                                     ("Baubudget für Gemeinden in Judäa und Samaria", -1, lambda: verhaeltnis(s, "Baubudget für Gemeinden in Judäa und Samaria") >= 1.5),
                                     ("Abzugsgesetz von 2005", -1, lambda: RL._opt(s, "Abzugsgesetz von 2005") == 1)],
                 "Tempelberg": [("Jüdisches Gebet auf dem Tempelberg", 1, lambda: RL._opt(s, "Jüdisches Gebet auf dem Tempelberg") == 0)],
                 "Todesstrafe": [("Todesstrafe", -1, lambda: RL._opt(s, "Todesstrafe") == 2)],
                 "Abriegelung vollständig": [("Abriegelung von Gaza", -1, lambda: RL._opt(s, "Abriegelung von Gaza") == 2)],
                 "Konversion und Enkelklausel": [("Konversion", -1, lambda: RL._opt(s, "Konversion") == 3),
                                                 ("Rückkehrgesetz", -1, lambda: opt_name(s, "Rückkehrgesetz") == "ohne Enkelklausel")],
                 "Gesetze gegen arabische Bürger": [("Nationalstaatsgesetz", 1, lambda: RL._opt(s, "Nationalstaatsgesetz") == 0),
                                                    ("Befugnisse von Polizei und Sicherheitsdienst", -1, lambda: RL._opt(s, "Befugnisse von Polizei und Sicherheitsdienst") == 2),
                                                    ("Familienzusammenführung und Staatsbürgerschaft", -1, lambda: RL._opt(s, "Familienzusammenführung und Staatsbürgerschaft") == 2)]}
        for k in getattr(s, "rot_aktiv", {}):
            if k in RUECK and RL._staerke(s, RL.AUSLOESER[k][1].get("USA", 0)) >= 5:   # v333: drückt die USA um mindestens 5 (S)
                for g, r, steht in RUECK[k]:
                    if g in A.G and steht() and (ressorts == "alle" or A.G[g]["ressort"] in ressorts):
                        out.append((g, r))
                        # voller Druck bei 30 Punkten (Stärke 3), wie eine Kennzahl am vollen Wert (S)
                        wert[(g, r)] = max(wert.get((g, r), 0.0), 6 * min(1.0, RL._staerke(s, RL.AUSLOESER[k][1].get("USA", 0)) / 30.0))
    if f is not None and s.land["defizit"] < 1.5 and s.datum.year > 2015:
        # Spielraum (v330, S): unter 1,5 % Defizit senkt eine Partei mit Marktlinie die Steuern, eine mit Sozialstaatslinie
        # erhöht Budgets, wie Kahlon mit den Überschüssen 2015
        if A.POS[_V.HAUPT[f]]["W"] >= 0: cand = [("Mehrwertsteuer", -1), ("Einkommensteuer niedrig und mittel", -1), ("Unternehmenssteuer", -1)]
        else: cand = [("Kindergeld", 1), ("Gesundheitsbudget", 1), ("Schulbudget", 1), ("Altersrente", 1)]
        out += [(g, r) for g, r in cand if g in A.G and (ressorts == "alle" or A.G[g]["ressort"] in ressorts)]
    if f is not None:
        for key, seit in getattr(s, "proteste", {}).items():
            art, m = key[0], key[1]
            if art != "gesetz" or m not in A.ZIEL.get(_V.HAUPT[f], []): continue
            g_d = getattr(s, "letzter_aerger", {}).get(m)
            if g_d and g_d[0] in A.G and (ressorts == "alle" or A.G[g_d[0]]["ressort"] in ressorts): out.append((g_d[0], -g_d[1]))
    if f is not None and getattr(s, "rating_pflicht", False) and (ressorts == "alle" or "Finanzen" in ressorts):
        # v338 (Lücke 54) Pflicht über 4 %, links eher Steuern auf hohe Einkommen, rechts eher Kürzungen, schnell die Mehrwertsteuer
        if A.POS[_V.HAUPT[f]]["W"] < 0: cand = [("Einkommensteuer hoch", 1), ("Unternehmenssteuer", 1), ("Mehrwertsteuer", 1)]
        else: cand = [("Subventionen", -1), ("Kindergeld", -1), ("Mehrwertsteuer", 1)]
        out = [(g, r) for g, r in cand if g in A.G] + out
    for k, d in sorted(druck(s).items(), key=lambda x: -x[1]):
        if 6 * d < 3: continue
        for g, r in VERBESSERT[k]:
            if g in A.G and (ressorts == "alle" or A.G[g]["ressort"] in ressorts):
                out.append((g, r)); wert[(g, r)] = max(wert.get((g, r), 0.0), 6 * min(1.0, d))
    return out

# ---- Einheitsregierung im Krieg (v328) ----
EINHEIT_ABSTAND = 40   # (S) Abstand auf Sicherheit zum Ministerpräsidenten, bis zu dem eine Oppositionspartei eintritt
EINHEIT_DAUER = 26     # (S) Wochen ohne Anlass ab 50, danach treten sie wieder aus
def _einheit_neu(s):
    koal = list(s.regierung.get("koalition") or ())
    if not koal or s.regierung.get("uebergang") or s.regierung.get("geschaeftsfuehrend"): return []
    pm = A.POS[_V.HAUPT[koal[0]]]["S"]
    return [f for f in _V.F if f not in koal and _V.SITZE.get(f, 0) > 0 and abs(A.POS[_V.HAUPT[f]]["S"] - pm) <= EINHEIT_ABSTAND
            and _V.CH[f]["typ"] != "Volkstribun"]

def einheitsregierung(s, a):
    """Ab Anlass 50 treten Oppositionsparteien, die bei Sicherheit nah am Ministerpräsidenten stehen, ohne Forderungen ein
    und bekommen einen Sitz im Kriegskabinett. Die Sammlung geht an sie, 0,15 mal Anlass bei ihren Wählern, nicht an die alte Regierung."""
    koal = list(s.regierung.get("koalition") or ())
    if not koal or s.regierung.get("uebergang") or s.regierung.get("geschaeftsfuehrend"): return
    s.zufrieden = getattr(s, "zufrieden", {}); s.runden = getattr(s, "runden", {})
    neu = _einheit_neu(s); _vor = list(neu)
    if SP.MENSCHEN: neu = [f for f in neu if not SP.fuehrt(f) or SP.frage_jetzt(SP.fuehrt(f), "einheitsregierung", "Kabinett", {"kopf": koal[0]}, ["beitreten", "ablehnen"])[0] == "beitreten"]
    for f in _vor: _ANS.einheit(s, f, f in neu)   # 69
    for f in neu:
        koal.append(f); s.runden[f] = 0
        if not SP.fuehrt(f): s.zufrieden[f] = 60.0
        s.einheit = getattr(s, "einheit", []) + [f]
        for m in MIL:
            if m != "Arabische Bürger": s.reize.append([m, 0.15 * a, f, 0.0, 1.0])
        s.melde(f"{f} tritt der Regierung als Einheitsregierung bei (Kriegskabinett)")
    s.regierung["koalition"] = tuple(koal); s.einheit_bis = s.datum + datetime.timedelta(weeks=EINHEIT_DAUER)
    if neu:
        from . import themen as _TH, beliebtheit as _BE; _TH.empoerung_regierung(s); _BE.koalition_verhasst(s)   # v338 (Lücke 184)

def einheit_pruefen(s):
    if not getattr(s, "einheit", None): return
    _gr = s.datum - datetime.timedelta(weeks=4)   # Laufzeit, Stichtag einmal gerechnet (gleiches Ergebnis)
    if any(x[2] >= 50 and x[0] > _gr for x in s.anlaesse):
        s.einheit_bis = s.datum + datetime.timedelta(weeks=EINHEIT_DAUER); return
    if s.datum >= s.einheit_bis:
        from . import koalition as KO
        sz = KO.sitze_f(s); koal = [f for f in (s.regierung["koalition"] or ()) if f not in s.einheit]
        for f in [x for x in s.einheit if x in (s.regierung["koalition"] or ())]:
            # v337 (51a) ohne sie keine Mehrheit und nicht unzufrieden, dann bleiben sie als normale Partner
            if sum(sz.get(x, 0) for x in koal) < 61 and (KO.stufe(s.zufrieden[f], _V.CH[f]["typ"]) < 3 if f in s.zufrieden else (SP.fuehrt(f) and
                    SP.frage_jetzt(SP.fuehrt(f), "einheitsregierung", "Kabinett", {"kopf": koal[0] if koal else None, "ende": True}, ["bleiben", "verlassen"])[0] == "bleiben")):
                koal.append(f); s.melde(f"{f} bleibt nach der Einheitsregierung in der Koalition"); continue
            s.zufrieden.pop(f, None); s.melde(f"{f} verlässt die Einheitsregierung")
        s.regierung["koalition"] = tuple(koal); s.einheit = []

# ---- Grundwert der USA (v329) ----
def grundwert_usa(s):
    """Hängt an der Regierung in Washington und an der Linie des Ministerpräsidenten bei Sicherheit (S).
    Demokraten 55 minus 0,15 mal Position, Republikaner 55 plus 0,1 mal Position. Der Grundwert folgt langsam, Lücke halbiert sich in einem Jahr."""
    koal = s.regierung.get("koalition") or ()
    if not koal: return
    ps = A.POS[_V.HAUPT[koal[0]]]["S"]
    z = 55 - 0.15 * ps if s.status["washington"] == "Demokraten" else 55 + 0.1 * ps
    # v338 Öffentliche Diplomatie, plus 2 mal log2 (Betrag durch Start), zwischen −4 und +4, auch für die EU
    h = max(-4.0, min(4.0, 2 * math.log2(verhaeltnis(s, "Öffentliche Diplomatie und Diaspora")))) if "Öffentliche Diplomatie und Diaspora" in A.G else 0.0
    z += h; e = s.beziehung["EU"]; e["grund"] += h - s.land.get("hasbara", 0.0); s.land["hasbara"] = h
    b = s.beziehung["USA"]; b["grund"] += _h(1) * (z - b["grund"])

# ---- Zufriedenheit der Lebenslagen (v330, Mechanismus des Originals, Zahlen neu) ----
LL_START = {"an": 63.3, "se": 57.5, "al": 32.1, "re": 71.5, "st": 63.4, "el": 61.6, "so": 55.7}   # Original, se und el (S)
LL_GESETZE = {"an": [("Mindestlohn", 1), ("Mehrwertsteuer", -1), ("Einkommensteuer niedrig und mittel", -1),
                     ("Nationalversicherung untere Stufe", -1), ("Kraftstoffsteuer", -1)],
              "se": [("Unternehmenssteuer", -1), ("Mindestlohn", -1), ("Mehrwertsteuer", -1), ("Einkommensteuer hoch", -1)],
              "al": [("Arbeitslosengeld und Grundsicherung", 1), ("Subventionen", 1),
                     ("Arbeitspflicht in der Grundsicherung", 1)],   # v338 (Lücke 221) ja ist Index 0, Stufe −1 macht unzufriedener
              "re": [("Altersrente", 1), ("Zuzahlungen", -1), ("Gesundheitsbudget", 1)],
              "st": [("Hochschulbudget", 1), ("Studiengebühren", -1)],
              "el": [("Kindergeld", 1), ("Kinderbetreuung", 1), ("Mutterschaftsurlaub", 1), ("Schulbudget", 1)],
              "so": [("Verteidigungsbudget", 1), ("Ausgleich für Reservisten", 1), ("Wehrdienstdauer", -1)]}
# 313 (Nachtrag 2 zu Folgeauftrag zu v40, Punkt 1 a, Berichtigung nach dem Doc, Schalter KT_AUS=ll_wehrdienst). Doc Tabelle der Gesetze,
# Zeile Wehrdienst für Ultraorthodoxe, Lebenslage Soldaten und Reservisten. Im Code fehlte das Gesetz bei der Lebenslage. Optionen
# Pflicht mit Strafen (0), Quoten ohne Strafen (1, Start), Freistellung (2), also macht jede Stufe Richtung Freistellung unzufriedener
if "ll_wehrdienst" not in (os.environ.get("KT_AUS") or "").split(","): LL_GESETZE["so"].append(("Wehrdienst für Ultraorthodoxe", -1))
def lebenslagen(s):
    """Je Woche 0,02 mal log2(Betrag durch Start) je Gesetz, bei Stufen 0,02 je Stufe, dazu Kennzahlen,
    und ein langsamer Zug zum Start (0,1 % der Lücke je Woche), damit die Werte nicht ohne Ende laufen (S)."""
    L = s.land
    if not hasattr(s, "ll"):
        s.ll = {k: v for k, v in LL_START.items()}; s.ll_bezug = dict(s.ll); s.ll_russ_re = 0.0
    for k in s.ll:
        d = 0.0
        for g, r in LL_GESETZE[k]:
            if g not in A.G: continue
            d += 0.02 * r * (math.log2(verhaeltnis(s, g)) if ist_betrag(g) else stufen(s, g))
        if k in ("an", "se"): d -= 0.02 * (L["arbeitslos"] - 5.3)
        if k in ("re", "al", "an"): d -= 0.02 * max(0.0, L["inflation"] - 3)
        # v338 (Abweichung 45) Verluste nach Mueller, die Zustimmung sinkt mit der Summe der Toten des Einsatzes, bei den ersten am
        # stärksten, über Soldaten und Eltern. Je Woche 0,2 mal Zuwachs von ln(1 plus Tote) (S, mit 10 Toten in der ersten Woche
        # etwa so stark wie die frühere feste Rechnung), Zensur dämpft
        if k in ("so", "el") and einsaetze(s) and sum(e.get("tote_woche", 0) for e in einsaetze(s)):
            t1 = sum(e.get("tote", 0) for e in einsaetze(s)); t0 = t1 - sum(e.get("tote_woche", 0) for e in einsaetze(s))
            d -= 0.2 * (math.log(1 + t1) - math.log(1 + t0)) * daempfung_zensur(s)
        if k in ("re", "el"): d += 0.02 * (L["versorgung"] - 60) / 10   # v338 (Abweichung 75) bei Rentnern und Eltern doppelt
        else: d += 0.01 * (L["versorgung"] - 60) / 10   # v338 (Lücke 75) Versorgung wirkt auf alle Lebenslagen, halb so stark (S)
        if k in ("an", "el", "st") and hasattr(s, "wohnpreis"):   # v338 (Lücke 75) Wohnpreis auf Arbeitnehmer, Eltern, Studierende (S)
            pv = sum(s.wohnpreis[r] / WOHNPREIS0[r] for r in s.wohnpreis) / max(1, len(s.wohnpreis)); d -= 0.02 * (pv - 1) * 10
        d -= 0.001 * (s.ll[k] - LL_START[k])
        s.ll[k] = max(0.0, min(100.0, s.ll[k] + d))
        s.ll_bezug[k] += _h(1) * (s.ll[k] - s.ll_bezug[k])
    obergrenze_bezug(s)
    if "Rentenzuschlag für Einwanderer" in A.G:
        s.ll_russ_re = 0.02 * math.log2(verhaeltnis(s, "Rentenzuschlag für Einwanderer")) * 52

def ergebnis(s, m):
    """Teil Ergebnis der Laune, Zufriedenheit minus Bezugswert, eins zu eins, gewichtet mit dem Anteil der Lebenslage im Milieu.
    v338 (Lücke 75) dazu die Gewalt im Milieu, je Toten je 100.000 über dem Start −1 (S)."""
    if not hasattr(s, "ll"): return 0.0
    gew = -max(0.0, s.gewalt.get(m, 0) - GEWALT0.get(m, 0)) if hasattr(s, "gewalt") else 0.0
    return _ergebnis(s, m) + gew

def _ergebnis(s, m):
    if not hasattr(s, "ll"): return 0.0
    e = sum(PROFIL[m][k] / 100 * (s.ll[k] - s.ll_bezug[k]) for k in s.ll)
    if m == "Russischsprachige": e += PROFIL[m]["re"] / 100 * s.ll_russ_re * 0.1
    return e


# ---- Regionen: Wohnpreise und Sicherheitslage (Zustandsdaten 2015 Regionen, v331) ----
WOHNPREIS0 = {"Jerusalem": 1902, "Tel Aviv-Jaffa": 2737, "Bnei Brak": 1600, "Rischon LeZion": 1567, "Petach Tikwa": 1470, "Netanja": 1457,
              "Haifa": 1337, "Nazareth": 900, "Aschdod": 1345, "Be'er Scheva": 932, "Restregion Jerusalem": 1400, "Restregion Tel Aviv": 1900,
              "Restregion Zentrum": 1500, "Restregion Haifa": 1100, "Restregion Nord": 850, "Restregion Süd": 950, "Westjordanland": 1000}
REICHWEITE = {"Hamas": ({"Restregion Süd", "Aschdod", "Be'er Scheva"}, {"Tel Aviv-Jaffa", "Restregion Tel Aviv", "Bnei Brak", "Rischon LeZion",
                         "Petach Tikwa", "Netanja", "Restregion Zentrum", "Jerusalem", "Restregion Jerusalem"}),
              "Hisbollah": ({"Haifa", "Nazareth", "Restregion Haifa", "Restregion Nord"}, {"Tel Aviv-Jaffa", "Restregion Tel Aviv", "Bnei Brak",
                         "Rischon LeZion", "Petach Tikwa", "Netanja", "Restregion Zentrum"}),
              "Judäa und Samaria": ({"Jerusalem", "Restregion Jerusalem", "Westjordanland"}, set(WOHNPREIS0) - {"Jerusalem", "Restregion Jerusalem", "Westjordanland"}),
              # v338 (Lücke 237) der Iran trifft das ganze Land teilweise (Raketen als Vergeltung, Huthis)
              "Iran": (set(), set(WOHNPREIS0)),
              # v338 (Abweichung 78) Krieg mit Ägypten und Jordanien, Süden und Jordantal voll, der Rest halb (S)
              "Ägypten und Jordanien": ({"Restregion Süd", "Be'er Scheva", "Aschdod", "Westjordanland", "Restregion Nord"},
                                        set(WOHNPREIS0) - {"Restregion Süd", "Be'er Scheva", "Aschdod", "Westjordanland", "Restregion Nord"})}
def _lage0(r):
    if r in ("Restregion Süd", "Aschdod", "Be'er Scheva"): return 40.0
    if r in ("Jerusalem", "Restregion Jerusalem", "Westjordanland"): return 40.0
    if r in ("Haifa", "Nazareth", "Restregion Haifa", "Restregion Nord"): return 25.0
    return 20.0

# Bericht v33, Frage FB (Eichung eines vorhandenen Werts, unkritisch, markiert). Fehlbestand an Wohnungen beim Start. Schätzungen 2015/16
# 30.000 bis 40.000 (Bank of Israel, Braude, nur jüdischer Sektor) bis über 100.000 (Galant, Itzchaky). Bestand beim Start Einwohner durch
# 3,3, etwa 2,44 Millionen Wohnungen, 100.000 sind gut 4 %. Messwert KT_BESTAND0
BESTAND0 = float(os.environ.get("KT_BESTAND0", "0.96"))   # 260, 100.000 Wohnungen Fehlbestand (Galant 2016), Messwert
def regionen_neu(s):
    reg = W.M.D["regionen"]
    s.wohnpreis = dict(WOHNPREIS0); s.ew0 = {r: reg[r]["wb"] for r in reg}
    s.bestand = {r: BESTAND0 for r in reg}            # Wohnungsbestand im Verhältnis zum Bedarf 2015 (Bericht v33, FB)
    s.bau_pipeline = []                               # (fertig ab, Anteil am Bestand je Region)
    s.lage = {r: _lage0(r) for r in reg}; s.lage_reize = {r: [] for r in reg}; s.lage_start = dict(s.lage)

def bau_unterwegs(s):
    """35. Ein höherer Wohnungsbau ist beschlossen, aber noch nicht fertig. Dann erhöht kein Computer weiter."""
    pl = getattr(s, "bau_pipeline", None)
    return bool(pl) and "Wohnungsbau" in A.G and 45000 * verhaeltnis(s, "Wohnungsbau") > min(n for _, n in pl) + 1000

def regionen(s):
    if not hasattr(s, "wohnpreis"): regionen_neu(s)
    reg = W.M.D["regionen"]; tot = sum(R["wb"] for R in reg.values())
    if s.datum.month == 1 and s.datum.day <= 7:
        # Wohnungsbau auf Staatsland 45.000 im Jahr nach Einwohnern, Hebel des Gesetzes, fertig nach drei Jahren. Privater Bau 0 bis zur Eichung (Ü)
        n = 45000 * (verhaeltnis(s, "Wohnungsbau") if "Wohnungsbau" in A.G else 1.0)
        # v338 (Lücke 75) privater Bau, steigt mit dem Preis über 2015, die Mietpreisbremse bremst ihn auf Dauer (S)
        pv = sum(s.wohnpreis[r] / WOHNPREIS0[r] for r in s.wohnpreis) / max(1, len(s.wohnpreis))
        n += max(0.0, 10000 * (pv - 1) * 4) * (0.9 if opt_name(s, "Mietrecht") == "Mietpreisbremse" else 1.0)   # v338 (Lücke 197) −10 %
        s.bau_pipeline.append((s.datum.replace(year=s.datum.year + 3), n))
    fertig = [x for x in s.bau_pipeline if x[0] <= s.datum]
    for d, n in fertig:
        for r in reg:
            if r not in s.bestand or r not in s.ew0: continue   # Gaza nach dem gemeinsamen Staat ohne Wohnungsmarkt (Ü)
            s.bestand[r] += n * reg[r]["wb"] / tot / (s.ew0[r] / 0.73 / 3.3)   # Bestand 2015 = Einwohner durch 3,3
    s.bau_pipeline = [x for x in s.bau_pipeline if x[0] > s.datum]
    for r in reg:
        if r not in s.wohnpreis: continue
        ziel = WOHNPREIS0[r] * ((reg[r]["wb"] / s.ew0[r]) / s.bestand[r]) ** 2
        if "Mietrecht" in A.G and stufen(s, "Mietrecht") > 0: ziel *= 0.95
        if "Grunderwerbsteuer für Investoren" in A.G: ziel *= 1 - 0.25 * 0.5 * 0.10 * stufen(s, "Grunderwerbsteuer für Investoren")
        # v338 (Abweichung 48) Bebauungspläne senken die Wohnpreise in arabischen und drusischen Orten, nach deren Anteil an der Region
        if "Bebauungspläne für arabische und drusische Orte" in A.G:
            ad = reg[r]["anteile"].get("Arabische Bürger", 0) + reg[r]["anteile"].get("Drusen", 0)
            ziel *= faktor(s, "Bebauungspläne für arabische und drusische Orte", -1, "") ** ad
        s.wohnpreis[r] += _h(1) * (ziel - s.wohnpreis[r])
        for rz in s.lage_reize[r]: rz[0] *= 0.5 ** (WOCHE / 0.5)
        s.lage_reize[r] = [x for x in s.lage_reize[r] if x[0] > 0.1]
        v = _lage0(r)
        for e, (voll, teil) in REICHWEITE.items():
            if e not in s.bedrohung: continue   # v338 (Abweichung 78) Ägypten und Jordanien erst nach dem Kriegseintritt
            b = bedrohung(s, e) - EINHEIT0.get(e, 0.0)
            if r in voll: v += 0.5 * b
            elif r in teil: v += 0.25 * b
        rz = sorted((x[0] for x in s.lage_reize[r]), reverse=True)
        # v332: der stärkste Reiz zählt voll, jeder weitere nur zu einem Viertel (S)
        s.lage[r] = max(0.0, min(100.0, v + (rz[0] + 0.25 * sum(rz[1:]) if rz else 0.0)))

def _reiz_setzen(reize, wert, marke):
    """Vorschlag (Entscheidung offen, 6. Dezember 2026). Eine Anschlagswelle stapelt sich auch in der Sicherheitslage nicht (beim Anlass
    seit der Entscheidung vom 4. Dezember). Die Wochen einer Welle derselben Einheit teilen sich einen Reiz, jede weitere Woche frischt
    ihn auf ihre Stärke auf, statt einen neuen zu setzen. Gemessen stand die Lage sonst ab 2016 in allen Regionen bei 100 (Krieg),
    weil Judäa und Samaria bei Bedrohung um 45 jede Woche einen Reiz der Stärke 19 setzt und jeder weitere zu einem Viertel zählt."""
    if marke is None: reize.append([wert]); return
    for x in reize:
        if len(x) > 1 and x[1] == marke: x[0] = max(x[0], wert); return
    reize.append([wert, marke])

def lage_reiz(s, einheit, staerke, rakete=False, welle=False):
    if not hasattr(s, "lage_reize"): return
    marke = ("welle", einheit) if (welle and "welle_lage" not in W._os_aus()) else None
    voll, teil = REICHWEITE.get(einheit, (set(), set()))
    wirk = min(0.9, 0.6 * verhaeltnis(s, "Verteidigungsbudget") ** 0.25)
    E_ = gegen(s, "Iran")
    usa_hilfe = einheit == "Iran" and bool(E_) and E_.get("ziel") == "Iran" and E_.get("usa")   # v338 (Lücke 169) nur mit Hilfe der USA
    if rakete and staerke > 60 and not usa_hilfe: wirk *= 0.5   # v338 (Lücke 47) Überlastung
    abw = (1 - wirk * 0.58) if rakete else 1.0
    for r in voll: _reiz_setzen(s.lage_reize[r], staerke * abw, marke)
    for r in teil: _reiz_setzen(s.lage_reize[r], staerke * 0.5 * abw, marke)

DIENST = ("Wehrdienstdauer", "Wehrdienst für Ultraorthodoxe", "Zivildienst für arabische Bürger")
def berufsarmee(s): return (getattr(s, "erledigt", {}) or {}).get("Berufsarmee") == 1

def opt_name(s, g):
    if g not in A.G or not A.G[g]["achsen"]: return None
    if g in DIENST and berufsarmee(s): return "entfällt"   # v338 (Lücke 209) bei der Berufsarmee fallen die Dienstpflichten weg
    e = next(iter(A.G[g]["achsen"].values()))
    return None if e["betrag"] else e["opts"][max(0, min(len(e["opts"]) - 1, _opt_index(s, g)))][0]   # v338 (Abweichung 77) mit Inkrafttreten

def armee(s):
    z = 70.8 * verhaeltnis(s, "Verteidigungsbudget") ** 0.25
    # v338 (Lücke 113, Doc Zustand der Armee) Pflicht für Ultraorthodoxe +5 %, Freistellung −5 %, je 2 Monate Wehrdienst über oder
    # unter 32 ±5 % (Monate = 32 mal Verhältnis zum Start, Ü), Berufssoldaten (jetzt durch Start) hoch 0,25
    if "Wehrdienst für Ultraorthodoxe" in A.G: z *= {"Pflicht mit Strafen": 1.05, "Freistellung": 0.95}.get(opt_name(s, "Wehrdienst für Ultraorthodoxe"), 1.0)
    if "Wehrdienstdauer" in A.G: z *= max(0.1, 1 + 0.05 * (32 * verhaeltnis(s, "Wehrdienstdauer") - 32) / 2)
    # v338 (Lücke 209) bei der Berufsarmee sind die Berufssoldaten die ganze Truppe, ihre Zahl wirkt voll (Ü hoch 1 statt 0,25)
    z *= {"halbe Zahl": 0.5, "doppelte Zahl": 2.0}.get(opt_name(s, "Zahl der Berufssoldaten"), 1.0) ** (1.0 if berufsarmee(s) else 0.25)
    s.armee += _h(1) * (z - s.armee)
    s.armee -= 1.0 * last(s, "groß") + 0.2 * last(s, "Kontrolle")

# ---- Proteste wegen Kennzahlen (Schritt 9b) ----
KZ_GEWICHT = {"wohnen": {"Säkulares Zentrum": 1, "Säkulare Peripherie": 1, "Traditionelle": 0.5},
              "inflation": {"Säkulare Peripherie": 1, "Traditionelle": 1, "Säkulares Zentrum": 0.5, "Arabische Bürger": 0.5},
              "arbeitslos": {"Säkulare Peripherie": 1, "Arabische Bürger": 0.5, "Säkulares Zentrum": 0.5},
              "armut": {"Säkulare Peripherie": 1, "Traditionelle": 0.5, "Arabische Bürger": 0.5},
              "gewalt": {"Arabische Bürger": 1, "Drusen": 0.5},
              # 202 (DG, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr, Werte S). Wegen der Sicherheitslage protestiert ein
              # Milieu nur, wenn es die Achse Sicherheit stark gewichtet, für alle Milieus dieselbe Regel. Kernachse (Gewicht ab 30)
              # 0,5 wie bisher, Nebenachse (ab 20) 0,25, Randachse 0. Vorher alle Milieus 0,5. Damit Säkulare Peripherie, Traditionelle,
              # Nationalreligiöse und Russischsprachige 0,5, arabische Bürger und Drusen 0,25, Säkulares Zentrum (15) und
              # Ultraorthodoxe (10) 0. Gemessen in 8 Läufen 2015 bis 2018, 15 Proteste der Ultraorthodoxen wegen Sicherheit, je
              # Protest verlieren Shas und UTJ bis zu 16 Punkte Zufriedenheit. Die übrigen Kennzahlen stehen schon nur bei Milieus,
              # die Wirtschaft mindestens als Nebenachse gewichten. KT_AUS=kz_achse (alle 0,5)
              "sicherheit": {m: (0.5 if "kz_achse" in (os.environ.get("KT_AUS") or "").split(",") else (0.5 if W.M.D["gewichte"].get(m, {}).get("S", 0) >= 30 else (0.25 if W.M.D["gewichte"].get(m, {}).get("S", 0) >= 20 else 0.0))) for m in MIL},
              "versorgung": {"Säkulares Zentrum": 0.5},
              "uni": {"Säkulares Zentrum": 0.5}}   # v338 (Lücke 255) Protest wegen der Universitäten
_DRUCK_MEMO = {}   # Laufzeit: gleiches Ergebnis, der Schlüssel enthält alle Eingangswerte der Rechnung
def druck_milieu(s, m):
    L = s.land; reg = W.M.D["regionen"]
    uni = _d(-60 * verhaeltnis(s, "Hochschulbudget") ** 0.5 * faktor(s, "Studiengebühren", 1, "leicht"), -50, -30)   # v338 (Lücke 255) wie in druck
    hw, hl = hasattr(s, "wohnpreis"), hasattr(s, "lage")
    key = (m, tuple([(v["wb"], v["anteile"][m]) for v in reg.values()]), tuple(s.wohnpreis.items()) if hw else None, L["inflation"], L["arbeitslos"], s.armut[m], s.gewalt[m], tuple(s.lage.items()) if hl else None, L["versorgung"], uni)
    d = _DRUCK_MEMO.get(key)
    if d is not None: return dict(d)
    def regdruck(werte, ab, voll):
        w = sum(reg[r]["wb"] * reg[r]["anteile"][m] for r in werte); 
        return sum(reg[r]["wb"] * reg[r]["anteile"][m] * _d(werte[r], ab, voll) for r in werte) / w if w else 0.0
    wp = {r: s.wohnpreis[r] / WOHNPREIS0[r] for r in s.wohnpreis} if hw else {}
    d = {"wohnen": regdruck(wp, 0.9, 1.2) if wp else 0.0, "inflation": _d(L["inflation"], 3, 8), "arbeitslos": _d(L["arbeitslos"], 6, 10),
         "armut": _d(s.armut[m] - ARMUT0[m], 2, 8), "gewalt": _d(s.gewalt[m], 2, 7),
         "sicherheit": regdruck(s.lage, 30, 70) if hl else 0.0, "versorgung": _d(-L["versorgung"], -50, -30), "uni": uni}
    if len(_DRUCK_MEMO) > 4000: _DRUCK_MEMO.clear()
    _DRUCK_MEMO[key] = d
    return dict(d)

def proteste_kennzahlen(s, rnd):
    for m in MIL:
        an = W.M.D["anteile"][m]; hart = an["prinz"] + an["kompr"]; dr = druck_milieu(s, m)
        for k, gw in KZ_GEWICHT.items():
            if m not in gw: continue
            key = ("kennzahl", m, k); laeuft = s.proteste.get(key)
            if laeuft:
                if dr[k] < 0.3 or s.datum >= laeuft + datetime.timedelta(weeks=8):
                    del s.proteste[key]; s.sperre[key] = s.datum + datetime.timedelta(days=182); s.melde(f"Protest {m} wegen {k} endet")
                else:
                    for f in (s.regierung.get("koalition") or ())[1:]:
                        if m in A.ZIEL.get(_V.HAUPT[f], []) and f in getattr(s, "zufrieden", {}): s.zufrieden[f] -= 2
                continue
            if s.sperre.get(key) and s.datum < s.sperre[key]: continue
            if dr[k] > 0.3 and rnd.random() < 0.08 * (dr[k] - 0.3) / 0.7 * gw[m] * ORG[m] * hart / 0.4:
                # v338 (Lücke 152) Größe 1 bis 3 nach dem Druck (S, wie beim Ärger), alle Gesetze zur Kennzahl werden Thema
                st_ = 1 if dr[k] < 0.5 else (2 if dr[k] < 0.75 else 3)
                s.protest_stufe = getattr(s, "protest_stufe", {}); s.protest_stufe[key] = st_
                s.proteste[key] = s.datum; s.melde(f"Protest {m} wegen {k} (Druck {dr[k]:.2f}, Stufe {st_})")
                from . import themen as _TH   # v338 (Lücke 95) die Gesetze zur Kennzahl werden Thema, die Wichtigkeit ihrer Achse steigt
                for g_, r_ in VERBESSERT.get(k, []):
                    if g_ in A.G:
                        _TH.setze_thema(s, g_, "Protest", 8)
                        ax_ = next(iter(A.G[g_]["achsen"]), None)
                        if ax_: _wichtig(s, ax_, 0.1)
                if k in ("wohnen", "inflation", "armut"): from . import milieus as _MI; _MI.stroemung(s, "W", -3)   # v338 (Lücke 27) Lebenshaltungskosten, Richtung Sozialstaat (S)
                if k == "sicherheit": from . import milieus as _MI; _MI.stroemung(s, "S", 3)   # v338 (Lücke 254) Richtung harte Linie (S)


# ---- Einzeltäter und Anschläge auf Politiker (Proteste und Unruhen, v331) ----
def gewalt_wichtigkeit(s):
    """v338 (Lücke 75) hohe Gewalt hebt die Wichtigkeit von Freiheit und Ordnung, monatlich nach dem stärksten Druck (S)."""
    d = max(druck_milieu(s, m)["gewalt"] for m in MIL)   # v338 (Lücke 124) wöchentlich ein Viertel
    if d > 0.3: _wichtig(s, "F", 0.0125 * d)

def gewalt_innen(s, rnd):
    from . import politiker as PO
    for m in ("Nationalreligiöse", "Traditionelle"):
        k = W.M.D["anteile"][m]["kompr"] * 100
        p = max(0.0, k - 15) * 0.01 * GEWALTNEIGUNG[m]
        if p and rnd.random() < wochen_chance(p):
            reiz_bedrohung(s, "Judäa und Samaria", 5, rot=True); reiz_beziehung(s, "EU", 1 * -1); reiz_beziehung(s, "Autonomiebehörde", -1)
            s.melde(f"Anschlag eines Einzeltäters aus dem Milieu {m} auf Palästinenser")
    for m in MIL:
        sp = s.spannung[m]
        if sp <= 70: continue
        k = ("politikeranschlag", m)
        if s.sperre.get(k) and s.datum < s.sperre[k]: continue
        if rnd.random() < wochen_chance(0.005 * (sp - 70) * GEWALTNEIGUNG[m]):
            kern = [a for a in "SNRWF" if W.M.D["gewichte"][m].get(a, 0) >= 30]
            # v338 (Lücke 133) Ziel ist, wessen Position auf einer Kernachse außerhalb der Schmerzgrenze des Milieus liegt, gemessen von
            # der Position der Prinzipientreuen mit ihrer Grenze 60 (Ü, Doc Beispiel der Ultraorthodoxen)
            ziele = [q for q in PO.aktive(s) if any(abs(q["pos"][a] - PO._gruppen_pos(m, "prinz", a)) > 60 for a in kern)]
            if not ziele: continue
            q = max(ziele, key=lambda x: x["bek"]); s.sperre[k] = s.datum + datetime.timedelta(days=3652)
            if rnd.random() < 0.5:
                q["status"] = "tot"; s.melde(f"Anschlag auf {q['name']} aus dem Milieu {m}, er stirbt")
                if q.get("chef") and q["partei"]: PO.nachfolge(s, q["partei"], rnd)
                f = q.get("fraktion")
                for m2 in MIL:
                    if m2 != m and f: s.reize.append([m2, 10.0, f, 0.0, 8 / 52])
                # v338 (Lücke 49) Ärger und Verhältnis −1 gegen das Milieu des Täters, die Wichtigkeit der Achse des Streits steigt
                from . import verhaeltnisse as VH
                VH.schieben(s, [(m2, m) for m2 in MIL if m2 != m], -1.0)
                if kern: _wichtig(s, kern[0], 0.2)
            else:
                _BEa.stoss(q, 10); s.melde(f"Anschlag auf {q['name']} aus dem Milieu {m}, er überlebt verletzt")
                f = q.get("fraktion")
                for m2 in MIL:
                    if m2 != m and f: s.reize.append([m2, 5.0, f, 0.0, 8 / 52])   # v338 halbe Freude

def wochen_chance(p_jahr): return 1 - (1 - min(0.99, p_jahr)) ** (1 / 52)


# ---- v338 (Lücke 8) Haltung aus der Wirkung und Eigennutz bei der Sperrklausel, monatlich ----
def haltung_wirkung(s):
    """Doc Achsenwerte je Option, Wirkung statt Achse. Mehr will eine Partei, je stärker ihre Milieus spüren, was das Gesetz bewegt.
    Ab Signal 1 will sie mehr (S). Über 4 % Defizit will niemand mehr, Parteien mit Marktlinie wollen dann weniger (S)."""
    L = s.land; H = A.HALTUNG_DYN
    for g in A.WIRKUNG: H[g] = {}
    if A.KLEINE_MIN:
        _MG[0] = {m: _milieu_groesse(m) for m in KV_SEITE}
        try:
            H[A.KULTUR_VERTEILUNG] = {p: kultur_richtung(s, p) for p in A.POS}   # Nachtrag 4, B3 e
            kultur_gewichte(kultur_stufe(s))
        finally: _MG[0] = None
    for p in A.POS:
        z = A.ZIEL.get(p) or []
        if not z: continue
        sig = {"Polizeibudget": max(s.gewalt[m] / GEWALT0[m] for m in z if m in GEWALT0) - 0.2 if any(m in GEWALT0 for m in z) else 0.0,
               "Straßen und Bahn": (sum(PROFIL[m]["an"] for m in z if m in PROFIL) / max(1, len(z)) / 50
                                    + (0.5 if "Säkulare Peripherie" in z else 0.0)) * (1 + max(0.0, 60 - L.get("infra", 60.0)) / 30) - 0.5,
               "Forschung und Innovation": A.w(p, "W") / 2 * (1 + _d(-L["wachstum"], -3, -1)) - 0.5,
               "Förderung erneuerbarer Energien": L.get("ausstoss", 100.0) / 110 * (1.0 if A.POS[p]["W"] < 0 else 0.7)}
        for g, x in sig.items():
            r = 1 if x >= 1 else 0
            if L["defizit"] > 4: r = -1 if A.POS[p]["W"] >= 0 else 0
            H[g][p] = r
    sperrklausel(s)

def _pfall(a, h): return 0.5 * (1 + math.erf((h * 100 - a) / (0.8 * math.sqrt(2))))

def sperrklausel(s):
    """Doc Sperrklausel, Eigennutz. Gefährdet über 20 % Chance zu scheitern, sicher unter 5 %, nach der letzten öffentlichen Umfrage."""
    from .regierung import FRAKTION_DER_LISTE
    g = "Sperrklausel"; ax = A.G[g]["achsen"]["F"]; c = ax["start"]; W_ = A.SPERR_WERTE
    um = getattr(s, "umfrage_anteile", None) or getattr(s, "umfrage_echt", None)
    if not um: return
    an = {}
    for L_, a in um.items():
        f = FRAKTION_DER_LISTE.get(L_)
        if f: an[f] = an.get(f, 0.0) + 100 * float(a)
    H = A.HALTUNG_DYN.setdefault(g, {}); A.SPERR_ROT = set()
    for f, a in an.items():
        p = _V.HAUPT.get(f)
        if p not in A.POS: continue
        n = len(W_); ideal = min(range(n), key=lambda i: sum(A.w(p, x) * (ax["opts"][i][1] - A.POS[p][x]) ** 2 for x in ["F"]))
        gef = [_pfall(a, h) > 0.2 for h in W_]
        wunsch = ideal
        if not gef[c]:
            if any(gef[i] for i in range(c + 1, n)): A.SPERR_ROT.add(p)
            erste = next((i for i in range(n) if gef[i]), n)
            wunsch = min(wunsch, erste - 1)
            typ = _V.CH.get(f, {}).get("typ")
            if typ in ("Karrierist", "Egoist") and ideal + 1 < n and _pfall(a, W_[ideal + 1]) < 0.05 \
               and any(_pfall(b, W_[ideal + 1]) > 0.2 for f2, b in an.items() if f2 != f): wunsch = ideal + 1
        else:
            sicher = [i for i in range(n) if not gef[i]]
            if sicher: wunsch = max(ideal - 2, min(ideal, max(sicher)))
        H[p] = 0 if wunsch == c else (1 if wunsch > c else -1)

def huerde_setzen(s):
    """Beschlossene Sperrklausel gilt ab der nächsten Wahl, auch für Umfragen und die Rechnung der Listen."""
    import sys
    from . import sitze as SZ
    SZ.HUERDE = A.SPERR_WERTE[A.G["Sperrklausel"]["achsen"]["F"]["start"]]
    if "block3" in sys.modules: sys.modules["block3"].HUERDE = SZ.HUERDE * 100
    s.melde(f"Sperrklausel jetzt {SZ.HUERDE * 100:.2f} %")


# ---- v338 (Lücke 48) weitere Wirkungen je Gesetz ----
_AR, _UO, _NR, _SZ, _DR = "Arabische Bürger", "Ultraorthodoxe", "Nationalreligiöse", "Säkulares Zentrum", "Drusen"
SPANNUNG_G = {   # (Gesetz, Option) -> Milieu -> Punkte Innere Spannung (S, 10 je Pfeil), gegen den Start gerechnet
    ("Nationalstaatsgesetz", "ja"): {_AR: 10, _DR: 10}, ("Staat aller Bürger", "ja"): {_AR: -10},
    ("Wehrdienst für Ultraorthodoxe", "Pflicht mit Strafen"): {_UO: 10}, ("Zivildienst für arabische Bürger", "ja"): {_AR: 10},
    ("Befugnisse von Polizei und Sicherheitsdienst", "ohne Erlaubnis und Demonstrationsverbote"): {_AR: 10, _UO: 5, _SZ: 5},
    ("Jüdisches Gebet auf dem Tempelberg", "ja"): {_AR: 10},
    ("Familienzusammenführung und Staatsbürgerschaft", "Entzug mit Ausweisung bei Illoyalität"): {_AR: 10},
    ("Richterwahl und Gerichte", "Regierungsmehrheit wählt und Knesset überstimmt"): {_SZ: 10},
    ("Außenposten", "räumen"): {_NR: 10}, ("Durchsetzung gegen illegales Bauen", "Kaminitz-Gesetz"): {_AR: 10},
    ("Durchsetzung gegen illegales Bauen", "Anerkennung und Legalisierung"): {_AR: -5},
    ("Wahlen verschieben", "ja"): {m: 10 for m in MIL},
    # v338 (Lücke 217, Doc 3640 und 4378) erzwungene Umsiedlung und Räumungen über die Zukunft von Judäa und Samaria (S)
    ("Ausreise der Palästinenser", "erzwungene Umsiedlung"): {_AR: 10, _SZ: 5},
    ("Zukunft von Judäa und Samaria", "Staat mit den Siedlungsblöcken"): {_NR: 5},
    ("Zukunft von Judäa und Samaria", "Staat in den Grenzen von 1967"): {_NR: 10},
    ("Zukunft von Judäa und Samaria", "Rückzug mit Rückkehrrecht"): {_NR: 10}}
SPANNUNG_BETRAG = {"Förderprogramm für arabische und drusische Gemeinden": {_AR: -5, _DR: -5},
                   "Bebauungspläne für arabische und drusische Orte": {_AR: -5, _DR: -5}}

def spannung_gesetze(s):
    out = {}
    for (g, o), d in SPANNUNG_G.items():
        if opt_name(s, g) == o:
            for m, x in d.items(): out[m] = out.get(m, 0.0) + x
    if A.KLEINE_MIN and "Kultur- und Sportbudget" in A.G:   # Nachtrag 4, B3 d, Spannung leicht ↓, 2 Punkte je Verdopplung (S)
        x_ = 2.0 * math.log2(verhaeltnis(s, "Kultur- und Sportbudget"))
        for m in MIL: out[m] = out.get(m, 0.0) - x_
    for g, d in SPANNUNG_BETRAG.items():
        if g in A.G and stufen(s, g) > 0:
            for m, x in d.items(): out[m] = out.get(m, 0.0) + x
    if not hasattr(s, "spannung_g0"): s.spannung_g0 = dict(out)
    return {m: out.get(m, 0.0) - s.spannung_g0.get(m, 0.0) for m in dict.fromkeys([*out, *s.spannung_g0])}

def abwanderung_faktor(s, m):
    """Einkommensteuer hebt die Abwanderung von Arbeitskräften, Richterwahl mit Regierungsmehrheit die der Säkularen, Zivilehe senkt sie (S)."""
    f = 1.0
    for g in ("Einkommensteuer niedrig und mittel", "Einkommensteuer hoch"):
        if g in A.G: f *= verhaeltnis(s, g) ** 0.2
    if m == _SZ:
        f *= {"Regierungsmehrheit wählt und Knesset überstimmt": 1.3, "Politiker in der Mehrheit": 1.1}.get(opt_name(s, "Richterwahl und Gerichte"), 1.0)
        f *= {"für alle": 0.95, "für alle mit Ehe für alle": 0.93}.get(opt_name(s, "Zivilehe"), 1.0)
        if "erzwungene Umsiedlung" in (getattr(s, "rot_aktiv", {}) or {}): f *= 1.3   # v338 (Lücke 195) wie die Richterwahl (S)
    # v338 (Lücke 225) Zivilehe senkt die Abwanderung aller Säkularen, bei den Russischsprachigen treiben keine Zivilehe und die
    # Konversion nur über das Oberrabbinat ins Ausland, offene Konversion hält (S, gleiche Stärke wie beim Zentrum)
    if m == "Säkulare Peripherie":
        f *= {"für alle": 0.95, "für alle mit Ehe für alle": 0.93}.get(opt_name(s, "Zivilehe"), 1.0)
    if m == "Russischsprachige":
        f *= {"für alle": 0.95, "für alle mit Ehe für alle": 0.93, "nur für Konfessionslose": 1.05}.get(opt_name(s, "Zivilehe"), 1.0)
        f *= {"Oberrabbinat auch fürs Rückkehrgesetz": 1.1, "alle Strömungen": 0.95}.get(opt_name(s, "Konversion"), 1.0)
    return f

def daempfung_medien(s):
    """Aufsicht über öffentliche Medien ja dämpft, wie stark Skandale wirken (S ×0,75)."""
    return 0.75 if opt_name(s, "Staatliche Aufsicht über öffentliche Medien") == "ja" else 1.0

def daempfung_zensur(s):
    """Militärzensur ja dämpft, wie stark Verluste auf die Zufriedenheit wirken (S ×0,75)."""
    return 0.75 if opt_name(s, "Militärzensur") == "ja" else 1.0

def einmalig(s, g, d):
    """Einmalige Wirkungen beim Beschluss."""
    o = opt_name(s, g)
    if g == "Staatsunternehmen" and o == "privatisieren":
        s.land["schuld"] -= 10.0 / s.land["bip"] * 100; s.land["welt"] += 0.3   # einmalig Einnahmen und Wachstum (S)
        for m in MIL: aerger(s, m, 2.0 * PROFIL[m]["an"] / 50)                     # Arbeitnehmer unzufriedener
    if g == "Staatsunternehmen" and o == "verstaatlichen":   # v338 (Lücke 220) umgekehrt, einmalig Ausgaben, Wachstum −, Arbeitnehmer zufriedener
        s.land["schuld"] += 10.0 / s.land["bip"] * 100; s.land["welt"] -= 0.3
        for m in MIL: freude(s, m, 2.0 * PROFIL[m]["an"] / 50)
    # v338 (Lücke 222) Atomwaffensperrvertrag als Dauerwirkung über die Auslöser in rotelinien, nicht mehr einmalig
    if g == "Gebetsbereich an der Klagemauer" and o == "ja": reiz_beziehung(s, "USA", 1)   # v338 (Lücke 207)
    if g == "Ausnahmezustand" and o == "aufgehoben": s.land["aufklaerung"] -= 3   # Verwaltungshaft fällt weg (S)


# ---- v338 (Lücke 49, Doc Proteste und Unruhen) Unruhen mit Dauer und Folgen ----
GEGNER = {"Arabische Bürger": ["Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Russischsprachige"],
          # v338 (Lücke 257, Doc Ziele der Gewalt) Peripherie gegen die Polizei, Nationalreligiöse gegen Palästinenser und Soldaten,
          # Russischsprachige gegen niemanden, nur Traditionelle auch gegen Araber
          "Nationalreligiöse": [], "Traditionelle": ["Arabische Bürger"], "Säkulare Peripherie": [],
          "Ultraorthodoxe": [], "Russischsprachige": [], "Drusen": [], "Säkulares Zentrum": []}

UNRUHEN_ANSCHLAG = "unruhen_anschlag" not in os.environ.get("KT_AUS", "").split(",")   # 275 (FM, Entscheidung vom 12. Dezember 2026), Messschalter KT_AUS=unruhen_anschlag
def unruhen_beginnen(s, m, rnd):
    """Dauer 1 bis 3 Wochen. Gegen die Polizei Sicherheitslage +20 in den Regionen des Milieus und Ärger bei den Gegnern. Arabische
    Bürger und jüdische Milieus gegeneinander dazu Diskriminierung durch ein Ereignis beim anderen Milieu und Verhältnis −1.
    Nationalreligiöse gegen Palästinenser ein Reiz auf den Rückhalt in Judäa und Samaria und die rote Linie bei EU und Autonomiebehörde.
    Beim Säkularen Zentrum statt Gewalt Streik und Verweigerung. Die Regierung entscheidet hart (schneller vorbei, Diskriminierung beim
    Milieu) oder deeskalierend (dauert länger), der Verteidiger nach seiner Linie bei Sicherheit (S, ab 30 hart)."""
    from . import verhaeltnisse as VH
    s.unruhen = getattr(s, "unruhen", {})
    f = _verteidiger(s) or (s.regierung.get("koalition") or (None,))[0]
    hart = bool(f) and A.POS[_V.HAUPT[f]]["S"] >= 30
    dauer = rnd.randint(1, 3) + (0 if hart else 1)
    s.unruhen[m] = s.datum + datetime.timedelta(weeks=dauer)
    if m == "Säkulares Zentrum":
        s.melde(f"Streik und Verweigerung im Milieu {m} (Spannung {s.spannung[m]:.0f})")
        # v338 (Befund 98) kein eigener Ärger beim Streik, das Doc nennt nur Wachstum −0,1 und Armee −0,2 je Woche wie Stufe 3
        return
    s.melde(f"Unruhen {m} (Spannung {s.spannung[m]:.0f}), die Regierung {'greift hart durch' if hart else 'deeskaliert'}")
    reg = W.M.D["regionen"]
    for r in reg:
        if reg[r]["anteile"].get(m, 0) >= 0.2 and hasattr(s, "lage_reize"): s.lage_reize[r].append([20.0])
    gegner = GEGNER.get(m, [])
    for g in gegner: aerger(s, g, 5.0 * VH.UNRUHE_GEGNER)
    if m == "Arabische Bürger" or "Arabische Bürger" in gegner:
        for g in gegner: VH.diskriminierung_ereignis(s, g, VH.UNRUHE_GEGNER)
        VH.unruhen(s, [m] + gegner)
    # 275 (FM, Nachtrag 3, EK b, Entscheidung von Pascal vom 12. Dezember 2026, Messschalter KT_AUS=unruhen_anschlag). Unruhen zwischen arabischen
    # Bürgern und jüdischen Milieus wirken auf die Stimmung wie ein Anschlag mittlerer Stärke (Doc Strömungen und Ereignisse, Zeile
    # Anschlag, Stärke 50 bis 99, S). Stimmung auf Sicherheit Richtung harte Linie 15, Ordnung 5, Wichtigkeit Sicherheit +0,2, ohne
    # Anlass für einen Einsatz. Vorbild Mai 2021, Lod, Akko, Ramla. Das Doc kennt bei Unruhen nur Diskriminierung und Verhältnis −1
    if UNRUHEN_ANSCHLAG and (m == "Arabische Bürger" or "Arabische Bürger" in gegner):
        k_ = ("stimmung", "Unruhen")
        if not (s.sperre.get(k_) and s.datum < s.sperre[k_]):
            s.sperre[k_] = s.datum + datetime.timedelta(weeks=4)
            s.stimmung.append([15, 0.0])
            from . import milieus as _MIu; _MIu.stroemung(s, "F", 5)
            _wichtig(s, "S", 0.2)
    if m == "Nationalreligiöse":
        reiz_bedrohung(s, "Judäa und Samaria", 5, rot=True); reiz_beziehung(s, "EU", -1); reiz_beziehung(s, "Autonomiebehörde", -1)
    if hart: VH.diskriminierung_ereignis(s, m)

def unruhen_woche(s):
    for m, bis in list(getattr(s, "unruhen", {}).items()):
        if s.datum >= bis:
            del s.unruhen[m]; s.melde(f"Unruhen {m} enden")
            s.__dict__.setdefault("unruhe_pause", {})[m] = s.datum + datetime.timedelta(days=182)   # v338 (Befund 98, Entscheidung vom 3. Dezember 2026)


def anschlag_von_aussen(s, rnd):
    """Vergeltung nach einem verdeckten Einsatz, Anschlag auf den Minister mit der härtesten Position bei Sicherheit (Vorbild Ze'evi 2001)."""
    from . import politiker as PO
    k = ("politikeranschlag", "außen")
    if s.sperre.get(k) and s.datum < s.sperre[k]: return
    mins = [q for q in PO.aktive(s) if q.get("amt") and q["amt"] not in ("Bürgermeister", "Staatspräsident")]
    if not mins: return
    q = max(mins, key=lambda x: x["pos"]["S"]); s.sperre[k] = s.datum + datetime.timedelta(days=3652)
    if rnd.random() < 0.5:
        q["status"] = "tot"; s.melde(f"Anschlag auf {q['name']} als Vergeltung, er stirbt")
        if q.get("chef") and q["partei"]: PO.nachfolge(s, q["partei"], rnd, alt=q)
    else:
        _BEa.stoss(q, 10); s.melde(f"Anschlag auf {q['name']} als Vergeltung, er überlebt verletzt")
    _anschlag_aerger(s, 20, "Hamas")


def rating_sofort(s):
    """v338 (Lücke 54) bei Beginn oder Ausweitung eines großen Krieges wird das Rating sofort noch einmal geprüft (ein Minuspunkt)."""
    L = s.land; i = RATING.index(L["rating"])
    p = -1 - (L["schuld"] > 70) - (L["defizit"] > 3)
    if p <= -2: L["rating"] = RATING[max(0, i - 1)]; s.melde(f"Rating sinkt mit dem Krieg auf {L['rating']}")


def obergrenze_abzug(s):
    """v338 (Lücke 76, Doc Gegenprobe Obergrenze und Ausstoß) Die Obergrenze der allgemeinen Zufriedenheit sinkt mit Mehrwertsteuer und
    Kraftstoffsteuer über dem Start, mit Straßen und Bahn unter 80 und mit dem Ausstoß (zusammen höchstens 4,6 Punkte, S).
    Gezählt wird nur die Änderung gegen den Start, als Abzug von der Laune aller."""
    L = s.land
    a = 0.0
    if "Mehrwertsteuer" in A.G: a += 2.0 * max(0.0, verhaeltnis(s, "Mehrwertsteuer") - 1) * 10
    if "Kraftstoffsteuer" in A.G: a += 1.0 * max(0.0, verhaeltnis(s, "Kraftstoffsteuer") - 1) * 10
    a += max(0.0, 80 - L.get("infra", 60.0)) / 20
    a += min(4.6, max(0.0, (L.get("ausstoss", 100.0) - 100) / 10 * 4.6 / 3))
    if A.KLEINE_MIN and "Kultur- und Sportbudget" in A.G: a -= 0.5 * math.log2(verhaeltnis(s, "Kultur- und Sportbudget"))   # B3 d (S)
    if not hasattr(s, "_obergrenze0"): s._obergrenze0 = a
    s._obergrenze = a
    return -(a - s._obergrenze0)
OBERGRENZE_BEZUG = "obergrenze_bezug" not in (os.environ.get("KT_AUS") or "").split(",")   # 309, Messschalter
def obergrenze_bezug(s):
    """309 (Eichrunde 1.2, Berichtigung) Die Leute gewöhnen sich daran wie an die übrigen Lebenslagen (ll_bezug, Lücke in einem Jahr halbiert).
    Vorher blieb der Abzug für immer, bis 2027 wuchs er auf 2 bis 6 Punkte für jede Regierung, egal wer sie führte."""
    if OBERGRENZE_BEZUG and hasattr(s, "_obergrenze0"): s._obergrenze0 += _h(1) * (getattr(s, "_obergrenze", s._obergrenze0) - s._obergrenze0)


def generalstreik(s):
    """v338 (Lücke 79) Stufe 3 beim Säkularen Zentrum, Generalstreik und Verweigerung, je Woche Wachstum −0,1 und Armee −0,2."""
    k = ("gesetz", "Säkulares Zentrum")
    stufe3 = any(getattr(s, "protest_stufe", {}).get(x) == 3 for x in getattr(s, "proteste", {}) if x[1] == "Säkulares Zentrum")
    # v338 (Lücke 151) Unruhen beim Säkularen Zentrum wirken wie Stufe 3, Streik und Verweigerung
    if stufe3 or "Säkulares Zentrum" in getattr(s, "unruhen", {}):
        s.land["wachstum"] -= 0.1; s.armee -= 0.2

def kzk_kosten(s, rnd):
    """v338 (Lücke 79) der Kampf zwischen den Kriegen kostet Budget, setzt kleine Reize bei den Zielen und bei Zielen in Syrien bei
    Russland und löst gelegentlich Vergeltung aus. Monatlich (S)."""
    if not kzk(s): return   # v338 (Lücke 124) wöchentlich ein Viertel
    s.land["kzk_kosten"] = s.land.get("kzk_kosten", 0.0) + 0.5 / 52          # 0,5 Mrd. im Jahr (S)
    reiz_bedrohung(s, "Hisbollah", 0.25, rot=True); s.beziehung["Russland"]["reize"].append([-0.25])
    if rnd.random() < 1 - 0.95 ** 0.25: _anschlag_aerger(s, 10, "Hisbollah", grund="kzk"); s.melde("Vergeltung für den Kampf zwischen den Kriegen")


# ---- Nachtrag 4, B3 e (KT_AN=kleine_ministerien). Verteilung der Kulturförderung, Stufen 1 (ganz Peripherie) bis 5 (ganz Zentrum),
# 3 neutral, Start 4 (2015 ging der Großteil an die großen Häuser im Zentrum, Regev legte im Finanzausschuss die Karte der Verteilung
# 2015 vor und verschob die Förderung Richtung Peripherie, Israel National News). Seiten, Säkulares Zentrum für Zentrum voll, Säkulare
# Peripherie für Peripherie voll, Traditionelle für Peripherie halb, übrige egal. Die begünstigte Seite hat Freude d (Abstand zu 3),
# die andere Ärger 1,5 mal d² (Verlustaversion, S), beides mal Kulturbudget gegen 2015. Die Wunschstufe einer Partei ist die Stufe
# mit der größten Summe ihrer Zielmilieus, nach deren Größe gewichtet ----
KV_START = 4
KV_SEITE = {"Säkulares Zentrum": 1.0, "Säkulare Peripherie": -1.0, "Traditionelle": -0.5}
def kultur_stufe(s):
    return int(max(1, min(5, KV_START + round(float(s.erledigt.get(A.KULTUR_VERTEILUNG, 0))))))
def kultur_wert(m, stufe):
    f = KV_SEITE.get(m, 0.0); d = abs(stufe - 3)
    if not f or not d: return 0.0
    guenstig = (stufe > 3) == (f > 0)
    return abs(f) * (d if guenstig else -1.5 * d * d)
_MG = [None]   # Laufzeit, Größen der Milieus während eines Aufrufs von haltung_wirkung (wöchentlich) einmal gerechnet (gleiches Ergebnis)
def _milieu_groesse(m):
    if _MG[0] is not None and m in _MG[0]: return _MG[0][m]
    return sum(R["wb"] * R["anteile"].get(m, 0.0) for R in W.M.D["regionen"].values())
def kultur_wunsch(p):
    z = [m for m in (A.ZIEL.get(p) or []) if m in KV_SEITE]
    if not z: return None
    return max(range(1, 6), key=lambda st: (round(sum(_milieu_groesse(m) * kultur_wert(m, st) for m in z), 9), -abs(st - 3)))
def _kv_summe(p, st):
    z = [m for m in (A.ZIEL.get(p) or []) if m in KV_SEITE]
    gs = sum(_milieu_groesse(m) for m in z) or 1.0
    return sum(_milieu_groesse(m) * kultur_wert(m, st) for m in z) / gs
def kultur_gewichte(stufe):
    """Gewicht des Gesetzes für jede Partei, halber Abstand der Werte von Wunschstufe und Stand (S), damit es wie andere Gesetze in
    Prioritäten und Rangfolge der Ressorts zählt. Nur neu, wenn sich die Stufe ändert (Laufzeit)."""
    neu = {}
    for p in A.POS:
        w = kultur_wunsch(p)
        neu[p] = 0.0 if w is None else max(0.0, _kv_summe(p, w) - _kv_summe(p, stufe)) / 2
    if neu != A.KV_GEW:
        A.KV_GEW.clear(); A.KV_GEW.update(neu); A.wr_leeren()
def kultur_richtung(s, p):
    w = kultur_wunsch(p)
    if w is None: return 0
    st = kultur_stufe(s)
    return 0 if w == st else (1 if w > st else -1)
def kultur_beschluss(s, alt):
    """Nach einem Beschluss, Freude und Ärger je Milieu aus dem Unterschied der Werte, mal Kulturbudget gegen 2015."""
    neu = kultur_stufe(s)
    if neu == alt: return
    f = verhaeltnis(s, "Kultur- und Sportbudget") if "Kultur- und Sportbudget" in A.G else 1.0
    for m in KV_SEITE:
        dv = (kultur_wert(m, neu) - kultur_wert(m, alt)) * f
        if dv > 0: freude(s, m, dv)
        elif dv < 0: aerger(s, m, -dv)
if A.KLEINE_MIN: kultur_gewichte(KV_START)   # Gewichte zum Start
