"""Abgeleitete Werte: Haltung je Gesetz, Prioritäten, Wunschressorts, Lager, Beziehungswert."""
import os as _os; _DATEN = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), "daten")
import json, math
D = json.load(open(_DATEN + "/daten.json", encoding="utf-8"))
import os as _os264
if "otzma_r" in (_os264.environ.get("KT_AUS") or "").split(","): D["POS"]["Otzma"]["R"] = 80.0   # 264, alter Wert nur zum Vergleich
if "otzma_s90" in (_os264.environ.get("KT_AN") or "").split(","): D["POS"]["Otzma"]["S"] = 90.0   # Frage FN, nur Messung
# FAV (Pascal 15. Dezember 2026, 319), Lieberman ist Volkstribun, jetzt in den Startdaten (daten.json, personen2015.json, politiker_2015.json)
G = json.load(open(_DATEN + "/gesetze.json", encoding="utf-8"))
POS, ST, TYP, ZIEL, KI, KI_MIL, REL = D["POS"], D["ST"], D["TYP"], D["ZIEL"], D["KI"], D["KI_MIL"], D["REL"]
# 276 (FD, Entscheidung von Pascal vom 12. Dezember 2026, jetzt in daten.json, Messschalter KT_AUS=ki_nation_arab). Das Nationalstaatsgesetz auch als Kerninteresse
# der arabischen Bürger (dagegen). Das Doc nennt dafür den Generalstreik und die Demonstrationen der arabischen Bürger 2018 (Abschnitt
# Proteste) und bei Balad die Priorität „Nationalstaatsgesetz verhindern“. Wirkt auf Prioritäten, Gegnerschaft und Haltungen der
# Parteien, nicht auf die Daten des Wählermodells
if "ki_nation_arab" in (_os.environ.get("KT_AUS") or "").split(",") and "Arabische Bürger" in KI_MIL["Nationalstaatsgesetz"][0]:
    KI_MIL["Nationalstaatsgesetz"][0].remove("Arabische Bürger")
# Vorschlag zu Frage FAH (Bericht v35, Standard aus, KT_AN=ki_einstaat). Der gemeinsame Staat mit gleicher Staatsbürgerschaft als
# Kerninteresse (dagegen) der rechten Milieus. IDI 2021, 71,1 % der jüdischen Israelis halten ihn für unannehmbar, 14,1 % für annehmbar
# 296 (FAH, Folgeauftrag zu v35, Entscheidung 2, im Standard, Schalter KT_AUS=ki_einstaat)
if "ki_einstaat" not in (_os.environ.get("KT_AUS") or "").split(",") and "gemeinsamer Staat mit gleicher Staatsbürgerschaft" in G:
    KI_MIL["gemeinsamer Staat mit gleicher Staatsbürgerschaft"] = [["Nationalreligiöse", "Traditionelle", "Säkulare Peripherie", "Russischsprachige"], -1]
REL_GEN = [0]   # Laufzeit, zählt jede Änderung an REL (kern/verhaeltnisse.py), damit Zwischenspeicher wissen, wann sie verfallen
# v338 (Lücke 204, Doc Haltung der Parteien zu den Kerninteressen) das Doc schreibt + dafür und − dagegen. Bei Gesetzen mit Stufen
# rechnet der Code mit der Richtung auf der Stufenleiter. Bei diesen sechs steht „dafür" (Pflicht, mehr Zivilehe, mehr Verkehr,
# Aufsicht ja, Gesetz ja, Zivildienst ja) auf dem kleineren Index, die Vorzeichen werden beim Laden umgedreht. Das Wählermodell
# rechnet mit eigenen Daten weiter in Doc-Vorzeichen. Angezeigt wird wieder in Doc-Vorzeichen (doc_vorzeichen)
KI_UMGEDREHT = {"Wehrdienst für Ultraorthodoxe", "Zivilehe", "Öffentlicher Verkehr am Schabbat",
                "Staatliche Aufsicht über öffentliche Medien", "Nationalstaatsgesetz", "Zivildienst für arabische Bürger"}
# 407 (Folgeauftrag zu v63, Punkt 1 b, Berichtigung nach Doc Kerninteressen, ja −100, nein +20). Beim gemeinsamen Staat steht „ja“
# wie bei den sechs oben auf dem kleineren Index. 296 setzte das Kerninteresse der rechten Milieus in Doc-Vorzeichen (−1, dagegen), ohne
# es hier aufzunehmen, der Code las −1 als Richtung zum Index 0, also zu „ja“. Messschalter KT_AUS=einstaat_richtung
if "einstaat_richtung" not in (_os.environ.get("KT_AUS") or "").split(","): KI_UMGEDREHT.add("gemeinsamer Staat mit gleicher Staatsbürgerschaft")
if not D.get("_ki_umgedreht"):
    for _g in KI_UMGEDREHT:
        if _g in KI: KI[_g] = {_p: -_v for _p, _v in KI[_g].items()}
        if _g in KI_MIL: KI_MIL[_g] = [KI_MIL[_g][0], -KI_MIL[_g][1]]
    D["_ki_umgedreht"] = True
def doc_vorzeichen(g, h): return -h if g in KI_UMGEDREHT else h
# v338 (Befund 104, Doc Wirtschaft) auf der Achse Wirtschaft ist −100 Sozialstaat. Mehr Budget, höhere Steuern und Leistungen schieben
# den Wert des aktuellen Betrags Richtung Sozialstaat, also nach unten. Nur bei Studiengebühren, Zuzahlungen und dem Rentenalter heißt
# mehr Richtung Markt. So will, wer unter dem Wert steht, mehr, wie in der Tabelle (fast alle wollen mehr Schulbudget, alle weniger
# Mehrwertsteuer)
BETRAG_MARKT = {"Studiengebühren", "Zuzahlungen", "Renteneintrittsalter", "Renteneintrittsalter Frauen"}
def betrag_vz(g, a): return -1 if a == "W" and g not in BETRAG_MARKT else 1
# v338 (Befund 105, Doc 2509) Kerninteressen mit Betrag ohne Achse, mehr ist immer besser, die Schritte zählen weiter wie bei Beträgen
KI_BETRAG_OHNE_ACHSE = {"Zuweisungen an die Städte", "Förderprogramm für arabische und drusische Gemeinden",
                        "Bebauungspläne für arabische und drusische Orte", "Rentenzuschlag für Einwanderer"}
MIL = D["MIL"]
for m in MIL: REL[m][m] = 2.0
if "fbe_327" in (_os.environ.get("KT_AUS") or "").split(",") and "Russischsprachige" in REL:   # Messschalter, Stand vor 327
    REL["Russischsprachige"]["Säkulare Peripherie"] = REL["Säkulare Peripherie"]["Russischsprachige"] = 0.0
if "lieberman_strippenzieher" in (_os.environ.get("KT_AN") or "").split(",") and "Yisrael Beiteinu" in D.get("CHEFS", {}):   # Messschalter, Stand vor 319
    D["CHEFS"]["Yisrael Beiteinu"]["typ"] = "Strippenzieher"
RESSORTS = ["Finanzen","Verteidigung","Außen","Justiz","Bildung","Inneres","Bau, Verkehr und Infrastruktur","Gesundheit","Wirtschaft und Soziales","Religionsangelegenheiten"]
GEWICHT = {"Verteidigung":3,"Finanzen":3,"Außen":3,"Justiz":2,"Bildung":2,"Inneres":2,"Bau, Verkehr und Infrastruktur":2,"Gesundheit":1,"Wirtschaft und Soziales":1,"Religionsangelegenheiten":1}
GROSSE3 = ["Verteidigung","Finanzen","Außen"]
ZUSTIMMUNG = {"Baubudget für Gemeinden in Judäa und Samaria":"Verteidigung","Außenposten":"Verteidigung","Abzugsgesetz von 2005":"Verteidigung",
              "Gelder der Autonomiebehörde":"Verteidigung","Konversion":"Inneres","Wehrdienst für Ultraorthodoxe":"Religionsangelegenheiten"}
# Änderung 152 (Entscheidung AZ Schritt 1 von Pascal, 7. Dezember 2026). Jeder Schritt eines Budgetgesetzes, der Geld kostet, braucht die
# Zustimmung des Finanzministers (wie ZUSTIMMUNG, zweites Ressort). Kürzungen brauchen sie nicht. Vorbild im Doc, 2016 lehnten Kulanu
# und das Finanzministerium Liebermans Rentenzuschlag nur für Einwanderer ab. Die Liste der Budgetgesetze setzt land.py (BUDGET).
# Schalter KT_AUS=finanz_veto
BUDGETGESETZE = set()
import os as _os_fz
_FINANZ_VETO_AUS = "finanz_veto" in _os_fz.environ.get("KT_AUS", "")   # Laufzeit, die Umgebung wird einmal gelesen (gleiches Ergebnis)
def finanz_zustimmung(g, d):
    return d > 0 and g in BUDGETGESETZE and G[g]["ressort"] != "Finanzen" and not _FINANZ_VETO_AUS
# Kerninteressen ohne Achse
NUR_KI = {"Rentenzuschlag für Einwanderer":"Wirtschaft und Soziales","Zuweisungen an die Städte":"Inneres",
          "Förderprogramm für arabische und drusische Gemeinden":"Inneres","Bebauungspläne für arabische und drusische Orte":"Bau, Verkehr und Infrastruktur"}
G = {g: e for g, e in G.items() if all(v["betrag"] or v["start"] is not None for v in e["achsen"].values())}
for g, r in NUR_KI.items(): G[g] = {"ressort": r, "achsen": {}}
# v338 (Lücke 8) fehlende Gesetze aus der Gesetzesliste
G["Sperrklausel"] = {"ressort": "Amt des Ministerpräsidenten", "achsen": {"F": {"betrag": False, "opts": [["1 %", -80.0], ["1,5 %", -50.0], ["2 %", -20.0],
                     ["3,25 %", 40.0], ["4 %", 70.0]], "start": 3}}}
SPERR_WERTE = [0.01, 0.015, 0.02, 0.0325, 0.04]
G["Öffentliche Diplomatie und Diaspora"] = {"ressort": "Außen", "achsen": {"N": {"betrag": True, "start": 20.0}}}
G["Berufsarmee"] = {"ressort": "Verteidigung", "achsen": {}}
# v338 (Lücke 207) der Gebetsbereich steht schon in gesetze.json als „Gebetsbereich an der Klagemauer“, kein zweiter Eintrag
# Beträge ohne starke Achse, Haltung aus der Wirkung (Achsenwerte je Option, Wirkung statt Achse), jede Stufe 10 % des Betrags
WIRKUNG = {"Forschung und Innovation": "Wirtschaft und Soziales",   # v338 (Lücke 216) Innovationsbehörde beim Wirtschaftsministerium
            "Polizeibudget": "Inneres", "Straßen und Bahn": "Bau, Verkehr und Infrastruktur",
           "Förderung erneuerbarer Energien": "Bau, Verkehr und Infrastruktur"}
for g, r in WIRKUNG.items(): G[g] = {"ressort": r, "achsen": {}}
# Nachtrag 4 zum Folgeauftrag zu v32, Punkt B (Paket hinter Schalter KT_AN=kleine_ministerien, ES a in neuer Form, von Pascal
# entschieden, Werte S wo ohne Quelle). Sechs kleine Ressorts mit Gewicht 0,5 (S, für Israel gibt es keine Expertenbefragung zur
# Bedeutung der Ressorts, Druckman und Warwick 2005 decken nur Westeuropa ab), zusammen 16 Ressorts und Gewicht 23. Vorbilder 2015
# Regev (Kultur und Sport), Akunis (Wissenschaft), Levin (Tourismus), Ariel (Landwirtschaft), Landver (Aliyah), Steinitz (Energie).
# B2 Eingliederungshilfe wandert von Inneres zu Aliyah und Integration, der Gasrahmen von Bau zu Energie. B3 neue Budgets mit Betrag
# auf der Achse Wirtschaft (Start 35 wie die übrigen Budgets für Leistungen, S) und die Verteilung der Kulturförderung (Stufen 1 bis 5)
KLEINE_MIN = "kleine_ministerien" in _os_fz.environ.get("KT_AN", "").split(",")
KLEINE = ["Kultur und Sport", "Wissenschaft und Technologie", "Tourismus", "Landwirtschaft", "Aliyah und Integration", "Energie"]
KULTUR_VERTEILUNG = "Verteilung der Kulturförderung"
KV_GEW = {}   # Partei -> Gewicht der Verteilung der Kulturförderung (halber Abstand der Werte von Wunschstufe und Stand, S), land setzt es
if KLEINE_MIN:
    for _r in KLEINE: RESSORTS.append(_r); GEWICHT[_r] = 0.5
    if "Eingliederungshilfe für Einwanderer" in G: G["Eingliederungshilfe für Einwanderer"]["ressort"] = "Aliyah und Integration"
    if "Gasrahmen" in G: G["Gasrahmen"]["ressort"] = "Energie"
    G["Landwirtschaftsbudget"] = {"ressort": "Landwirtschaft", "achsen": {"W": {"betrag": True, "start": 35.0}}}
    G["Tourismusbudget"] = {"ressort": "Tourismus", "achsen": {"W": {"betrag": True, "start": 35.0}}}
    G["Wissenschaftsbudget"] = {"ressort": "Wissenschaft und Technologie", "achsen": {"W": {"betrag": True, "start": 35.0}}}
    G["Kultur- und Sportbudget"] = {"ressort": "Kultur und Sport", "achsen": {"W": {"betrag": True, "start": 35.0}}}
    G[KULTUR_VERTEILUNG] = {"ressort": "Kultur und Sport", "achsen": {}}
    WIRKUNG[KULTUR_VERTEILUNG] = "Kultur und Sport"   # Stufen zählen weiter wie bei Beträgen ohne Achse, Haltung monatlich aus land.kultur_richtung
HALTUNG_DYN = {}                       # Gesetz -> Partei -> Richtung, monatlich aus dem Land (Wirkung, Eigennutz)
# v338 (Lücke 208, Doc 4110) zwei feste Wunschstufen, Yisrael Beiteinu der Staat mit den Siedlungsblöcken (Liebermans Plan),
# Hatnua die Abriegelung mit Hilfsgütern. Die Haltung ergibt sich als Richtung zu dieser Stufe
FEST_ZIEL = {"Rückkehrgesetz": {"Yisrael Beiteinu": "mit Enkelklausel"},   # 154 es träfe ihre Wähler am härtesten
             "Zukunft von Judäa und Samaria": {"Yisrael Beiteinu": "Staat mit den Siedlungsblöcken"},
             "Abriegelung von Gaza": {"Hatnua": "Abriegelung mit Hilfsgütern"}}
# v338 (Lücke 208, Doc 4870, 4871) Ausnahmen bei den Wunschressorts im Editor, Jüdisches Heim Bildung, UTJ Gesundheit
WR_AUSNAHME = {"Jüdisches Heim": "Bildung", "UTJ": "Gesundheit"}
FEST = {"Berufsarmee": ({"Zehut": 1}, -1)}   # feste Haltung 2015, nur Zehut dafür, alle anderen und neue Parteien dagegen
GRUND61 = {"Nationalstaatsgesetz", "Staat aller Bürger", "gemeinsamer Staat mit gleicher Staatsbürgerschaft", "Sperrklausel",
           "Richterwahl und Gerichte"}   # Gesetzesliste, Spalte 61 Stimmen
TOL = 10.0  # Betrag: egal innerhalb von 10 Punkten (S)
BETRAG_MAX = 30.0  # Betrag: wie viel zählt höchstens (S, neu im Test)

import sys as _sys0
TYP["Tkuma"] = "Programm"   # v338 (Lücke 93) Doc Parteien zum Start, Tkuma ist Programmpartei

def w(p, a): return ST[p].get(a, 1)

_WU = {}
def wunsch(p, g):
    """Laufzeit (Bericht v32, Schritt 8): gemerkt nach allem, wovon das Ergebnis abhängt (Stand und Positionen auf den Achsen des
    Gesetzes, Stufen, Kerninteresse, feste Wunschstufe), gleiches Ergebnis."""
    ax = G[g]["achsen"]
    if not ax: return 0, 0.0, None
    try:
        P_ = POS[p]; S_ = ST[p]
        k = (p, g, id(ax), tuple((a, ax[a]["start"], P_[a], S_.get(a, 1)) for a in ax), KI[g].get(p, 0) if g in KI else None, FEST_ZIEL.get(g, {}).get(p))
    except (KeyError, TypeError): return _wunsch(p, g)
    r = _WU.get(k)
    if r is None:
        if len(_WU) > 200000: _WU.clear()
        r = _WU[k] = _wunsch(p, g)
    return r

def _wunsch(p, g):
    """Gibt (Richtung, Verschiebung gewichtet, Achse mit größter Wirkung) zurück."""
    ax = G[g]["achsen"]
    if not ax: return 0, 0.0, None
    betr = [a for a in ax if ax[a]["betrag"]]
    if betr:
        if g in KI and KI[g].get(p, 0) != 0:
            # Doc Kerninteressen mit Betrag: die Partei will immer mehr, der Wunsch flacht nicht ab
            best = max(betr, key=lambda a: w(p, a))
            return KI[g][p], w(p, best) * BETRAG_MAX / 100, best
        num = sum(w(p, a) * (POS[p][a] - ax[a]["start"]) * betrag_vz(g, a) for a in betr); den = sum(w(p, a) for a in betr)   # v338 (Befund 104)
        d = num / den
        r = 0 if abs(d) <= TOL else (1 if d > 0 else -1)
        best = max(betr, key=lambda a: w(p, a) * abs(POS[p][a] - ax[a]["start"]))
        return r, w(p, best) * min(abs(POS[p][best] - ax[best]["start"]), BETRAG_MAX) / 100 if r else 0.0, best
    n = len(next(iter(ax.values()))["opts"]); s0 = next(iter(ax.values()))["start"]
    def kost(i): return sum(w(p, a) * (ax[a]["opts"][i][1] - POS[p][a]) ** 2 for a in ax)
    ideal = min(range(n), key=lambda i: (round(kost(i), 6), abs(i - s0)))
    fz = FEST_ZIEL.get(g, {}).get(p)   # v338 (Lücke 208) feste Wunschstufe
    if fz is not None:
        ideal = next((i for i, o in enumerate(next(iter(ax.values()))["opts"]) if o[0] == fz), ideal)
    r = 0 if ideal == s0 else (1 if ideal > s0 else -1)
    best = max(ax, key=lambda a: w(p, a) * abs(ax[a]["opts"][ideal][1] - ax[a]["opts"][s0][1]))
    return r, w(p, best) * abs(ax[best]["opts"][ideal][1] - ax[best]["opts"][s0][1]) / 100, best

# 7, 13 (Pascal, 31. Dezember 2026) Inhaltliche Nähe allein bringt keine beste Beziehung. Der Wert einer Partei zur anderen ist nach oben begrenzt,
# die Grenze steigt nur durch Zusammenarbeit (kern/gedaechtnis.py). DECKEL hält je Paar (alphabetisch), was über der Grenze ohne Zusammenarbeit liegt
DECKEL = {}; DECKEL_FREMD = 60.0 if "beziehung_deckel" not in (__import__("os").environ.get("KT_AUS") or "").split(",") else 100.0
def deckel(p, q): return DECKEL.get((p, q) if p < q else (q, p), DECKEL_FREMD)
SPIELER_ZIEL = {}   # Gesetz -> Partei -> Wunschstufe (Index) oder bei Beträgen und Gesetzen ohne Stufen −1, 0, +1, vom Spieler festgelegt (kern/parteien.py)
def haltung(p, g):
    if SPIELER_ZIEL and p in SPIELER_ZIEL.get(g, ()):
        z = SPIELER_ZIEL[g][p]; ax = G[g]["achsen"]
        if not ax or next(iter(ax.values()))["betrag"]: return z
        s0 = next(iter(ax.values()))["start"]; return 0 if z == s0 else (1 if z > s0 else -1)
    if g in FEST: return FEST[g][0].get(p, FEST[g][1])
    if g in WIRKUNG or (g in HALTUNG_DYN and p in HALTUNG_DYN[g]): return HALTUNG_DYN.get(g, {}).get(p, 0)
    if g in KI: return KI[g].get(p, 0)
    h = wunsch(p, g)[0]
    if h == 0 and g == "Jüdisches Gebet auf dem Tempelberg": return 1   # 43 wer nicht dafür ist, hält am Status quo fest (vor allem Haredim)
    return h

def ki_eigen(p, g):
    """Ist g Kerninteresse eines Zielmilieus von p?"""
    return g in KI_MIL and any(m in ZIEL[p] for m in KI_MIL[g][0])

def gewicht_gesetz(p, g):
    """Wie stark ein Gesetz für p zählt: Stufe der Achse mal Verschiebung, Kerninteresse extra."""
    r, d, a = wunsch(p, g)
    if not G[g]["achsen"]:
        d = 3 * 0.5 if (ki_eigen(p, g) and haltung(p, g) != 0) else 0.0  # (S) Kerninteresse ohne Achse
        if g == KULTUR_VERTEILUNG: d = KV_GEW.get(p, 0.0)   # Nachtrag 4, B3 e, aus land.kultur_gewichte
    if ki_eigen(p, g) and haltung(p, g) != 0:
        d += (2 if TYP[p] == "Klientel" else 1) * max(d, 1.5)
    return d

import sys as _sys
# 225 (Entscheidung von Pascal im Folgeauftrag zu v25, DS). Die Regel Gegnerschaft aus dem Doc (Abschnitt Prioritäten) wirkte nur mit
# dem Zusatz --gegner in der Kommandozeile. Die Prioritäten der Startfraktionen entstehen ohne ihn, im Spiel wirkte sie also nie.
# Jetzt immer, Messschalter KT_AUS=gegnerschaft
import os as _osg
_GEGNER_AN = "gegnerschaft" not in (_osg.environ.get("KT_AUS") or "").split(",")
def gegnerschaft(p, g):
    """Kerninteresse eines Milieus, das die eigenen Zielmilieus nicht mögen, und die Partei steht dagegen."""
    if g not in KI_MIL: return False
    mils, hm = KI_MIL[g]
    for m in mils:
        if m in ZIEL[p]: continue
        if sum(REL[z][m] for z in ZIEL[p]) / len(ZIEL[p]) <= -1 and haltung(p, g) == -hm: return True
    return False

def prioritaeten(p):
    kern = [a for a, v in ST[p].items() if v == 3]
    kand = []
    for g in G:
        r, d, a = wunsch(p, g)
        h = haltung(p, g)
        if h == 0: continue
        if a in kern or ki_eigen(p, g):
            wert = gewicht_gesetz(p, g)
            if (("--gegner" in _sys.argv) or _GEGNER_AN) and a in kern and gegnerschaft(p, g): wert += max(wert, 1.5) * 1.5
            if ki_eigen(p, g) and TYP[p] == "Klientel": wert += 100
            kand.append((wert, g))
    kand.sort(reverse=True)
    return [g for _, g in kand[:3]]

def ressortwert(p):
    v = {r: 0.0 for r in RESSORTS}
    for g, e in G.items():
        if e["ressort"] in v: v[e["ressort"]] += gewicht_gesetz(p, g)
        if g in ZUSTIMMUNG: v[ZUSTIMMUNG[g]] += gewicht_gesetz(p, g)
        if finanz_zustimmung(g, haltung(p, g)): v["Finanzen"] += gewicht_gesetz(p, g)   # Änderung 152 (AZ Schritt 1)
    return v

_WR_CACHE = {}
def wunschressorts(p):
    """v337 mit Zwischenspeicher, geleert, wenn sich Parteien oder Positionen ändern (wr_leeren)."""
    if p in _WR_CACHE: return _WR_CACHE[p]
    v = ressortwert(p)
    # v338 (Lücke 208) Ausnahme im Editor, das Ressort steht vorn (Doc nennt es als erstes Wunschressort)
    if WR_AUSNAHME.get(p) in v: v[WR_AUSNAHME[p]] = max(v.values()) + 0.01
    # Vorschlag zu FS (Folgeauftrag zu v33, Punkt B b, KT_AN=jh_justiz_wunsch). Justiz als zweites Wunschressort des Jüdischen Heims,
    # gleich hinter Bildung (Prüfliste unten erwartet Richterwahl), statt als Bedingung
    if p == "Jüdisches Heim" and "jh_justiz_wunsch" in (_os.environ.get("KT_AN") or "").split(",") and "Justiz" in v:
        v["Justiz"] = max(x for r, x in v.items() if r != WR_AUSNAHME.get(p)) + 0.005
    # Nachtrag 4, B1 c (von Pascal entschieden). Kein kleines Ministerium vor einem großen Wunschressort, Ausnahme Aliyah und Integration
    # für Yisrael Beiteinu, das war echt ihr Wunsch (Landver 2009 bis 2019). Es steht bei ihr gleich hinter den zwei ersten Wünschen (S)
    if KLEINE_MIN and p == "Yisrael Beiteinu" and "Aliyah und Integration" in v:
        gr_ = sorted((v[r] for r in RESSORTS if r not in KLEINE), reverse=True)
        if len(gr_) >= 3: v["Aliyah und Integration"] = max(v["Aliyah und Integration"], gr_[2] + 0.01)
    _WR_CACHE[p] = (sorted(RESSORTS, key=lambda r: -v[r])[:3], v)
    return _WR_CACHE[p]
def wr_leeren(): _WR_CACHE.clear()

if __name__ == "__main__":
    PRUEF = {"Likud":"Nationalstaatsgesetz, Baubudget J&S","Awoda":"Friedensverhandlungen, Wohnungsbau","Yesh Atid":"Wehrdienst, Wohnungsbau",
             "Kulanu":"Wohnungsbau, Mehrwertsteuer","Jüdisches Heim":"Baubudget, Richterwahl","Shas":"Kindergeld, Wehrdienst, Zuweisungen",
             "Yisrael Beiteinu":"Zivilehe, Rentenzuschlag, Wehrdienst","UTJ":"Wehrdienst, Förderung rel. Einr., Kindergeld","Meretz":"Friedensverhandlungen, Zivilehe",
             "Hadash":"Förderprogramm, Mindestlohn","Ra'am":"Förderprogramm, Bebauungspläne, Zivildienst","Balad":"Nationalstaatsgesetz verhindern"}
    for p in ["Likud","Awoda","Hatnua","Yesh Atid","Kulanu","Jüdisches Heim","Shas","Yisrael Beiteinu","UTJ","Meretz","Hadash","Ra'am","Balad","Ta'al"]:
        wr, v = wunschressorts(p)
        print(f"{p:17} Prio {prioritaeten(p)}\n{'':17} erwartet {PRUEF.get(p,'')}\n{'':17} Wunsch {wr} {[round(v[r],1) for r in wr]}")

# ---- Fraktionen 2015, Lager, Beziehungswert ----
WZ = json.load(open(_DATEN + "/waehler.json", encoding="utf-8"))
FRAKTIONEN = {"Likud":("Likud",30,"Likud"),"ZU":("Awoda",24,"Zionistische Union"),"VL":("Hadash",13,"Vereinte Liste"),
              "YA":("Yesh Atid",11,"Yesh Atid"),"Kulanu":("Kulanu",10,"Kulanu"),"JH":("Jüdisches Heim",8,"Jüdisches Heim"),
              "Shas":("Shas",7,"Shas"),"YB":("Yisrael Beiteinu",6,"Yisrael Beiteinu"),"UTJ":("UTJ",6,"UTJ"),"Meretz":("Meretz",5,"Meretz")}
if "--2026" in _sys.argv:
    import szenario2026 as _S26
    _S26.apply(D, WZ)
    FRAKTIONEN = _S26.FRAKTIONEN
# 388 (Vorschlag zu Frage FDE, Folgeauftrag zu v56, Punkt 2, Schalter KT_AN=lager_ziel, Wert wie 387 KT_AERGER_FREMD 0,5). Der Lagerwert
# rechnet wie der Ärger (387) mit den Kernwählern, je Partei die Wähler aus ihren Zielmilieus voll, die übrigen zur Hälfte
import os as _os388
LAGER_ZIEL = "lager_ziel" in (_os388.environ.get("KT_AN") or "").split(",")
_FREMD388 = float(_os388.environ.get("KT_AERGER_FREMD") or 0.5)
def _kern_mix(F_, mix):
    z = ZIEL.get(FRAKTIONEN[F_][0]) or []
    return {m: mix[m] * (1.0 if m in z else _FREMD388) for m in mix} if z else mix
def lagerwert(F1, F2):
    a, b = WZ[FRAKTIONEN[F1][2]], WZ[FRAKTIONEN[F2][2]]
    if LAGER_ZIEL: a, b = _kern_mix(F1, a), _kern_mix(F2, b)
    # Laufzeit: Glieder mit Anteil 0 tragen genau 0 bei und werden übersprungen, Reihenfolge und Ergebnis bleiben gleich
    s = 0.0; bl = [(n, b[n]) for n in MIL if b[n]]
    for m in MIL:
        am = a[m]
        if not am: continue
        r = REL[m]
        for n, bn in bl: s += am * bn * r[n]
    return s
def achsabstand(p, q):
    num = den = 0.0; kern_ueber = False
    for a in "WRSFN":
        g = w(p, a) + w(q, a); d = abs(POS[p][a] - POS[q][a]) / 100
        num += g * d * d; den += g
        if d > 1.0 and (w(p, a) == 3 or w(q, a) == 3): kern_ueber = True
    return num / den, kern_ueber

# Folgeauftrag zu v33, Punkt D. Gesamtgewicht und Zahl der Ressorts an einer Stelle. Ohne kleine Ministerien 20 und 10, mit ihnen 23 und 16.
# Die Aussicht auf Ämter (Doc, Sitzanteil an 61 mal Gesamtgewicht) rechnet mit diesen Werten statt mit festen 20 und 10
def ges_gewicht(): return float(sum(GEWICHT.values()))
def n_ressorts(): return len(RESSORTS)

