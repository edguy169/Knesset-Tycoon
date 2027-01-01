"""Verhandlungstest 2015 nach Konzept v177 (Schritt 6, Block 1 und 2). Spielt keinen Spielcode ab."""
import os as _os; _DATEN = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), "daten")
import itertools, random, json, sys
from kern.reihenfolge import gemischt
from collections import Counter, defaultdict
from abgeleitet import *
from rob import K

PAR = {"ALPHA": K("ALPHA", 0.05) * float(_os.environ.get("KT_AERGER_F") or 1.0),      # Ärger: Anteil eines Milieus, der je Stufe Abneigung geht (S, Test)
       "BW_K": 100, "BW_KERN": K("BW_KERN", 30), "BW_LAGER": K("LAGERBW", 20)}
F = list(FRAKTIONEN)
SITZE = {f: FRAKTIONEN[f][1] for f in F}
HAUPT = {f: FRAKTIONEN[f][0] for f in F}
if "--typen_neu" in sys.argv:
    D["CHEFS"]["Yesh Atid"] = dict(D["CHEFS"]["Yesh Atid"], typ="Überzeugter", anteil="pragmatisch")
    D["CHEFS"]["Jüdisches Heim"] = dict(D["CHEFS"]["Jüdisches Heim"], anteil="pragmatisch")
CH = {f: D["CHEFS"][HAUPT[f]] for f in F}
KANDIDAT = {"Likud": "Likud", "ZU": "ZU"}
if "--2026" in sys.argv:
    import szenario2026 as S26
    KANDIDAT = dict(S26.KANDIDAT)

# Laufzeit: Zwischenspeicher für bw während einer Regierungsbildung (regierung.bilden setzt ihn und leert ihn danach). Dort ändern sich
# Positionen, Stufen, Wählermischung und Typen nicht, nur das Mitglied, mit dem eine Fraktion gerechnet wird (als_mitglied), deshalb
# steht es im Schlüssel. Gleiches Ergebnis
_BWC = [None]
def bw(f, g):
    if f == g: return 100
    p, q = HAUPT[f], HAUPT[g]
    c_ = _BWC[0]
    if c_ is not None:
        v_ = c_.get((f, g, p, q))
        if v_ is not None: return v_
    d, k = achsabstand(p, q)
    fk = 2 / 3 if TYP[p] == "Klientel" else 1.0   # v338 (Lücke 123) Doc, Achsen aus Sicht der Klientelpartei zu 2/3
    v = 100 - fk * (PAR["BW_K"] * d + (PAR["BW_KERN"] if k else 0)) + PAR["BW_LAGER"] * lagerwert(f, g)
    v = max(-100, min(deckel(p, q), v))
    if c_ is not None: c_[(f, g, p, q)] = v
    return v
BW = {(f, g): bw(f, g) for f in F for g in F}
LAGER = {(f, g): lagerwert(f, g) >= 0 for f in F for g in F}
# 207 (Auftrag von Pascal vom 8. Dezember 2026, 19:56 Uhr, Punkt 2). Auch in der Regierungsbildung ist das Lager politisch wie in 198,
# 203 und 206. Ein Lager führt die Fraktion des amtierenden Ministerpräsidenten, das andere die größte Fraktion außerhalb seiner
# Koalition. Wo das nicht entscheidet, die größte Fraktion und die größte, deren Positionen ihr fern stehen (ab LAGER_FERN).
# Klientelparteien führen kein Lager. Jede andere Fraktion steht bei dem Führenden, dem ihre Positionen näher sind, wer mit genau
# einem der beiden regiert, bei diesem. Fraktionen, deren Wähler beide Führenden ablehnen, gehören zu keinem Lager (untereinander
# gilt das Verhältnis der Wählerschaften). Gibt es keinen zweiten Führenden, gilt die alte Rechnung nach der Wählermischung.
# Vorher überall Verhältnis der Wählerschaften mindestens 0. Schalter KT_AUS=lager_regbildung
_LAGER_POL = "lager_regbildung" not in (_os.environ.get("KT_AUS") or "").split(",")
LAGER_FERN = 0.2 if "lager_zweiter" in (_os.environ.get("KT_AUS") or "").split(",") else 0.1   # (S) wie AMT_FERN_POL (198, 206)
LAGER_FUEHR = [None, None]   # nur Messung, die beiden Führenden nach dem letzten Aufruf
_LAGER_SPERRE = "lager_sperre" in (_os.environ.get("KT_AN") or "").split(",")
def _gs(f, g):
    try:
        _PE = sys.modules.get("kern.personen")   # 364 (Vorschlag FCH)
        if _PE is not None and _PE.liberal_gegen(CH[f]["name"], CH[g]["name"]): return True
        k = f"{CH[f]['name']}|{CH[g]['name']}"
        return globals().get("NEU_GROLL", {}).get(k, D.get("GROLL_STREIT", D["GROLL"]).get(k, 0.0)) >= 60
    except KeyError: return False
def lager_pol():
    """Fraktion -> 0, 1 oder None (kein Lager), oder None als Ganzes, wenn es keine zwei Führenden gibt."""
    fr = sorted((f for f in F if SITZE.get(f, 0) > 0 and TYP.get(HAUPT[f]) != "Klientel"), key=lambda f: -SITZE[f])
    if len(fr) < 2: return None
    Wm = sys.modules.get("kern.waehler")
    kol = list(getattr(Wm, "AMT_KOAL", None) or []) if (Wm is not None and "lager_regierung" not in (_os.environ.get("KT_AUS") or "").split(",")) else []
    ko = set(kol)
    def reg(f): return HAUPT[f] in ko
    c1 = fr[0]; c2 = None
    if kol and "lager_zweiter" not in (_os.environ.get("KT_AUS") or "").split(","):
        mp = next((f for f in F if SITZE.get(f, 0) > 0 and (HAUPT[f] == kol[0] or kol[0] in (MITGLIEDER.get(f) or []))), None) if "MITGLIEDER" in globals() else next((f for f in F if SITZE.get(f, 0) > 0 and HAUPT[f] == kol[0]), None)
        if mp is not None:
            # 345, große Koalition. Ein Partner, dessen Positionen dem Ministerpräsidenten fern stehen, führt das andere Lager (Gantz 2020)
            if getattr(Wm, "GROSSE_KOALITION", False) and getattr(Wm, "LAGER_GK_ABSTAND", False):
                c2 = next((f for f in fr if f != mp and reg(f) and achsabstand(HAUPT[f], HAUPT[mp])[0] >= LAGER_FERN and lagerwert(f, mp) >= -1.0), None)
            elif getattr(Wm, "GROSSE_KOALITION", False) and len(getattr(Wm, "FUEHR_WAHL", [])) == 2 and all(y in ko for y in Wm.FUEHR_WAHL) and kol[0] in Wm.FUEHR_WAHL:
                _and = next(y for y in Wm.FUEHR_WAHL if y != kol[0])
                c2 = next((f for f in fr if f != mp and (HAUPT[f] == _and or _and in ((MITGLIEDER.get(f) or []) if "MITGLIEDER" in globals() else []))), None)
            if c2 is None: c2 = next((f for f in fr if f != mp and not reg(f) and lagerwert(f, mp) >= -1.0), None)
            if c2 is not None: c1 = mp
    if c2 is None: c2 = next((f for f in fr[1:] if achsabstand(HAUPT[f], HAUPT[c1])[0] >= LAGER_FERN and lagerwert(f, c1) >= -1.0), None)
    LAGER_FUEHR[:] = [c1, c2]
    if c2 is None: return None
    out = {}
    for f in F:
        if f == c1: out[f] = 0
        elif f == c2: out[f] = 1
        elif lagerwert(f, c1) < 0 and lagerwert(f, c2) < 0: out[f] = None
        elif reg(f) and reg(c1) != reg(c2): out[f] = 0 if reg(c1) else 1
        elif _LAGER_SPERRE and (_gs(f, c1) or _gs(f, c2)):
            # 362 (Schalter KT_AN=lager_sperre), Koalitionssperre gegen genau einen Führenden, anderes Lager, gegen beide, keines
            out[f] = None if (_gs(f, c1) and _gs(f, c2)) else (1 if _gs(f, c1) else 0)
        else: out[f] = 0 if achsabstand(HAUPT[f], HAUPT[c1])[0] <= achsabstand(HAUPT[f], HAUPT[c2])[0] else 1
    return out
def lager_neu():
    """Lagertabelle der Regierungsbildung neu rechnen (207), an Ort und Stelle."""
    lp = lager_pol() if _LAGER_POL else None
    for f in F:
        for g in F:
            try:
                if lp is None or f == g: LAGER[(f, g)] = (f == g) or lagerwert(f, g) >= 0
                elif lp[f] is None or lp[g] is None: LAGER[(f, g)] = lp[f] is None and lp[g] is None and lagerwert(f, g) >= 0
                else: LAGER[(f, g)] = lp[f] == lp[g]
            except Exception: pass
lager_neu()
NEU_GROLL = {"Aryeh Deri|Yair Lapid": 60.0, "Yaakov Litzman|Yair Lapid": 60.0} if "--grolllapid" in sys.argv else {}
def groll(f, g):
    k = f"{CH[f]['name']}|{CH[g]['name']}"
    return NEU_GROLL.get(k, D["GROLL"].get(k, 0.0))
NEIN_PREIS = [0.0]   # 243, 257 gesetzt von kern/spiel.py
def streit(f, g):
    """509 Groll, der eine Koalition sperrt, nur persönlicher Streit, nicht aus Abstimmungen. 257 (Pascal, 31. Dezember 2026) Nach einer
    Neuwahl sperrt er in der Regierungsbildung nicht mehr, er bleibt als Minus in der Summe, und die Angst vor den Wählern (NEIN_PREIS) wächst."""
    if NEIN_PREIS[0] > 0: return 0.0
    k = f"{CH[f]['name']}|{CH[g]['name']}"
    return NEU_GROLL.get(k, D.get("GROLL_STREIT", D["GROLL"]).get(k, 0.0))
WR = {f: wunschressorts(HAUPT[f]) for f in F}   # (top3, werte)
RANG = {f: sorted(RESSORTS, key=lambda r: -WR[f][1][r]) for f in F}
PRIO = {f: prioritaeten(HAUPT[f]) for f in F}
PRUEF_PRIO = {"Likud": ["Nationalstaatsgesetz", "Baubudget für Gemeinden in Judäa und Samaria"],
  "ZU": ["Friedensverhandlungen mit der Autonomiebehörde", "Wohnungsbau"], "VL": ["Förderprogramm für arabische und drusische Gemeinden", "Mindestlohn"],
  "YA": ["Wehrdienst für Ultraorthodoxe", "Wohnungsbau"], "Kulanu": ["Wohnungsbau", "Mehrwertsteuer"],
  "JH": ["Baubudget für Gemeinden in Judäa und Samaria", "Richterwahl und Gerichte"], "Shas": ["Kindergeld", "Wehrdienst für Ultraorthodoxe", "Zuweisungen an die Städte"],
  "YB": ["Zivilehe", "Rentenzuschlag für Einwanderer", "Wehrdienst für Ultraorthodoxe"], "UTJ": ["Wehrdienst für Ultraorthodoxe", "Förderung religiöser Einrichtungen", "Kindergeld"],
  "Meretz": ["Friedensverhandlungen mit der Autonomiebehörde", "Zivilehe"]}
if "--pruefprio" in sys.argv: PRIO = PRUEF_PRIO
NUR_ERSTE = "--erste" in sys.argv
def bedingung(f):
    p = HAUPT[f]
    if TYP[p] != "Klientel": return None
    top = RANG[f][0]
    if any(ki_eigen(p, g) and haltung(p, g) != 0 and G[g]["ressort"] == top for g in G): return top
    return None
BED = {f: bedingung(f) for f in F}
def bedingungen(f):
    p = HAUPT[f]
    if TYP[p] != "Klientel": return []
    n = 2 if "--zwei" in sys.argv else 1
    return [r for r in RANG[f][:n] if any(ki_eigen(p, g) and haltung(p, g) != 0 and G[g]["ressort"] == r for g in G)]
BEDS = {f: bedingungen(f) for f in F}
if "--kahlon" in sys.argv: BEDS["Kulanu"] = ["Finanzen"]   # Ausnahme im Editor (S)
if "jh_justiz" in (_os.environ.get("KT_AN") or "").split(",") and "JH" in BEDS and "Justiz" not in BEDS["JH"]:
    # Frage FS, Vorschlag hinter Schalter. Ausnahme im Editor wie Aliyah bei Yisrael Beiteinu, Justiz ist Bedingung des Jüdischen Heims
    # (Bennett 2015, Justiz für Shaked als Bedingung des Beitritts, Jerusalem Post 5. Mai 2015). Nach den Gesetzen werten Likud und
    # Jüdisches Heim Justiz gleich, der Likud nimmt sie als größter Anspruch zuerst
    BEDS["JH"] = BEDS["JH"] + ["Justiz"]
if "--einachse" in sys.argv:
    # Partei mit nur einer Kernachse: das wichtigste Wunschressort ist Bedingung, wenn seine Hauptachse diese Kernachse ist
    for _f in F:
        _kern = [a for a, v in ST[HAUPT[_f]].items() if v == 3]
        if TYP[HAUPT[_f]] != "Klientel" and len(_kern) == 1 and not BEDS[_f]:
            _r = wichtig(_f)[0] if False else RANG[_f][0]
            _hax = {"Finanzen":"W","Verteidigung":"S","Außen":"S","Justiz":"F","Bildung":"W","Inneres":"N","Bau, Verkehr und Infrastruktur":"S","Gesundheit":"W","Wirtschaft und Soziales":"W","Religionsangelegenheiten":"R"}[_r]
            if _hax == _kern[0]: BEDS[_f] = [_r]
def schwester(f, g):
    """Darf g das Bedingungsressort von f halten? Nur f selbst oder eine Klientelpartei mit gemeinsamem Zielmilieu."""
    if f == g: return True
    pf, pg = HAUPT[f], HAUPT[g]
    return TYP[pg] == "Klientel" and bool(set(ZIEL[pf]) & set(ZIEL[pg]))

REICH = {}
WR_STAND = [None]; _WRK = {}; _WRK_ST = [None]
WR_KONTEXT = [None]   # Änderung 150 (Entscheidung AW), vom Spielkern gesetzt: Wert der Ressorts je Fraktion im Zusammenhang der Koalition
def set_reich(combo):
    if WR_KONTEXT[0]:
        try:
            st_ = WR_STAND[0]() if WR_STAND[0] else None
            if st_ != _WRK_ST[0]: _WRK_ST[0] = st_; _WRK.clear()
            k_ = (combo if isinstance(combo, tuple) else tuple(combo), tuple(HAUPT.get(x) for x in combo))
            e_ = _WRK.get(k_)
            if e_ is None:
                e_ = _WRK[k_] = [(x, w_, sorted(RESSORTS, key=lambda r: -w_[1][r])) for x in combo if x in WR for w_ in [WR_KONTEXT[0](x, k_[0])]]
            for x, w_, rg_ in e_: WR[x] = w_; RANG[x] = rg_
        except Exception: pass
    ges = sum(SITZE[x] for x in combo) or 1   # ohne Sitze (Kandidat einer neuen Partei)
    REICH.clear()
    for x in combo: REICH[x] = SITZE[x] / ges * 20 >= 3

def wichtig(f):
    """Rangfolge, wie sie bei der Wahl zählt: Karrieristen und Egoisten zuerst die großen 3."""
    if "--reichweite" in sys.argv and REICH.get(f) is False and CH[f]["typ"] in ("Karrierist", "Egoist"):   # v338 (Lücke 277)
        return [r for r in RANG[f] if r not in GROSSE3] + [r for r in RANG[f] if r in GROSSE3]
    if CH[f]["typ"] in ("Karrierist", "Egoist"):
        return sorted(RESSORTS, key=lambda r: (r not in GROSSE3, -WR[f][1][r]))
    return RANG[f]

def ki_verletzt(k, f):
    """Verletzt eine Priorität von f ein Kerninteresse der Klientelpartei k?"""
    pk = HAUPT[k]
    if TYP[pk] != "Klientel": return False
    for g in (PRIO[f][:1] if NUR_ERSTE else PRIO[f]):
        if ki_eigen(pk, g) and haltung(pk, g) != 0 and haltung(HAUPT[f], g) == -haltung(pk, g): return True
    return False

BW_LINIE = "bw_linie" in (_os.environ.get("KT_AN") or "").split(",")
def rote_linie(combo):
    for a in combo:
        for b in combo:
            if a == b: continue
            # 291 (R1, Folgeauftrag zu v34, Berichtigung nach dem Doc). Das Doc kennt rote Linien zwischen Partnern nur ab Groll 60, ein
            # Beziehungswert unter 0 kostet in der Summe Wert durch 5. Die Linie ab Beziehungswert −60 (seit af0a66d) schloss die Koalition
            # von 2021 aus (Ra'am zu Likud −63, Jüdischem Heim −81, Tkuma −88, Yisrael Beiteinu −100). KT_AN=bw_linie für den alten Stand
            if BW_LINIE and BW[(a, b)] < -60: return True
            if streit(a, b) >= 60: return True
            if "--ki_linie" in sys.argv and ki_verletzt(a, b): return True
    return False

WUNSCH = [None]   # Partner und Angebot eines Spielers beim Misstrauensvotum
NUR = [None]   # nur dieser Kandidat verhandelt (Misstrauensvotum eines Spielers), sonst None
MENSCH = [None]   # Verhandlungen der Spieler, gesetzt von kern/regierung.py, ohne Spieler None
NICHT = set()   # Kombinationen, in die ein Beteiligter nicht eintritt, weil er sie gleich wieder sprengen würde (spiel._regierung_bilden)
MAX_UEBER = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--ueber=")), 1))
def kombis(kopf):
    out = []
    rest = [f for f in F if f != kopf and SITZE.get(f, 0) > 0]   # v337 nur Fraktionen mit Sitzen, sonst wächst die Rechnung mit jeder neuen Liste
    # v338 (Lücke 279) sind beide Kandidaten in einer Kombination, ist der Größere der Kopf
    rest = [f for f in rest if not (f in KANDIDAT and SITZE.get(f, 0) > SITZE.get(kopf, 0))]
    if SITZE.get(kopf, 0) >= 61: out.append((kopf,))   # v338 (Lücke 280) allein mit Mehrheit wird nicht verhandelt
    for n in range(1, len(rest) + 1):
        for c in itertools.combinations(rest, n):
            combo = (kopf,) + c
            s = sum(SITZE[x] for x in combo)
            if s < 61: continue
            ueber = sum(1 for x in c if s - SITZE[x] >= 61)
            if ueber > MAX_UEBER: continue
            out.append(combo)
    return [c for c in out if frozenset(c) not in NICHT]

def verteilen(kopf, partner, anzahl, benannt):
    """Block 2. anzahl: Ressorts je Partei, benannt: {ressort: partei}."""
    if KLEINE_MIN and "klein_zahl" not in (_os.environ.get("KT_AUS") or "").split(","): return _verteilen_gew(kopf, partner, benannt)
    halter = dict(benannt)
    erhalten = Counter(halter.values()); erhalten[kopf] += 1  # Amt des MP zählt
    frei = [r for r in RESSORTS if r not in halter]
    soll = dict(anzahl)
    while frei:
        kand = [f for f in (kopf,) + tuple(partner) if sum(1 for r in halter if halter[r] == f) < soll[f]]
        if not kand: break
        f = max(kand, key=lambda x: (SITZE[x] / (erhalten[x] + 1), SITZE[x]))
        wahl = None
        for r in wichtig(f):
            if r not in frei: continue
            gesperrt = any(r in BEDS[g] and not schwester(g, f) for g in (kopf,) + tuple(partner))
            if not gesperrt: wahl = r; break
        if wahl is None: wahl = frei[0]
        halter[wahl] = f; frei.remove(wahl); erhalten[f] += 1
    return halter

def _rwert(g, r):
    """Wert eines Ressorts aus den Gesetzen in Einheiten der Summe (Wunschressort, AG)."""
    if g not in WR: return 0.0
    mx_ = (WR[g][2] if len(WR[g]) > 2 else max(WR[g][1].values())) or 1.0
    return RESSORT_WERT * 3 * WR[g][1].get(r, 0.0) / mx_
def _verteilen_gew(kopf, partner, benannt):
    """Nachtrag 4, B1 b (von Pascal entschieden). Mit den kleinen Ministerien wird nach Gewicht verteilt (Gamson mit gewichteten
    Ressorts). Anspruch jeder Partei ist ihr Sitzanteil an der Koalition mal die Summe der Gewichte. Reihum wählt die Partei mit dem
    größten offenen Anspruch ihr nächstes freies Wunschressort, gesperrte Bedingungen anderer bleiben frei (wie in verteilen). Das Amt
    des Ministerpräsidenten zählt hier nicht gegen den Anspruch (Vorsprung des Kopfs, v359). Schalter KT_AUS=klein_zahl für die alte Verteilung nach Zahl"""
    halter = dict(benannt); combo = (kopf,) + tuple(partner); _LEUTE_C.clear()
    ges = sum(SITZE[x] for x in combo) or 1
    ziel = {f: SITZE[f] / ges * TOPF for f in combo}
    got = {f: sum(GEWICHT.get(r, 1) for r, h in halter.items() if h == f) for f in combo}
    if KOPFG is not None and "klein_kopf" in (_os.environ.get("KT_AN") or "").split(","): got[kopf] += KOPFG
    # Frage FQ gemessen (v359), zählt das Amt gegen den Anspruch des Kopfs, bekommen die Partner mehr und Yisrael Beiteinu tritt 2015
    # in 16 von 36 Läufen bei (echt nicht). Deshalb nur hinter Schalter KT_AN=klein_kopf, ohne ihn hat der Kopf das Amt als Vorsprung
    frei = [r for r in RESSORTS if r not in halter]
    # Folgeauftrag zu v33, Punkt B a (Entscheidung von Pascal). Eine Partei nimmt kein Ressort, das ihr nichts wert ist, solange ein
    # Partner in der Koalition es will (Wert aus den Gesetzen über 0). Wer so nichts findet, setzt diese Runde aus, die nächste Partei
    # nach offenem Anspruch wählt. Findet keine Partei etwas, gilt die alte Regel. Schalter KT_AUS=klein_wert für den Vergleich
    _wert = "klein_wert" not in (_os.environ.get("KT_AUS") or "").split(",")
    _rel = "klein_relativ" in (_os.environ.get("KT_AN") or "").split(",")
    _kz = "kopf_zuletzt" in (_os.environ.get("KT_AN") or "").split(",")
    _ew = "erster_wunsch" not in (_os.environ.get("KT_AUS") or "").split(",")
    # 290 (Folgeauftrag zu v34, Entscheidung 6, Regel von Pascal für alle, Schalter KT_AUS=erster_wunsch). Jeder Partner nimmt zuerst nur
    # sein erstes Wunschressort, soweit es frei ist, keine Bedingung eines anderen Partners ist und sein Gewicht in seinem offenen Anspruch
    # liegt. Reihenfolge nach offenem Anspruch. Danach geht es nach Anspruch weiter wie bisher. Vorbild 2015, jeder Partner bekam sein
    # Kernressort, der Likud den Rest
    if _ew:
        for f_ in sorted((x for x in combo if x != kopf), key=lambda x: (-(ziel[x] - got[x]), -SITZE[x])):
            w_ = wichtig(f_)
            if not w_: continue
            r = w_[0]
            if r not in frei or any(r in BEDS[g] and not schwester(g, f_) for g in combo if g != f_): continue
            if GEWICHT.get(r, 1) > ziel[f_] - got[f_]: continue
            halter[r] = f_; frei.remove(r); got[f_] += GEWICHT.get(r, 1)
    while frei:
        wahl = None; f = None
        # Vorschlag FAC (Folgeauftrag zu v33, Punkt B, KT_AN=kopf_zuletzt). Die Partner wählen zuerst, nach offenem Anspruch, solange er
        # über 0 liegt, der Regierungsbildner nimmt, was übrig bleibt (Vorbild 2015, die Partner bekamen ihre Wunschressorts, der Likud
        # hielt die vielen kleinen). Der Vorsprung des Kopfs (FR) bleibt, das Amt zählt nicht gegen seinen Anspruch
        _reihe = sorted(combo, key=lambda x: (-(ziel[x] - got[x]), -SITZE[x]))
        if _kz:
            _p = [x for x in _reihe if x != kopf and ziel[x] - got[x] > 0]
            _reihe = _p + [kopf] + [x for x in _reihe if x != kopf and x not in _p]
        for f_ in _reihe:
            for r in wichtig(f_):
                if r not in frei: continue
                if any(r in BEDS[g] and not schwester(g, f_) for g in combo if g != f_): continue
                if KLEIN_GROLL:
                    # 298 (FAG) Wert eines Ressorts aus den Gesetzen (wie in der Summe, erstes Wunschressort so viel wie eines der großen drei)
                    # plus der vermiedene Groll beim besten Kandidaten ohne Amt. Gilt für beide Regeln, Wert über 0 und FX
                    _v = {g: _rwert(g, r) + groll_vermieden(g, sum(1 for h in halter.values() if h == g), kopf, combo) for g in combo}
                    if _wert and _v[f_] <= 0 and any(_v[g] > 0 for g in combo if g != f_): continue
                    if _rel and any(_v[g] >= 2 * max(_v[f_], 1e-9) and _v[g] > 0 for g in combo if g != f_): continue
                    wahl = r; f = f_; break
                if _wert and WR[f_][1].get(r, 0.0) <= 0 and any(WR[g][1].get(r, 0.0) > 0 for g in combo if g != f_): continue
                # Frage FX, Vorschlag hinter KT_AN=klein_relativ (S). Fast jede Partei mit Wunsch nach mehr Ausgaben hat an jedem Budget der
                # kleinen Ministerien einen kleinen Wert (UTJ Kultur 0,6), die Regel oben greift so kaum. Relativ, sie nimmt es nicht, wenn
                # ein Partner es mindestens doppelt so hoch wertet
                if _rel and any(WR[g][1].get(r, 0.0) >= 2 * max(WR[f_][1].get(r, 0.0), 1e-9) and WR[g][1].get(r, 0.0) > 0 for g in combo if g != f_): continue
                wahl = r; f = f_; break
            if wahl is not None or not _wert: break
        if wahl is None:
            f = max(combo, key=lambda x: (ziel[x] - got[x], SITZE[x])); wahl = frei[0]
        halter[wahl] = f; frei.remove(wahl); got[f] += GEWICHT.get(wahl, 1)
    return halter

def _konsens():
    out = set()
    for g in G:
        c = Counter()
        for f in F: c[haltung(HAUPT[f], g)] += SITZE[f]
        if max((v for k, v in c.items() if k != 0), default=0) >= 90: out.add(g)
    return out
KONSENS = _konsens()   # Gesetze, bei denen mindestens 75 % der Sitze dieselbe Haltung haben (S, neu im Test)

from collections import Counter as _C
HAUPTACHSE = {}
for _r in RESSORTS + ["Amt des Ministerpräsidenten"]:
    _c = _C()
    for _g, _e in G.items():
        if _e["ressort"] == _r:
            for _a in _e["achsen"]: _c[_a] += 1
    HAUPTACHSE[_r] = _c.most_common(1)[0][0] if _c else "W"
NAH, WEIT = 50.0, 100.0   # (S) Abstand 0 ganz Plus, 50 null, 100 ganz Minus
def programm(f, halter, kopf):
    if "--programm_gesetze" in sys.argv: return programm_gesetze(f, halter, kopf)
    p = HAUPT[f]; v = 0.0
    hal = {r: h for r, h in halter.items() if not r.startswith("_")}; hal["Amt des Ministerpräsidenten"] = kopf
    for r, h in hal.items():
        if h == f or h is None: continue   # 443 unbesetzt nach dem Austritt eines Partners
        a = HAUPTACHSE[r]; d = abs(POS[p][a] - POS[HAUPT[h]][a])
        v += w(p, a) * max(-1.0, min(1.0, 1 - d / NAH))
    v = max(-20, min(20, v))
    if TYP[p] == "Klientel": v *= 0.5
    elif (TYP[p] == "Programm" or CH[f]["typ"] == "Überzeugter") and v < 0: v *= 2
    return v

def programm_gesetze(f, halter, kopf):
    p = HAUPT[f]; v = 0.0
    hal = dict(halter); hal["Amt des Ministerpräsidenten"] = kopf
    for g, e in G.items():
        h = hal.get(e["ressort"])
        if h is None or h == f or g in KONSENS: continue
        a, b = haltung(p, g), haltung(HAUPT[h], g)
        if a == 0 or b == 0: continue
        ax = list(e["achsen"]) or ["R"]
        st = max(w(p, x) for x in ax)
        v += st if a == b else -st
    v = max(-20, min(20, v))
    if TYP[p] == "Klientel": v *= 0.5
    elif (TYP[p] == "Programm" or (CH[f]["typ"] == "Überzeugter" and "--typgewichte" not in sys.argv)) and v < 0: v *= 2
    return v

SPAN = json.load(open(_DATEN + "/spannen.json", encoding="utf-8"))
if "russ_gewichte" in (_os.environ.get("KT_AUS") or "").split(","): SPAN["Russischsprachige"]["R"][2] = 1.0; SPAN["Russischsprachige"]["N"][2] = 0.0   # 214, alte Stufen
_AQ = {}   # Laufzeit: Ärger je Partner und Milieu, hängt nicht an der eigenen Fraktion. Schlüssel sind alle Eingaben, das Ergebnis ist gleich
AERGER_KI = "aerger_gleich" in (_os.environ.get("KT_AUS") or "").split(",")
import operator as _operator
_IGM = [None, 0]
_AXG = None if "aerger_griff" in (_os.environ.get("KT_AUS") or "").split(",") else _operator.itemgetter("F", "N", "R", "S", "W")
AERGER_ZIEL = "aerger_ziel" in (_os.environ.get("KT_AN") or "").split(",")   # 387
AERGER_FREMD = float(_os.environ.get("KT_AERGER_FREMD") or 0.5)   # 387 (S)
LISTE_MAX = "liste_max" not in (_os.environ.get("KT_AUS") or "").split(",")   # 297 (FAE b), Standard seit Bericht v36, KT_AUS=liste_max für den alten Stand
def _aerger_vec(zq, pq, hp, _ig, abst_, relfp_):
    """Ärger je Milieu über einen Partner mit Wählermischung zq, Position pq und Hauptpartei hp, als Paare (Verhältnis, Sache)."""
    hq_ = tuple(haltung(hp, g_) == -hm_ for g_, (mils_, hm_) in KI_MIL.items()) if AERGER_KI else None
    if _AXG is not None and len(pq) == 5:
        try: pk_ = _AXG(pq)
        except KeyError: pk_ = tuple(sorted(pq.items()))
    else: pk_ = tuple(sorted(pq.items()))
    key_ = (_ig(zq), pk_, hq_, abst_, relfp_)
    vec = _AQ.get(key_)
    if vec is None:
        vec = []
        for m in MIL:
            r = sum(zq[n] * REL[m][n] for n in MIL)
            def aus(a, lo, hi):
                d = max(lo - pq[a], pq[a] - hi, 0)
                return min(1.0, d / 50) if abst_ else (1.0 if d > 0 else 0.0)
            sach = sum(lvl * aus(a, lo, hi) for a, (lo, hi, lvl) in SPAN[m].items() if lvl)
            if AERGER_KI: sach += sum(1 for (g_, (mils_, hm_)), gegen_ in zip(KI_MIL.items(), hq_) if gegen_ and m in mils_)
            vec.append((r, sach))
        if len(_AQ) > 5000: _AQ.clear()
        _AQ[key_] = vec
    return vec
def aerger_sitze(f, andere):
    if MEMO[0] is None: return _aerger_sitze(f, andere)
    return _gemerkt(1, (f, HAUPT[f], tuple(andere), tuple(SITZE.values())), lambda: _aerger_sitze(f, andere))
def _aerger_sitze(f, andere):
    """Identität (Verhältnis der Milieus) und Sache (Partner außerhalb der Spanne auf Kern- und Nebenachsen des Milieus)."""
    zs = WZ[FRAKTIONEN[f][2]]; s = 0.0
    # 387 (Vorschlag zu Frage FDC, Folgeauftrag zu v55, Punkt 2, Schalter KT_AN=aerger_ziel, Wert S KT_AERGER_FREMD 0,5). Der Ärger der
    # Wähler aus Milieus außerhalb der Zielmilieus der eigenen Partei zählt nur mit diesem Teil, die Partei verhandelt für ihre Kernwähler
    if AERGER_ZIEL and ZIEL.get(HAUPT[f]):
        zs = {m: zs[m] * (1.0 if m in ZIEL[HAUPT[f]] else AERGER_FREMD) for m in zs}
    # Laufzeit: der Schlüssel wird mit einem Griff je Milieu gebaut statt Wert für Wert, und die Haltung des Partners zu den
    # Kerninteressen steht nur im Schlüssel, wenn die alte Erwartung (KT_AUS=aerger_gleich) sie auch benutzt. Gleiches Ergebnis
    _ig = _IGM[0]
    if _ig is None or _IGM[1] != len(MIL): _ig = _IGM[0] = _operator.itemgetter(*MIL); _IGM[1] = len(MIL)
    abst_ = "--aergerabstand" in sys.argv; relfp_ = tuple([_ig(REL[m]) for m in MIL])
    for q in andere:
        zq = WZ[FRAKTIONEN[q][2]]
        mems_ = MITGLIEDER.get(q) if LISTE_MAX else None
        if mems_ and len(mems_) > 1:
            # 297 (FAE b, Entscheidung von Pascal vom 13. Dezember 2026, Doc Vorauswahl, die Wähler sehen eine Liste als Ganzes). Ist der Partner
            # eine gemeinsame Liste, zählt je Milieu das Mitglied, das den meisten Ärger bringt, mit der Wählermischung der Partei selbst
            # (letzte Umfrage) und ihrer Position. Vorher zählten die Mischung der ganzen Liste und die Position des Hauptmitglieds.
            # Schalter KT_AUS=liste_max
            vs_ = [_aerger_vec(WZ.get("M:" + p_) or zq, POS[p_], p_, _ig, abst_, relfp_) for p_ in mems_ if p_ in POS]
            vec = [(-max(max(0.0, -r_) + sa_ for r_, sa_ in col), 0.0) for col in zip(*vs_)]
        else:
            vec = _aerger_vec(zq, POS[HAUPT[q]], HAUPT[q], _ig, abst_, relfp_)
        for m, (r, sach) in zip(MIL, vec):
            if r < 0: s += zs[m] * (-r) * PAR["ALPHA"] * SITZE[f]
            s += zs[m] * sach * PAR["ALPHA"] * SITZE[f]
    # v338 (Lücke 284) Wähler einer Klientelpartei ärgern sich nur halb, solange kein Partner mit seinen Prioritäten ein Kerninteresse
    # ihrer Partei verletzt
    if TYP[HAUPT[f]] == "Klientel":
        verletzt = any(ki_eigen(HAUPT[f], g_) and haltung(HAUPT[q], g_) == -haltung(HAUPT[f], g_) and haltung(HAUPT[f], g_) != 0
                       for q in andere for g_ in (PRIO.get(q) or []))
        if not verletzt: s *= 0.5
    return s

def gesetz_kosten(f, g):
    """Kosten für f, wenn g Koalitionsgesetz wird."""
    p = HAUPT[f]
    return 0.0  # wird unten mit Richtung des Gesetzes berechnet

TYPGEW = {"Loyalist": (1, 1, 1), "Karrierist": (0.5, 2, 1), "Egoist": (0.5, 1.5, 1.5), "Überzeugter": (2, 0.5, 0.5),
          "Volkstribun": (1, 0.5, 2), "Strippenzieher": (1, 1.5, 1)}   # Inhalte, Ämter, Stimmen (Was die Typen tun)
def tg(f, i):
    return TYPGEW[CH[f]["typ"]][i] if "--typgewichte" in sys.argv else 1.0

SOND = [False]
PERS = json.load(open(_DATEN + "/personen2015.json", encoding="utf-8"))
if "lieberman_strippenzieher" in (_os.environ.get("KT_AN") or "").split(","): PERS = [([x[0], x[1], x[2], x[3], x[4], x[5], x[6].replace("Volkstribun", "Strippenzieher")] + list(x[7:])) if x[1] == "Avigdor Lieberman" else x for x in PERS]   # Messschalter, Stand vor 319
TOLR = {"Loyalist": 1, "Überzeugter": 1, "Strippenzieher": 1, "Volkstribun": 0, "Karrierist": 0, "Egoist": -1}
UEBF = {"Loyalist": .5, "Karrierist": 1.5, "Egoist": 1.5, "Überzeugter": .5, "Volkstribun": 1, "Strippenzieher": 1}
ANTF = {"pragmatisch": .5, "prinzipientreu": 1, "kompromisslos": 2}
def _leute(p):
    if MEMO[0] is None: return _leute_roh(p)
    return _gemerkt(2, p, lambda: _leute_roh(p))
def _leute_roh(p):
    """Eigene Leute einer Partei ohne Chef, nach Rang (3 mal Bekanntheit plus 2 mal Beliebtheit)."""
    # v338 (Abweichung 177) aus den Politikern des laufenden Spiels, ohne Spiel aus den Startdaten 2015
    _PE = sys.modules.get("kern.personen"); _sp = _PE._SPIEL[0] if _PE else None
    if _sp is not None and getattr(_sp, "politiker", None):
        leute = [(q["partei"], "", "", "", "", "", f"{q['typ']}, {q['anteil']}", q["bek"], q["bel"]) for q in _sp.politiker
                 if q.get("status") == "aktiv" and q.get("partei") == p and not q.get("chef") and q.get("amt") not in ("Bürgermeister", "Staatspräsident")]
    else:
        leute = [x for x in PERS if x[0] == p and "Chef" not in x[2] and "Bürgermeister" not in x[2] and "Ministerpräsident" not in x[2]]
    leute.sort(key=lambda x: -(3 * x[7] + 2 * x[8]))
    return leute
KLEIN_GROLL = "klein_groll" in (_os.environ.get("KT_AN") or "").split(",") or "klein_groll_roh" in (_os.environ.get("KT_AN") or "").split(",")
KLEIN_GROLL_ROH = "klein_groll_roh" in (_os.environ.get("KT_AN") or "").split(",")
_LEUTE_C = {}
def groll_vermieden(f, n_hat, kopf, combo):
    """298 (FAG, Entscheidung von Pascal vom 13. Dezember 2026, Messschalter KT_AN=klein_groll). Ein weiteres Ressort ist einer Partei
    so viel wert wie der Groll, den es bei ihrem besten Kandidaten ohne Amt vermeidet, gerechnet wie Übergangen (30 ohne Amt mal Typ
    und Anteil, für den Verhandler durch 4, beim Loyalisten doppelt). Der Chef eines Partners nimmt das erste Ressort, der Chef des
    Regierungsbildners ist Ministerpräsident. Wer schon so viele Ressorts hat, wie seine Leute nach Rang erwarten, vermeidet nichts mehr"""
    _ck = (HAUPT[f], len(PERS)); leute = _LEUTE_C.get(_ck)
    if leute is None: leute = _LEUTE_C[_ck] = _leute(HAUPT[f])   # Laufzeit, nur innerhalb einer Verteilung (geleert in _verteilen_gew)
    i = n_hat - (0 if f == kopf else 1)
    if i < 0 or i >= len(leute): return 0.0
    typ, ant = [t_.strip() for t_ in leute[i][6].split(",")[:2]]
    n_erw = round(SITZE[f] / (sum(SITZE[x] for x in combo) or 1) * len(RESSORTS))
    if i + TOLR[typ] >= n_erw: return 0.0
    # Messschalter KT_AN=klein_groll_roh, der Groll der Person selbst (30 mal Typ und Anteil) ohne das Viertel des Verhandlers
    if KLEIN_GROLL_ROH: return 30 * UEBF[typ] * ANTF[ant]
    return 30 * UEBF[typ] * ANTF[ant] / 4 * (2 if CH[f]["typ"] == "Loyalist" else 1)
def grollkosten(kopf, halter, combo=None):
    """Übergangen (S, Test): Groll der eigenen Leute des Verhandlers, wenn die Partei weniger Ressorts hat, als ihnen nach Rang zusteht."""
    p = HAUPT[kopf]
    leute = _leute(p)
    n = sum(1 for h in halter.values() if h == kopf); g = 0.0
    # Anspruch nach der Erwartung der Partei (Sitzanteil an der Koalition mal 10 Ressorts), nicht nach dem, was sie bekommt
    n_erw = round(SITZE[kopf] / (sum(SITZE[x] for x in combo) or 1) * len(RESSORTS)) if combo else n
    if combo and KOPFG is not None: n_erw = max(1, round((SITZE[kopf] / (sum(SITZE[x] for x in combo) or 1) * TOPF - KOPFG) / 2))   # AZ 2 a, der Kopf hat das Amt schon
    for i, x in enumerate(leute):
        typ, ant = [t.strip() for t in x[6].split(",")[:2]]
        anspr = i + TOLR[typ]
        if anspr >= n_erw: continue
        roh = 30 if i >= n else min(20, 10 * (i - anspr)) if i > anspr else 0
        g += roh * UEBF[typ] * ANTF[ant]
    return g / 4 * (2 if CH[kopf]["typ"] == "Loyalist" else 1)
KOPFG = next((float(a.split('=')[1]) for a in sys.argv if a.startswith('--kopfg=')), None)
import os as _os_kg; KOPF_GRENZE = 'kopf_grenze' not in (_os_kg.environ.get('KT_AUS') or '').split(',')
# Folgeauftrag zu v21, Punkt 4 (BE), Prüfung Schritt 2 d, nur mit KT_AN=kopf_mp,kopf_topf. Zählt das Amt des Ministerpräsidenten 4,
# dann ist der Topf 24 und nicht 20, und jeder Anspruch ist Sitzanteil mal 24. Sonst zahlt der Kopf das Amt aus dem Topf der Ressorts
TOPF = sum(GEWICHT.values()) + (KOPFG if (KOPFG is not None and 'kopf_topf' not in (_os_kg.environ.get('KT_AUS') or '').split(',')) else 0)
HALB = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--tolhalb=")), 0.5))
# Änderung 178 (CH, Entscheidung von Pascal vom 8. Dezember 2026, Wert S). Abzug im Regierungswillen unter einem angeklagten Verhandler,
# nur außerhalb seines Lagers, 60 statt 30. Mit 30 traten Parteien der Mitte in 12 von 17 Regierungen des Likud unter Anklage ein
# (v162), echt in einer von vier Regierungsbildungen 2019 bis 2021 (Gantz 2020 nach der dritten Wahl, mit Rotation). Mit 60 in 3 von 9
# (v165). Messgröße KT_ANKLAGE
ANKLAGE_ABZUG = float(_os_kg.environ.get("KT_ANKLAGE", "60"))
_ABZUG_ERM = "abzug_ermittlung" in (_os.environ.get("KT_AN") or "").split(",")
def angeklagt(f):
    """Steht der Chef der Fraktion f unter Anklage (Doc Skandale, Stufe Anklage bis zum Urteil oder Vergleich)."""
    _PE = sys.modules.get("kern.personen"); sp = _PE._SPIEL[0] if _PE else None
    if sp is None: return False
    name = (CH.get(f) or {}).get("name")
    return any(v[0] == name and v[1] in ("Anklage", "Ankündigung") for v in getattr(sp, "verfahren", []))   # 191 (CV), ab der Ankündigung

# Frage DN (Vorschlag zum Patt, Nachtrag von Pascal vom 8. Dezember 2026, 23:13 Uhr, kritisch, hinter Schalter, Standard aus, an mit
# KT_AN=rote_linie_anklage). Unter einem Verhandler mit angekündigter oder erhobener Anklage zu regieren, ist für Parteien außerhalb
# seines Lagers eine rote Linie und nicht mit Ressorts oder Zugeständnissen abzukaufen (statt des Abzugs von 60). Nur eine Notlage
# hebt sie auf, dann gilt wieder der Abzug. Notlage heißt, es gilt der Anlass für die Einheitsregierung im Krieg (Anlass ab 50 in
# den letzten 4 Wochen oder eine Einheitsregierung im Amt) oder die Weltwirtschaft steckt in einer Krise (Wert welt höchstens −2,
# S, nach dem Ereignis Weltwirtschaft Krise mit −4 und Halbierung in einem Jahr also etwa ein Jahr lang). Vorbild 2019 bis 2020,
# Blau-Weiß regierte nach April und September 2019 nicht unter Netanyahu und trat im Mai 2020 in der Corona-Notlage ein
ANKLAGE_JUNIOR = "anklage_junior" not in (_os.environ.get("KT_AUS") or "").split(",")   # 272 (FT, Entscheidung vom 12. Dezember 2026), Messschalter KT_AUS=anklage_junior
ROTE_ANKLAGE = "rote_linie_anklage" not in (_os.environ.get("KT_AUS") or "").split(",")   # 218, im Standard (Entscheidung im Folgeauftrag zu v24), aus mit KT_AUS=rote_linie_anklage
NOTLAGE_WELT = -2.0   # (S)
_NOT_CACHE = {}
def notlage():
    _PE = sys.modules.get("kern.personen"); sp = _PE._SPIEL[0] if _PE else None
    if sp is None: return False
    if getattr(sp, "einheit", None): return True
    import datetime as _dt
    # Laufzeit (Bericht v32, Schritt 8): Stichtag einmal gerechnet, Ergebnis je Datum und Stand der Anlässe gemerkt (gleiches Ergebnis)
    anl = getattr(sp, "anlaesse", []) or []
    k_ = (id(sp), sp.datum, len(anl), id(anl[-1]) if anl else None)
    a_ = _NOT_CACHE.get(k_)
    if a_ is None:
        grenze = sp.datum - _dt.timedelta(weeks=4)
        a_ = any(x[2] >= 50 and x[0] > grenze for x in anl)
        if len(_NOT_CACHE) > 1000: _NOT_CACHE.clear()
        _NOT_CACHE[k_] = a_
    if a_: return True
    return (getattr(sp, "land", None) or {}).get("welt", 0.0) <= NOTLAGE_WELT
def rote_linie_anklage(f, kopf, fremd):
    """Frage DN. True, wenn f unter dem Verhandler kopf wegen einer Anklage nicht regiert (nur mit KT_AN=rote_linie_anklage)."""
    return ROTE_ANKLAGE and fremd and f != kopf and angeklagt(kopf) and not notlage()

RESSORT_WERT = 5.0; MINDERHEIT_KOSTEN = 5.0   # (S) Entscheidung V
MINDERHEIT_HALB = "minderheit_halb" not in (_os.environ.get("KT_AUS") or "").split(",")   # 303 (FAM 6)
# Entscheidung AG (7. Dezember 2026). Der Wert eines Ressorts nach dem Wunsch der Partei gilt, Schalter KT_AUS=ressort_wunsch stellt
# zum Vergleich den Stand ohne eigenen Wert her, KT_AN=ressort_gewicht den Wert nach Gewicht (V a erste Fassung, Gegenprobe 2015 rot)
RESSORT_AN = "ressort_wunsch" not in (_os.environ.get("KT_AUS") or "").split(",")
BODEN_AMT = "boden_amt" in (_os.environ.get("KT_AN") or "").split(",")   # Boden „nie schlechter als kein Amt“, nur mit KT_AN=boden_amt (bricht die Bildung 2015)
RESSORT_WUNSCH = "ressort_gewicht" not in (_os.environ.get("KT_AN") or "").split(",")
UNENTBEHRLICH_AN = "unentbehrlich" in (_os.environ.get("KT_AN") or "").split(",")
RESSORT_ALT = "ressort_wert" in (_os.environ.get("KT_AUS") or "").split(",")
def ressort_eigenwert(f, meine):
    """Eigener Wert der Ressorts einer Fraktion nach ihrem Wunsch (Entscheidung AG), ohne das Ämtergewicht des Chefs."""
    if not RESSORT_AN or f not in WR: return 0.0
    if RESSORT_WUNSCH:
        mx_ = (WR[f][2] if len(WR[f]) > 2 else max(WR[f][1].values())) or 1.0   # Änderung 150, Maß ist der höchste Wert ohne Zusammenhang
        return RESSORT_WERT * 3 * sum(WR[f][1].get(r, 0.0) for r in meine) / mx_
    return RESSORT_WERT * sum(GEWICHT[r] for r in meine if r in GEWICHT)
TEILE = [None]   # 511, Anteile der Summe für die Begründung eines Neins, ohne Wirkung auf die Rechnung
def nein_grund(f, kopf, c, halter=None, gesetz=None):
    """511 Warum f (mit ~ als Tolerierer) zur Option c nein sagt, für die Sondierung des verhandelnden Spielers."""
    P, T = teile(c); g = f.lstrip("~"); tol = f.startswith("~")
    for a, b in list(itertools.permutations(P, 2)) + [(t, kopf) for t in T]:
        if streit(a, b) >= 60: return {"art": "streit", "a": CH[a]["name"], "b": CH[b]["name"]}
    halter = halter or standardangebot(kopf, P, mit_gesetz=False)["halter"]
    def rechne():
        TEILE[0] = {}
        try: x, why = summe(g, kopf, P + (g,), halter, gesetz, tol=(g,), tolq=[t for t in T if t != g]) if tol else summe(g, kopf, P, halter, gesetz, tolq=T)
        finally: t, TEILE[0] = TEILE[0], None
        return x, why, t
    x, why, t = rechne(); wer = None
    if x >= GRENZE[CH[g]["anteil"]]:
        for p in _uebrige(g):
            with als_mitglied(g, p):
                x2, why2, t2 = rechne()
                if x2 < grenze_p(p): x, why, t, wer = x2, why2, t2, p
            if wer: break
        if not wer: return {"art": "anreiz"}
    out = {"wer": wer} if wer else {}
    andere = [q for q in P + T if q != g]
    if why == "Bedingung fehlt":
        b = next((b for b in BEDS[g] if not any(halter.get(b) == q and schwester(g, q) for q in P)), None)
        return dict(out, art="bedingung", ressort=b)
    if why and "Juniorpartner" in why: return dict(out, art="selbst_anklage")
    if why and "Anklage" in why: return dict(out, art="anklage")
    art = min(t, key=t.get) if t else None
    if art is None or t[art] > -8: return dict(out, art="anreiz")
    if art in ("bez", "groll", "aerger"):
        q = min(andere, key=lambda q: BW[(g, q)]) if andere else kopf
        return dict(out, art=art, b=q)
    if art == "amt": return dict(out, art="amt", ressort=wichtig(g)[0])
    return dict(out, art=art)

OHNE_GB = 2   # höchstens so viele je Regierung
def ohne_gb(kopf, combo, halter):
    """105 (Pascal, 31. Dezember 2026) Wer in der Verhandlung einen Minister ohne Geschäftsbereich bekommen hat. Steht unter _og, nur ohne eigenes Ministerium."""
    return [q for q in (halter.get("_og") or ()) if q != kopf and q in combo and q not in halter.values()]
# 243 ab der zweiten Neuwahl in zwei Jahren kostet ein Nein in der Regierungsbildung Wähler, gesetzt von kern/spiel.py
# 287 (1. Januar 2027) Laufzeit. Während einer Regierungsbildung rechnet der Kern dieselbe Summe und denselben Ärger der Wähler im Schnitt vier- bis
# zwölfmal. Solange regierung.bilden läuft, merkt er sich die Ergebnisse, alles was sich dabei ändern kann, steht im Schlüssel oder leert den
# Merker (memo_leeren). Das Ergebnis ist gleich, KT_MEMO_PRUEF=1 rechnet jeden Treffer nach und bricht bei einer Abweichung ab
MEMO = [None]
MEMO_AUS = "memo" in (_os.environ.get("KT_AUS") or "").split(","); MEMO_PRUEF = bool(_os.environ.get("KT_MEMO_PRUEF"))
_MEMO_TEIL = {}   # je Fraktion, die gerade mit den Daten eines Mitglieds rechnet (als_mitglied), ein eigener Merker
def memo_an(an=True): _MEMO_TEIL.clear(); MEMO[0] = ((), {}, {}, {}, {}, {}) if an and not MEMO_AUS else None
def memo_leeren():
    if MEMO[0] is not None: memo_an()
def memo_mitglied(f, p):
    """Wechselt in den Merker für f als p und gibt den alten zurück."""
    alt = MEMO[0]
    if alt is not None:
        k = alt[0] + ((f, p),); MEMO[0] = _MEMO_TEIL.get(k) or _MEMO_TEIL.setdefault(k, (k, {}, {}, {}, {}, {}))
    return alt
def _gemerkt(nr, key, rechne):
    d = MEMO[0][nr]; x = d.get(key, d)
    if x is d: x = d[key] = rechne()
    elif MEMO_PRUEF:
        y = rechne(); assert y == x, ("Merker weicht ab", nr, key, x, y)
    return x
def summe(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    if MEMO[0] is None or TEILE[0] is not None: return _summe(f, kopf, combo, halter, gesetz, tol, tolq)
    try:
        key = (f, kopf, tuple(combo), tuple(halter.items()), tuple(gesetz) if gesetz else None, tuple(tol), tuple(tolq), SOND[0], LETZTER[0], NEIN_PREIS[0], tuple(SITZE.values()), tuple(KANDIDAT), tuple(sorted(ROTATION)),
               None if HALTER_OHNE[0] is None else (tuple(HALTER_OHNE[0].items()), tuple(HALTER_OHNE[1])))
        hash(key)
    except TypeError: return _summe(f, kopf, combo, halter, gesetz, tol, tolq)
    set_reich(combo)
    return _gemerkt(3, key, lambda: _summe(f, kopf, combo, halter, gesetz, tol, tolq))
def _summe(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    set_reich(combo)
    """Summe für Partner f (oder den Verhandler, wenn f == kopf)."""
    p = HAUPT[f]; typ = CH[f]["typ"]
    tolerierer = f in tol
    # Regierungswille
    rw = {"Klientel": 20, "Brücke": 20, "Programm": 0, "Personen": 0, "Protest": -20}[TYP[p]]
    if TYP[p] == "Protest" and SITZE[f] >= 15: rw = 0
    rw += {"Karrierist": 10, "Strippenzieher": 5, "Loyalist": 0, "Egoist": 0, "Überzeugter": -5, "Volkstribun": -10}[typ]
    # Lager im Regierungswillen (Vorschlag, Entscheidung offen, 5. Dezember 2026). Nicht im Lager des Verhandlers steht auch, wer
    # selbst der andere Kandidat ist oder dem anderen Kandidaten näher steht als ihm (Beziehungswert). Mit dem Lager nach Milieus
    # allein zählten Zionistische Union und Yesh Atid zum Lager des Likud und bekamen +10 statt −10
    _and = [k for k in KANDIDAT if k != kopf]
    _fremd = f != kopf and (not LAGER[(f, kopf)] or f in _and or any(BW.get((f, k), 0) > BW.get((f, kopf), 0) for k in _and))
    rw += -10 if _fremd else 10
    # Anklage gegen den Chef des Verhandlers. Parteien außerhalb seines Lagers wollen nicht unter einem Angeklagten regieren, −30
    # wie ein verletztes Kerninteresse (S, Entscheidung vom 5. Dezember 2026). Sein Lager bleibt. Vorbild 2019 bis 2021
    # Außerhalb seines Lagers steht hier, wer nach den Milieus nicht zu ihm passt, wer selbst der andere Kandidat ist oder wer dem
    # anderen Kandidaten näher steht als ihm (Beziehungswert). Mit dem Lager nach Milieus allein zählten Zionistische Union und
    # Yesh Atid zum Lager des Likud, der Abzug griff nur bei Meretz und der Vereinten Liste (Vorschlag, Entscheidung offen)
    _PE_ = sys.modules.get("kern.personen")
    _lib_ = _PE_ is not None and _PE_.liberal_gegen((CH.get(f) or {}).get("name"), (CH.get(kopf) or {}).get("name"))
    # 408 (FDW, Entscheidung Pascal zu v63). Ein liberaler Chef zieht den Abzug (178) gegen den amtierenden Ministerpräsidenten schon ab der
    # Ermittlung ab, wie die Sperre aus 386 (liberal_gegen ist dann wahr). Keine feste Sperre, der Abzug bleibt brechbar. Schalter KT_AN=abzug_ermittlung
    if _ABZUG_ERM and _lib_ and not angeklagt(kopf):
        rw -= ANKLAGE_ABZUG
    elif (_fremd or _lib_) and angeklagt(kopf):   # 364 (Vorschlag FCH)
        if rote_linie_anklage(f, kopf, _fremd) and not tolerierer: return -999, "rote Linie Anklage"   # Frage DN, Standard aus
        rw -= ANKLAGE_ABZUG   # Änderung 178, Messgröße KT_ANKLAGE
    # v338 (Lücke 35) Umfrage, je Sitz mehr als jetzt −2, je Sitz weniger +2. Unmut über die alte Regierung, ab Empörung 50 je Punkt +1, höchstens 30
    if f != kopf and f in UMFRAGE_SITZE: rw += -2 * (UMFRAGE_SITZE[f] - SITZE.get(f, 0)) * (2 if LETZTER[0] else 1)   # v338 (Lücke 171) im letzten Versuch doppelt
    if f != kopf and kopf != ALTER_KOPF[0]: rw += UNMUT.get(f, 0.0)
    if tolerierer: rw *= 0.5
    if f != kopf: rw += NEIN_PREIS[0]
    s = rw
    _t = TEILE[0]
    if _t is not None:
        if f != kopf and f in UMFRAGE_SITZE: _t["wahl"] = -2 * (UMFRAGE_SITZE[f] - SITZE.get(f, 0))
        if (_fremd or _lib_) and angeklagt(kopf): _t["anklage"] = -ANKLAGE_ABZUG
    # Ressorts
    meine = [r for r, h in halter.items() if h == f]
    _s_vor_amt = s
    if not tolerierer:
        rang = wichtig(f)
        if "--wunschabzug" in sys.argv and not (SOND[0] and "--sondohnewunsch" in sys.argv):
            # kein Bonus, nur Abzug, wenn ein Wunschressort nicht bei der Partei (oder ihrer Schwester) landet
            def hat(r): return halter.get(r) is not None and schwester(f, halter.get(r))
            ab = 0
            erw = SITZE[f] / (sum(SITZE[x] for x in combo) or 1) * 20   # Kombination ohne Sitze
            reichweite = erw >= 3 or "--reichweite" not in sys.argv   # großes Ressort nur, wenn es in Reichweite ist (S)
            if CH[f]["typ"] in ("Karrierist", "Egoist") and reichweite:
                if not any(hat(r) for r in GROSSE3): ab += 20
                rest = [r for r in RANG[f] if r not in GROSSE3][:2]
                if "--wunschanteil" in sys.argv: rest = rest[:max(0, round(erw / 2) - 1)]
                for i, r in enumerate(rest):
                    if not hat(r): ab += (10, 5)[i]
            else:
                eigen = rang if (CH[f]["typ"] not in ("Karrierist", "Egoist")) else [r for r in RANG[f] if r not in GROSSE3]
                nw = max(1, min(3, round(erw / 2))) if "--wunschanteil" in sys.argv else 3   # so viele Wünsche, wie Ressorts zu erwarten sind (S)
                for i, r in enumerate(eigen[:nw]):
                    if not hat(r): ab += (20, 10, 5)[i]
            s -= ab * (1.0 if "--wunsch_ungewichtet" in sys.argv else tg(f, 1))
        else:
            for r in meine:
                i = rang.index(r)
                s += {0: 20, 1: 10, 2: 5}.get(i, 0)
        for b in BEDS[f]:
            if not any(halter.get(b) == g and schwester(f, g) for g in combo): return -999, "Bedingung fehlt"
        sitzanteil = SITZE[f] / (sum(SITZE[x] for x in combo) or 1)
        gew = sum(GEWICHT[r] for r in meine if r in GEWICHT)
        ohne_ = not meine and f != kopf and f in ohne_gb(kopf, combo, halter)
        if ohne_: gew += min(GEWICHT.values()) / 2   # 105 halb so viel wert wie das kleinste Ministerium
        rot_ = halter.get("_rot")
        # v338 (Abweichung 56) Wechsel-Ministerpräsident Gewicht 4 gegen den Ressortanteil. Entscheidung AH, auch der Posten zählt mal
        # der Chance, dass es zur Übergabe kommt, sonst nahm ein kleiner Partner die Rotation allein für den Posten
        if rot_ and f == rot_[1] and f != kopf: gew += 4 * (ROT_CHANCE[0](rot_[0], rot_[1], combo, halter) if ROT_CHANCE[0] else 1.0)
        # v338 (Lücke 265, Doc Schritt 4) der Verhandler rechnet dieselbe Summe, seine Kosten sind das Gewicht, das er abgibt (Ü ohne
        # eigenes Gewicht für das Amt des Ministerpräsidenten, außer der Testschalter --kopfg setzt eins)
        s += K('GEWICHT', 5) * (gew - sitzanteil * TOPF) * tg(f, 1) if (f != kopf or KOPFG is None) else 0
        if f == kopf and "--hausgroll" in sys.argv: s -= grollkosten(kopf, halter, combo)
        if f == kopf and KOPFG is not None:
            # Verhandler (S): auch er hat eine Erwartung, das Amt des Ministerpräsidenten zählt dabei als Gewicht KOPFG
            s += K('GEWICHT', 5) * (gew + KOPFG - sitzanteil * TOPF) * tg(f, 1)
    # Koalitionsgesetz
    # Entscheidung V a (Folgeauftrag zu v14). Ein Ressort hat einen eigenen Wert, sein Gewicht mal RESSORT_WERT mal Ämtergewicht des Chefs
    # (S). Der Block aus Wünschen, Anteil und Wert macht den Eintritt nie schlechter als kein Amt. Vorher zählte nur der Abstand zum
    # gerechten Anteil, Tolerieren war für jede Partei besser als Eintreten. Schalter KT_AUS=ressort_wert
    if not tolerierer and f != kopf and RESSORT_AN:
        if RESSORT_WUNSCH and f in WR:
            # Folgeauftrag zu v16, AA zweite Fassung (von Pascal entschieden, AG). Der Wert eines Ressorts richtet sich nach dem
            # Wunsch der Partei, das erste Wunschressort ist so viel wert wie eines der großen drei, die anderen im Verhältnis (S)
            mx_ = (WR[f][2] if len(WR[f]) > 2 else max(WR[f][1].values())) or 1.0   # Änderung 150
            s += RESSORT_WERT * 3 * sum(WR[f][1].get(r, 0.0) for r in meine) / mx_ * tg(f, 1)
        else: s += RESSORT_WERT * sum(GEWICHT[r] for r in meine if r in GEWICHT) * tg(f, 1)
        if ohne_: s += RESSORT_WERT * min(GEWICHT.values()) / 2 * tg(f, 1)
        if s < _s_vor_amt and BODEN_AMT: s = _s_vor_amt
    # Entscheidung V b. Eine Minderheit kostet den Ministerpräsidenten, jedes Gesetz und jede Bestätigung hängt an Tolerierern, je Sitz,
    # der zur Mehrheit fehlt (S)
    if f == kopf and tolq and not RESSORT_ALT:
        # 303 (FAM 6, Entscheidung von Pascal vom 13. Dezember 2026, Änderung am Doc, Schalter KT_AUS=minderheit_halb). Sitze, die ein
        # Tolerierer der Option deckt (er markiert tolerieren, also Ja), zählen nur halb, wie Tolerierer überall halb zählen. Nicht ganz
        # gestrichen, weil ein Tolerierer frei abstimmt (Bennett 2022)
        _fehl = max(0, 61 - sum(SITZE[x] for x in combo))
        if MINDERHEIT_HALB:
            _gedeckt = min(_fehl, sum(SITZE.get(x, 0) for x in tolq if x not in combo))
            s -= MINDERHEIT_KOSTEN * (_fehl - _gedeckt) + 0.5 * MINDERHEIT_KOSTEN * _gedeckt
        else: s -= MINDERHEIT_KOSTEN * _fehl
    if gesetz:
        empf, g = gesetz
        if empf == f:
            bonus = 50 if ki_eigen(p, g) else 30
            if typ == "Volkstribun": bonus *= 2
            s += bonus * kg_teil(gesetz, combo + tuple(x for x in tolq if x not in combo))
        elif PAKET12 and f != kopf and will_kg(f, gesetz):   # 197 (Pascal) wer es auch will, freut sich mit
            s += (50 if ki_eigen(p, g) else 30) * (2 if typ == "Volkstribun" else 1) * (0.5 if tolerierer else 1) * kg_teil(gesetz, combo + tuple(x for x in tolq if x not in combo))
        else:
            hg = haltung(HAUPT[empf], g); hf = haltung(p, g)
            if hf == -hg and hf != 0:
                if TYP[p] == "Klientel" and ki_eigen(p, g): return -999, "Koalitionsgesetz gegen Kerninteresse"
                ax = list(G[g]["achsen"]) or ["R"]; st = max(w(p, x) for x in ax)
                k = {3: 20, 2: 10, 1: 0}[st]
                if typ == "Überzeugter" and st == 3: k *= 3
                if typ in ("Karrierist", "Egoist", "Strippenzieher"): k *= 0.5
                if typ == "Loyalist":   # v338 (Lücke 243) doppelt, wenn eine eigene Gruppe Groll bekommt
                    _GZ = sys.modules.get("kern.gesetze"); _PE = sys.modules.get("kern.personen")
                    try:
                        _sp = _PE._SPIEL[0] if _PE else None
                        if _GZ and _GZ._gruppe_groll(f, g, hg, getattr(_sp, "erledigt", {}) if _sp else {}): k *= 2
                    except Exception: pass
                if tolerierer: k *= 0.5
                s -= k
    # Beziehung
    _c1 = s
    if f != kopf:
        b = BW[(f, kopf)] - BWMITTE
        s += b / 5 if (b < 0 or "--bwhalb" not in sys.argv) else b / 10
    for q in combo:
        if q not in (f, kopf) and BW[(f, q)] < 0: s += BW[(f, q)] / 5
    for q in tolq:
        if q != f and BW[(f, q)] < 0: s += HALB * BW[(f, q)] / 5   # Tolerierer zählen halb (S)
    _c2 = s
    s -= groll(f, kopf) / 4 if f != kopf else sum(groll(kopf, q) for q in combo if q != kopf) / 4
    _c3 = s
    if "--abloese" in sys.argv and f != kopf and kopf in KANDIDAT and f not in KANDIDAT:
        # Ablösewille (S): wer diese Regierung stützt, hält den anderen Kandidaten fern
        o = [k for k in KANDIDAT if k != kopf][0]
        s += min(20, max(0, (BW[(f, kopf)] - BW[(f, o)]) / 5)) + groll(f, o) / 4
    # Kerninteresse: Abzug statt roter Linie (S)
    if TYP[p] == "Klientel" and "--ki_linie" not in sys.argv:
        for q in combo:
            if q == f: continue
            for i, g in enumerate(PRIO[q]):
                if ki_eigen(p, g) and haltung(p, g) != 0 and haltung(HAUPT[q], g) == -haltung(p, g):
                    s -= (30 if i == 0 else 10) * tg(f, 0)
    if PRIO_GEGEN and f != kopf:
        # Frage FAX (Nachtrag 3 zu Folgeauftrag zu v40, Punkt 4, Vorschlag, Werte S, KT_AN=prio_gegen). Die wichtigste eigene Priorität
        # gegen die Prioritäten der Partner, wie der Abzug für Kerninteressen der Klientelparteien, für alle Typen. Je Priorität eines
        # Partners mit der Gegenhaltung zur eigenen wichtigsten, bei seiner wichtigsten −30, bei den anderen −10, mal Inhaltegewicht.
        # Vorbild Lieberman 2019, Wehrdienst gegen Shas und UTJ. Ein Mitglied einer Fraktion rechnet mit seinen eigenen Prioritäten
        _pr = PRIO_MITGL.get(f) or PRIO[f]
        if _pr:
            g0 = _pr[0]; h0 = haltung(p, g0)
            if h0:
                for q in combo:
                    if q == f: continue
                    for i, g in enumerate(PRIO[q][:3]):
                        if g == g0 and haltung(HAUPT[q], g) == -h0: s -= (30 if i == 0 else 10) * tg(f, 0)
    if "--prio_konflikt" in sys.argv and PRIO[f]:
        g0 = PRIO[f][0]
        for q in combo:
            if q == f or not PRIO[q] or PRIO[q][0] != g0: continue
            if haltung(HAUPT[q], g0) == -haltung(p, g0) != 0: s -= 30 * tg(f, 0)
    # Ärger der Wähler
    _c4 = s
    ae = aerger_sitze(f, [q for q in combo if q != f]) + HALB * aerger_sitze(f, [q for q in tolq if q != f])
    if PAKET12 and f != kopf and f in KANDIDAT: ae *= 2   # 126 (Pascal) wer als Herausforderer angetreten ist, verärgert seine Wähler unter dem Gegner doppelt
    s -= 5 * ae * (0.5 if tolerierer else 1) * tg(f, 2)
    if _t is not None: _t.update(amt=_c1 - rw, bez=_c2 - _c1, groll=_c3 - _c2, ki=_c4 - _c3, aerger=s - _c4)
    if "--junior" in sys.argv and f != kopf and SITZE[f] > SITZE[kopf]: return -999, "größere Partei nicht unter kleinerer"
    if ANKLAGE_JUNIOR and f != kopf and CH[f]["typ"] == "Egoist" and angeklagt(f):
        # 272 (FT, Entscheidung von Pascal vom 12. Dezember 2026, Werte S), Messschalter KT_AUS=anklage_junior. Ein Egoist unter Anklage geht nicht als Juniorpartner, denn ohne das
        # Amt des Ministerpräsidenten verliert er nach der Deri-Regel jedes Amt (Doc Skandale), nur wenn er die Rotation zuerst bekommt.
        # Vorbild Netanyahu 2019 bis 2021, der Likud trat keiner Regierung Gantz bei, die Einheitsregierung 2020 begann mit ihm
        _r = halter.get("_rot") if isinstance(halter, dict) else None
        if not (_r and _r[0] == f): return -999, "Chef unter Anklage nicht als Juniorpartner"
    if f == kopf and "--mp" in sys.argv:
        s += K('MP', 50) * ((3 if CH[f]["typ"] == "Egoist" else tg(f, 1)) if "--typgewichte" in sys.argv else 1)   # Amt des Ministerpräsidenten
    # v338 (Abweichung 56, Doc Rotation) zuerst Ministerpräsident +30, als Zweiter +20, zusammen so viel wie das ganze Amt (+50).
    # Wer die zweite Hälfte abgibt, verliert, was der Partner bekommt. Mal Ämtergewicht, beim Egoisten dreifach. Statt eines harten
    # Neins pokert der Egoist um die Rotation (zugestehen)
    rot_ = halter.get("_rot") if isinstance(halter, dict) else None
    if rot_ and f in rot_:
        wf = 3 if CH[f]["typ"] == "Egoist" else tg(f, 1)
        # Entscheidung AH (7. Dezember 2026). Wer als Zweiter drankommt, rechnet seinen Teil mal der Chance, dass der Erste die Regierung
        # bei der Übergabe nach seinem Neuwahlanreiz nicht sprengt (S). Vorbilder, Gantz nahm 2020 eine Rotation an, die Netanyahu
        # brach, Lapid bekam sein Jahr 2022 von Bennett. Schalter KT_AUS=rot_chance
        ch_ = ROT_CHANCE[0](rot_[0], rot_[1], combo, halter) if ROT_CHANCE[0] else 1.0
        if f == kopf:
            # 229 (Pascal) Teilen will das Amt keiner, der es ganz haben könnte, Egoisten und Karrieristen am wenigsten. Und je kleiner der Partner,
            # desto teurer, bei 15 Sitzen einfach, bei 3 fünfmal so teuer
            if PAKET12: wf = max(wf, 3 if CH[f]["typ"] in ("Egoist", "Karrierist") else 1) * min(15.0, max(1.0, 15.0 / max(1, liste_sitze(rot_[1] if rot_[0] == f else rot_[0], combo))))
            s -= (50 - (30 if rot_[0] == f else 20 * ch_)) * wf
        else: s += (30 if rot_[0] == f else 20 * ch_) * wf
    if f == kopf and ROTATION and any(q in ROTATION and sum(SITZE[x] for x in combo) - SITZE[q] < 61 for q in combo if q != f):
        s -= 30 * (3 if CH[f]["typ"] == "Egoist" else 1)   # v337 (H) gibt den ersten Teil ab, nur unter Zwang
    if "--kandidat" in sys.argv and f in KANDIDAT and f != kopf:
        s -= 20   # zweiter Kandidat als Juniorpartner ohne Rotation (S)
    elif KANDIDAT_JUNIOR and f in KANDIDAT and f != kopf and not (rot_ and f in rot_):
        # Frage FAP (Bericht v38, Vorschlag, Standard aus, KT_AN=kandidat_junior). Die alte Regel des Verhandlungstests (--kandidat, nie im
        # Doc) nur ohne Rotation. Der andere Kandidat geht nicht ohne Rotation als Juniorpartner, −20 (S). Vorbild Herzog 2015 (Opposition,
        # Gespräche erst 2016), Gegenprobe Gantz 2020 mit Rotation
        s -= 20
    # Programm je Ressort
    # Folgeauftrag zu v11, I. Bei Erweiterung und Nachverhandlung zählt der Inhalt als Unterschied, Regierung mit der Partei gegen die
    # Regierung ohne sie (HALTER_OHNE, von koalition.nachverhandlung gesetzt). Unter den Ressorts der anderen leidet sie auch draußen
    if HALTER_OHNE[0] is not None and f != kopf and f not in HALTER_OHNE[1]:
        s += (programm(f, halter, kopf) - programm(f, HALTER_OHNE[0], kopf)) * tg(f, 0)
    else: s += programm(f, halter, kopf) * tg(f, 0)
    if f == kopf and "--polster" in sys.argv:
        s += min(12, 2 * max(0, sum(SITZE[x] for x in combo) - 61))   # Polster über 61 (S)
    return s, ""

HALTER_OHNE = [None, ()]   # Ressorts der Regierung ohne den Neuen und ihre Partner (koalition.nachverhandlung)
ROTATION = set()   # v337 (H) Fraktionen, denen die Rotation angeboten wird
ROT_CHANCE = [None]   # Entscheidung AH, von kern.koalition gesetzt (Erster, Zweiter, Kombination, Ressorts) -> Chance 0 bis 1
def will_kg(f, gesetz):
    """197 Will f das Koalitionsgesetz auch, das heißt dieselbe Haltung und eine Priorität oder ein Kerninteresse."""
    g = gesetz[1]; h = haltung(HAUPT[gesetz[0]], g); return f != gesetz[0] and h != 0 and haltung(HAUPT[f], g) == h and (g in (PRIO.get(f) or [])[:3] or ki_eigen(HAUPT[f], g))
def kg_teil(gesetz, alle):
    """Allein der volle Bonus, zu zweit je 60 %, ab drei je 40 %, weil keiner sagen kann, das gibt es nur wegen mir."""
    if not PAKET12: return 1.0
    n = 1 + sum(1 for x in alle[1:] if x in F and will_kg(x, gesetz)); return 1.0 if n == 1 else 0.6 if n == 2 else 0.4
def standardangebot(kopf, combo, mit_gesetz=True):
    if MEMO[0] is None: return _standardangebot(kopf, combo, mit_gesetz)
    set_reich(combo); t_ = TAUSCH.get((kopf, combo if isinstance(combo, tuple) else tuple(combo)))
    x = _gemerkt(4, (kopf, tuple(combo), mit_gesetz, tuple(t_.items()) if t_ else None, SOND[0], LETZTER[0], NEIN_PREIS[0], tuple(SITZE.values()), tuple(KANDIDAT)), lambda: _standardangebot(kopf, combo, mit_gesetz))
    return {k_: dict(v_) if isinstance(v_, dict) else list(v_) if isinstance(v_, list) else v_ for k_, v_ in x.items()}   # eine Kopie, der Verhandler ändert sein Angebot
def _standardangebot(kopf, combo, mit_gesetz=True):
    set_reich(combo)
    partner = [f for f in combo if f != kopf]
    ges = sum(SITZE[x] for x in combo)
    if "--schwesterbed" in sys.argv:
        # Bedingungen, die schon eine größere Schwesterpartei hält, zählen nicht für die eigene Zahl (S)
        def eigene(f): return [b for b in BEDS[f] if not any(g != f and SITZE[g] > SITZE[f] and b in BEDS[g] and schwester(f, g) for g in partner)]
        anzahl = {f: max(1, round(SITZE[f] / ges * 10), len(eigene(f))) for f in partner}
    else:
        anzahl = {f: max(1, round(SITZE[f] / ges * 10), len(BEDS[f])) for f in partner}
    _N = len(RESSORTS)   # 10, mit kleinen Ministerien 16
    if KLEINE_MIN:
        # Nachtrag 4, B1 b (von Pascal entschieden). Erwartung nach Gewicht (Gamson mit gewichteten Ressorts, Warwick und Druckman 2006),
        # Sitzanteil an der Koalition mal Summe der Gewichte. Der Partner bekommt so viele Ressorts, wie er in der Reihenfolge seiner
        # Wunschressorts braucht, um den Anspruch zu decken (S, bis auf 0,25), mindestens seine Bedingungen
        def _n_gew(f):
            ziel = SITZE[f] / ges * TOPF; n = 0; gw = 0.0
            for r in wichtig(f):
                if gw >= ziel - 0.25 and n >= 1: break
                gw += GEWICHT.get(r, 1); n += 1
            return max(1, n, len(BEDS[f]))
        anzahl = {f: _n_gew(f) for f in partner}
    while sum(anzahl.values()) > _N - 1:
        g = max(anzahl, key=lambda x: anzahl[x]); anzahl[g] -= 1
    anzahl[kopf] = _N - sum(anzahl[f] for f in partner)
    if KOPFG is not None and partner:
        # Folgeauftrag zu v20, AZ Schritt 2 a und b (Prüfung mit KT_AN=kopf_mp). Der Anspruch zählt nach Gewicht (Sitzanteil mal 20,
        # Doc), und das Amt des Ministerpräsidenten zählt mit 4 gegen den Anteil des Kopfs. Er nimmt nach seiner Rangfolge so viele
        # Ressorts, bis sein Anspruch gedeckt ist, den Rest teilen die Partner nach ihren Sitzen
        ziel_k = SITZE[kopf] / ges * TOPF - KOPFG; nk = 0; gw_ = 0.0
        for r in wichtig(kopf):
            if gw_ >= ziel_k - 0.5 and nk >= 1: break
            gw_ += GEWICHT.get(r, 1); nk += 1
        nk = max(1, min(nk, anzahl[kopf]))
        if nk < anzahl[kopf]:
            frei = _N - nk; gp = sum(SITZE[f] for f in partner) or 1
            mind = {f: max(1, len(eigene(f)) if "--schwesterbed" in sys.argv else len(BEDS[f])) for f in partner}
            anzahl = {f: max(mind[f], round(SITZE[f] / gp * frei)) for f in partner}
            while sum(anzahl.values()) > frei:
                g = max((f for f in partner if anzahl[f] > mind[f]), key=lambda x: anzahl[x] - SITZE[x] / gp * frei, default=None)
                if g is None: break
                anzahl[g] -= 1
            while sum(anzahl.values()) < frei:
                g = min(partner, key=lambda x: anzahl[x] - SITZE[x] / gp * frei); anzahl[g] += 1
            anzahl[kopf] = _N - sum(anzahl[f] for f in partner)
    benannt = {}
    for f in sorted(partner, key=lambda x: -SITZE[x]):
        for r in (BEDS[f] + [wichtig(f)[0]] if "--wunsch" in sys.argv else BEDS[f]):
            if r and r not in BEDS[f] and r == wichtig(kopf)[0]: continue
            if r and r not in benannt and sum(1 for x in benannt.values() if x == f) < anzahl[f]:
                benannt[r] = f
    # Folgeauftrag zu v16, AA (nur mit KT_AN=unentbehrlich). Ein Partner, ohne den die Koalition keine 61 Sitze hat, bekommt sein
    # erstes Wunschressort benannt, wenn es noch frei ist, der größere zuerst. Vorbilder Bennett 2015, Lieberman 2016
    if UNENTBEHRLICH_AN:
        for f in sorted(partner, key=lambda x: -SITZE[x]):
            r = wichtig(f)[0] if wichtig(f) else None
            if ges - SITZE[f] < 61 and r and r not in benannt and sum(1 for x in benannt.values() if x == f) < anzahl[f]: benannt[r] = f
    for r, f in (TAUSCH.get((kopf, tuple(combo))) or {}).items():   # 453 Ressorttausch aus der Sondierung
        if r not in benannt: benannt[r] = f
    halter = verteilen(kopf, partner, anzahl, benannt)
    gesetz = None
    if mit_gesetz:
        best = None
        for f in partner:
            if not PRIO[f]: continue
            g = PRIO[f][0]
            ohne = summe(f, kopf, combo, halter, None)[0]
            mit = summe(f, kopf, combo, halter, (f, g))[0]
            kost = summe(kopf, kopf, combo, halter, None)[0] - summe(kopf, kopf, combo, halter, (f, g))[0]
            if kost < 20:
                key = -ohne if "--dringend" in sys.argv else mit - ohne
                if best is None or key > best[0]: best = (key, (f, g))
        gesetz = best[1] if best else None
    if "--sparen" in sys.argv and mit_gesetz:
        # Sparangebot (S): der Verhandler nimmt Partnern, die deutlich im Grünen liegen, Ressorts zurück, solange sie bei +SPAR bleiben
        SP0 = K("SPAR", 10)
        # Hebel des Verhandlers (S): wer keine markierte Option beim anderen Kandidaten hat, muss mit weniger zufrieden sein
        def alt_option(f):
            if _MARKS is None: return True
            return any(c2[0] != kopf and f in c2 and all(x[0] for x in m.values()) for c2, m in _MARKS.items())
        SPF = {f: (SP0 if alt_option(f) else K("SPAR_OHNE", 0)) for f in partner}
        for _ in range(10):
            best = None
            for f in partner:
                if anzahl[f] <= max(1, len(BEDS[f])): continue
                na = dict(anzahl); na[f] -= 1; na[kopf] += 1
                nb = {r: h for r, h in benannt.items() if not (h == f and r not in BEDS[f] and sum(1 for x in benannt.values() if x == f) > na[f])}
                nh = verteilen(kopf, partner, na, nb)
                sf = summe(f, kopf, combo, nh, gesetz)[0]
                if sf >= SPF[f] and all(summe(g, kopf, combo, nh, gesetz)[0] >= SPF[g] or summe(g, kopf, combo, nh, gesetz)[0] >= summe(g, kopf, combo, halter, gesetz)[0] for g in partner):
                    if best is None or sf > best[0]: best = (sf, na, nb, nh)
            if not best: break
            _, anzahl, benannt, halter = best
    return {"anzahl": anzahl, "benannt": benannt, "halter": halter, "gesetz": gesetz}

BWMITTE = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--bwmitte=")), 0))
GRENZE = {"pragmatisch": -25 * K("GRENZE", 1), "prinzipientreu": -15 * K("GRENZE", 1), "kompromisslos": -5 * K("GRENZE", 1)}
MITGLIEDER = {"ZU": ["Awoda", "Hatnua"], "VL": ["Hadash", "Ra'am", "Balad", "Ta'al"], "JH": ["Jüdisches Heim", "Tkuma"]}
if "--2026" in sys.argv: MITGLIEDER = dict(S26.MITGLIEDER)
def grenze_p(p):
    """Grenze nach dem Anteil des Chefs. Eine eben erst entstandene Partei steht noch nicht in der Tabelle, sie zählt wie prinzipientreu."""
    return GRENZE[(D["CHEFS"].get(p) or {}).get("anteil", "prinzipientreu")]
def grenze(f):
    """Eine gemeinsame Fraktion geht nur rein, wenn auch ihr strengstes Mitglied mitgeht (S, neu im Test)."""
    return max(grenze_p(p) for p in MITGLIEDER.get(f, [HAUPT[f]]))

def _uebrige(f):
    """Die Parteien der Fraktion außer der an der Spitze. 472, vorher immer alle ab der zweiten, auch wenn die Spitze nicht vorn stand."""
    ps = MITGLIEDER.get(f, []); return [p for p in ps if p != HAUPT[f]] if MITGLIED_PREIS else ps[1:]
import contextlib
_BWK = [None, {}]
@contextlib.contextmanager
def als_mitglied(f, p):
    """Rechnet die Fraktion f vorübergehend mit den Daten ihres Mitglieds p."""
    # Laufzeit: die Schlüssel von BW mit f werden je Größe von BW einmal gesucht statt bei jedem Aufruf (gleicher Inhalt)
    if _BWK[0] != len(BW):
        _BWK[0] = len(BW); _BWK[1] = {}
        for k_ in BW:
            for x_ in set(k_): _BWK[1].setdefault(x_, []).append(k_)
    alt = (HAUPT[f], CH[f], RANG[f], WR[f], BEDS[f], {k: BW[k] for k in _BWK[1].get(f, ())})
    HAUPT[f] = p; CH[f] = D["CHEFS"].get(p) or CH.get(f) or {"typ": "Loyalist", "anteil": "prinzipientreu", "nachtragend": "normal", "name": p}; WR[f] = wunschressorts(p)
    if PRIO_GEGEN: PRIO_MITGL[f] = prioritaeten(p)   # FAX, nur für die eigene Prüfung des Mitglieds
    RANG[f] = sorted(RESSORTS, key=lambda r: -WR[f][1][r]); BEDS[f] = []  # Bedingung setzt die größte Partei, kleinere Mitglieder nur Wünsche
    for g in [x for x in F if SITZE.get(x, 0) or x == f]:   # v337 nur Fraktionen mit Sitzen
        BW[(f, g)] = bw(f, g); BW[(g, f)] = bw(g, f)
    m_alt = memo_mitglied(f, p)
    try: yield
    finally:
        HAUPT[f], CH[f], RANG[f], WR[f], BEDS[f], b = alt
        BW.update(b); PRIO_MITGL.pop(f, None)
        if m_alt is not None and MEMO[0] is not None: MEMO[0] = m_alt

# 453 (Entscheidung von Pascal vom 26. Dezember 2026). Sagt ein Partner in der Sondierung nur wegen der Ressorts nein, tauscht der Verhandler. Der
# Partner bekommt sein wichtigstes Ressort, der bisherige Inhaber dafür das, was ihm vom Partner am wichtigsten ist. Sagen dann alle ja,
# gilt die Koalition als möglich, und das Standardangebot nennt beide Ressorts. Anlass, der Likud holte Kulanu ohne Not dazu, weil Hatnua zu
# dritt nur an der Verteidigung hing. Schalter KT_AUS=ressort_tausch
RESSORT_TAUSCH = "ressort_tausch" not in (_os.environ.get("KT_AUS") or "").split(",")
TAUSCH = {}   # (Verhandler, Kombination) -> {Ressort: Partei}
def _markieren(kopf, c, ang, rl):
    """Markierung aller Partner, dazu je Nein das wichtigste Ressort dessen, der nein sagt (Mitglied einer Fraktion für sich)."""
    m = {}; nein = {}
    for f in c:
        s, why = summe(f, kopf, c, ang["halter"], None)
        ok = s >= grenze(f) and not rl
        if "--mitglieder" in sys.argv:
            ok = s >= GRENZE[CH[f]["anteil"]] and not rl
            if not ok: nein[f] = (s - GRENZE[CH[f]["anteil"]], wichtig(f)[0])
            for p in _uebrige(f):
                with als_mitglied(f, p):
                    sp = summe(f, kopf, c, ang["halter"], None)[0]
                    if ok and sp < grenze_p(p): nein[f] = (sp - grenze_p(p), wichtig(f)[0])
                ok = ok and sp >= grenze_p(p)
        elif not ok: nein[f] = (s - grenze(f), wichtig(f)[0])
        m[f] = (ok, round(s, 1))
    return m, nein
def _tausch(kopf, c, ang, nein):
    """Ein Tausch für den einzigen Partner, der nein sagt, sonst None. Bedingungen anderer und das wichtigste Ressort des Verhandlers bleiben."""
    offen = {f: x for f, x in nein.items() if not (MENSCH[0] and MENSCH[0].beteiligt(f))}
    if len(offen) != 1: return None
    f, (fehlt, r) = next(iter(offen.items())); h = ang["halter"].get(r)
    if f == kopf or h is None or h == f or fehlt < -TAUSCH_NAH: return None
    if h == kopf and r == wichtig(kopf)[0] or r in BEDS[h]: return None
    meine = [x for x, y in ang["halter"].items() if y == f and x in RESSORTS and x not in BEDS[f]]
    if not meine: return None
    return {r: f, min(meine, key=wichtig(h).index): h}
TAUSCH_NAH = 60   # mehr hebt ein Tausch nie, spart nur Rechenzeit
def sondierung():
    """Markierungen ohne verdeckten Wert und ohne Koalitionsgesetz."""
    SOND[0] = True; memo_leeren()
    marks = {}; TAUSCH.clear()
    for kopf in KANDIDAT:
        for c in kombis(kopf):
            ang = standardangebot(kopf, c, mit_gesetz=False)
            rl = rote_linie(c); m, nein = _markieren(kopf, c, ang, rl)
            if RESSORT_TAUSCH and nein and not rl:
                neu_ = _tausch(kopf, c, ang, nein)
                if neu_:
                    TAUSCH[(kopf, c)] = neu_; m2, n2 = _markieren(kopf, c, standardangebot(kopf, c, mit_gesetz=False), rl)
                    if any(not (MENSCH[0] and MENSCH[0].beteiligt(f)) for f in n2): TAUSCH.pop((kopf, c))
                    else: m = m2
            marks[c] = m
    if "--toleranz" in sys.argv:
        for kopf in KANDIDAT:
            if "--minderheit_immer" in sys.argv or not any(c[0] == kopf and all(x[0] for x in m.values()) for c, m in marks.items()):
                marks.update(minderheit_marks(kopf))
    SOND[0] = False
    return marks

PRAES = [None]
OHNE_RIVALE = "ohne_rivale" not in (_os.environ.get("KT_AUS") or "").split(","); RIVALE_NAH = 0.9   # 514, Wert S
UMFRAGE_SITZE = {}; UNMUT = {}; ALTER_KOPF = [None]; LETZTER = [False]; VERDECKT_FEST = {}; VERDECKT_NEU = {}   # v338 (Lücke 35) vom Spiel gesetzt   # v338 Funktion (Kandidaten, Empfehlungen) -> wen der Präsident zuerst beauftragt

def teile(c):
    """Schlüssel einer Option in Partner und Tolerierer trennen (Tolerierer mit ~)."""
    return tuple(x for x in c if not x.startswith("~")), tuple(x[1:] for x in c if x.startswith("~"))

def minderheit_kombis(kopf):
    out = []
    rest = [f for f in F if f != kopf and SITZE.get(f, 0) > 0]   # v337 nur Fraktionen mit Sitzen, sonst wächst die Rechnung mit jeder neuen Liste
    # Rechenzeit (Ü). Bei mehr als 8 möglichen Partnern zählen für Minderheitsregierungen nur die 8 größten Fraktionen. Mit 13
    # Partnern brauchte eine einzige Nachverhandlung über 4 Minuten, ein Lauf des Verlaufstests hing so über 15 Minuten
    if len(rest) > 8: rest = sorted(rest, key=lambda f: -SITZE.get(f, 0))[:8]
    for n in range(0, len(rest) + 1):
        for pc in itertools.combinations(rest, n):
            P = (kopf,) + pc; sp = sum(SITZE[x] for x in P)
            if sp >= 61: continue
            # Wer selbst Kandidat für das Amt ist, toleriert keine Minderheitsregierung eines anderen Kandidaten (S). Er kann als
            # Partner eintreten oder auf die Neuwahl setzen. Vorher ließ der Likud mit 31 Sitzen eine Regierung der Zionistischen
            # Union allein mit 28 Sitzen durch (9 von 36 Läufen bei der Regierungsbildung 2015)
            andere = [f for f in rest if f not in pc and not (f in KANDIDAT and f != kopf)]
            for k in range(1, min(len(andere), 5) + 1):   # v338 (Lücke 282) begrenzt nur über überzählig (Ü höchstens 5 für die Rechenzeit)
                for tc in itertools.combinations(andere, k):
                    ges = sp + sum(SITZE[x] for x in tc)
                    if ges < 61: continue
                    ueber = sum(1 for x in pc + tc if ges - SITZE[x] >= 61)
                    if ueber > MAX_UEBER: continue
                    out.append(P + tuple("~" + t for t in tc))
    if ("min", kopf, kopf) in NICHT: return []   # V b zweiter Teil, dieser Kopf zieht die Neuwahl jeder Minderheit vor
    return [c for c in out if not any(("min", x.lstrip("~"), kopf) in NICHT for x in c[1:])]

def mark_ok(f, s, kopf, P, halter, T, als_tol):
    ok = s >= GRENZE[CH[f]["anteil"]]
    for p in _uebrige(f):
        with als_mitglied(f, p):
            if als_tol: sp = summe(f, kopf, P + (f,), halter, None, tol=(f,), tolq=[t for t in T if t != f])[0]
            else: sp = summe(f, kopf, P, halter, None, tolq=T)[0]
        ok = ok and sp >= grenze_p(p)
    return ok

def minderheit_marks(kopf):
    marks = {}
    for c in minderheit_kombis(kopf):
        P, T = teile(c)
        ang = standardangebot(kopf, P, mit_gesetz=False)
        rl = rote_linie(P) or any(streit(t, kopf) >= 60 for t in T)
        m = {}
        for f in P:
            s, why = summe(f, kopf, P, ang["halter"], None, tolq=T)
            m[f] = (mark_ok(f, s, kopf, P, ang["halter"], T, False) and not rl, round(s, 1))
        for t in T:
            s, why = summe(t, kopf, P + (t,), ang["halter"], None, tol=(t,), tolq=[x for x in T if x != t])
            m["~" + t] = (mark_ok(t, s, kopf, P, ang["halter"], T, True) and not rl, round(s, 1))
        marks[c] = m
    return marks

def dreieck_cdf(x):
    w = 20 * K('VERDECKT', 0.5)   # verdeckter Wert, zwei Würfe, v213 von -5 bis +5, zusammen -10 bis +10
    if x <= -w: return 0.0
    if x >= w: return 1.0
    return (x + w) ** 2 / (2 * w * w) if x <= 0 else 1 - (w - x) ** 2 / (2 * w * w)

import os as _os
GEGEN_ART = _os.environ.get("KT_GEGEN", "noetig")   # fest, wert oder noetig (Testschalter)
# Frage DU (Folgeauftrag zu v24, Punkt B, Vorschlag, Entscheidung offen, Standard aus, an mit KT_AN=gegen_alternative). Der Verhandler
# gibt ein Gegenangebot nur zu, wenn er danach nicht unter seiner besten anderen Option liegt, bei der in der Sondierung alle ja gesagt
# haben (Doc Verhandler „nachgeben, ablehnen oder andere Option“, der Computer nimmt die beste nach Wert). Vorher reichte eine Summe
# über 0. Gemessen v217, der Likud gab 2015 in 12 von 36 Läufen Yisrael Beiteinu die Rotation (Summe 9 minus 60 für das halbe Amt beim
# Egoisten), obwohl die Option mit UTJ ihm 1,9 brachte und alle ja sagten. Nach dem Wechsel 2017 platzt die Regierung
GEGEN_ALT = "gegen_alternative" not in (_os.environ.get("KT_AUS") or "").split(",")   # 224 (DU), Entscheidung von Pascal im Folgeauftrag zu v25, IM STANDARD, Messschalter KT_AUS=gegen_alternative
AUFG_JA = "aufgedeckt_ja" not in (_os.environ.get("KT_AUS") or "").split(",")   # 308 (FAO 1, Entscheidung 14. Dezember 2026), Standard
_GESCH = [set()]   # 306, in dieser Regierungsbildung schon gescheiterte Optionen (von formation und formation_tol gesetzt)
ALT_GESCH = "alt_gescheitert" not in (_os.environ.get("KT_AUS") or "").split(",")
def _alt_wert(kopf, c):
    """Frage DU. Wert der besten anderen Option des Verhandlers, bei der in der Sondierung alle ja gesagt haben, mindestens 0."""
    best = 0.0
    for c2, m in (_MARKS or {}).items():
        if c2[0] != kopf or set(c2) == set(c) or kopf not in m: continue
        # 306 (Folgeauftrag zu v37, Punkt 3 c, Berichtigung nach dem Doc zu 224, Schalter KT_AUS=alt_gescheitert). Eine Option, die in
        # dieser Regierungsbildung schon gescheitert ist, ist keine andere Option mehr (Doc Verhandler, nachgeben, ablehnen oder andere
        # Option). Vorher hielt sie den Boden für Gegenangebote hoch, zwei Optionen blockierten sich gegenseitig (2015, Block 60)
        if ALT_GESCH and c2 in _GESCH[0]: continue
        if all(x[0] for x in m.values()): best = max(best, m[kopf][1])
    return best
# 472 (Pascal, 26. Dezember 2026, Schalter KT_AUS=mitglied_preis). In einer gemeinsamen Fraktion antwortet jede Partei für sich, vorher zählte
# in der Verhandlung nur die an der Spitze. Sagt eine nein (unter −15, wie jeder Partner), nennt sie zuerst ihren Preis, höchstens zwei
# Zugeständnisse aus Koalitionsgesetz und Ressort. Der Verhandler zahlt, solange er und die übrigen dabei bleiben. Zahlt er nicht, kündigt
# sie die Fraktion und geht in die Opposition. Reicht es ohne sie nicht für 61 Sitze, scheitert der Versuch an ihr
MITGLIED_PREIS = "mitglied_preis" not in (_os.environ.get("KT_AUS") or "").split(",")
TRENN = 10.0   # 49 der Verlust der Fraktion zählt als Nachteil, so viel unter der Grenze nimmt eine Partei hin, statt zu gehen
def mitglied_sitze(p): return int(round(MITGLIED_SITZE.get(p) or 0))   # so viele nimmt sie mit, wie in listenereignis.fraktion_verlassen
def _mitglieder(f):
    """Die übrigen Parteien der Fraktion mit Sitzen, ohne die an der Spitze und ohne Spieler (die fragt aktionen/bildung selbst)."""
    ps = [p for p in MITGLIEDER.get(f) or [] if p != HAUPT[f] and mitglied_sitze(p) and p in D["CHEFS"]]
    if MENSCH[0]: ps = [p for p in ps if not MENSCH[0].ist(p)]
    return ps
def _mitglied_wert(f, p, kopf, P, T, halter, gesetz):
    with als_mitglied(f, p): return float(summe(f, kopf, P, halter, gesetz, tolq=T)[0])
def mitglied_preis(kopf, P, T, f, p, benannt, anzahl, gesetz, halter, bleibt):
    """Preis der Partei p als neues Angebot, mit der sie mitgeht, sonst None. bleibt(halter, gesetz) sagt, ob die übrigen dabei bleiben."""
    with als_mitglied(f, p): wunsch = [r for r in wichtig(f)[:3]]; prio = prioritaeten(p)[:1]
    stand = (dict(benannt), dict(anzahl), gesetz, halter, _mitglied_wert(f, p, kopf, P, T, halter, gesetz)); art = []
    for _ in range(2):
        moegl = []
        if prio and (stand[2] is None or stand[2][0] == f) and stand[2] != (f, prio[0]): moegl.append(("gesetz", prio[0], (stand[0], stand[1], (f, prio[0]), stand[3])))
        for r in wunsch + [r for r in RESSORTS if r not in wunsch]:
            h = stand[3].get(r)
            if h != kopf or r == wichtig(kopf)[0] or r in BEDS[kopf]: continue
            nb = {k: v for k, v in stand[0].items() if k != r}; nb[r] = f; nan = dict(stand[1]); nan[f] += 1; nan[kopf] -= 1
            if nan[kopf] < 1 or not kopf_genug(kopf, P, dict(stand[3], **{r: f})): continue
            moegl.append(("ressort", r, (nb, nan, stand[2], dict(stand[3], **{r: f}))))   # die übrige Verteilung bleibt
        best = None
        for a_, w_, z in moegl:
            if not bleibt(z[3], z[2]): continue
            x = _mitglied_wert(f, p, kopf, P, T, z[3], z[2])
            if x > stand[4] and (best is None or x > best[0]): best = (x, a_, w_, z)
        if best is None: return None
        stand = best[3] + (best[0],); art.append((best[1], best[2]))
        if best[0] >= 0: return stand[:4], art
    return None
def mitglieder_klaeren(kopf, P, T, benannt, anzahl, gesetz, halter, bleibt, zahlt=True):
    """Alle Partner haben ja gesagt. Zurück kommt (Angebot, bezahlt, gekündigt, dagegen). dagegen nennt die Partei, an der es scheitert."""
    ang = (benannt, anzahl, gesetz, halter); bez = []; weg = []
    if not MITGLIED_PREIS: return ang, bez, weg, None
    ges = sum(SITZE[x] for x in P)
    for f in P[1:]:
        for p in (getattr(MENSCH[0], "dagegen", {}).get(f) or []) if MENSCH[0] else []:   # 49 ein Spieler sagt als Partner in der Fraktion Nein
            n = mitglied_sitze(p)
            if T or ges - n < 61: return ang, bez, weg, (f, p)
            ges -= n; weg.append((f, p))
        for p in _mitglieder(f):
            if _mitglied_wert(f, p, kopf, P, T, ang[3], ang[2]) >= -15: continue
            z = mitglied_preis(kopf, P, T, f, p, *ang, bleibt) if zahlt else None
            if z and all(_mitglied_wert(f2, p2, kopf, P, T, z[0][3], z[0][2]) >= -15 for f2, p2, _ in bez): ang = z[0]; bez.append((f, p, z[1])); continue
            if _mitglied_wert(f, p, kopf, P, T, ang[3], ang[2]) >= -15 - TRENN: continue   # 49 sie gibt nach, die Fraktion ist ihr mehr wert
            n = mitglied_sitze(p)
            if T or ges - n < 61: return ang, bez, weg, (f, p)
            ges -= n; weg.append((f, p))
    return ang, bez, weg, None

def ersatz_ohne(kopf, c, f):
    """63 Gibt es eine noch nicht gescheiterte Mehrheit ohne f, in der alle zum Preis eines Standardangebots ja sagen und der Kopf
    nicht unter 0 liegt? Ein Spieler als Ersatz zählt als möglich, er wird gefragt."""
    offen = _GESCH[0] or set()
    for c2, m in list((_MARKS or {}).items()):
        if c2[0] != kopf or f in c2 or c2 in offen or not all(x[0] for x in m.values()): continue
        P, T = teile(c2)
        if T or sum(SITZE[x] for x in P) < 61: continue
        a = standardangebot(kopf, P)
        if summe(kopf, kopf, P, a["halter"], a["gesetz"])[0] < 0: continue
        if all((MENSCH[0] and MENSCH[0].beteiligt(g)) or summe(g, kopf, P, a["halter"], a["gesetz"])[0] >= (5 if CH[g]["typ"] == "Strippenzieher" else 0) for g in P[1:]):
            set_reich(c); return True
    set_reich(c)
    return False

PAKET12 = "paket12" not in (_os.environ.get("KT_AUS") or "").split(",")   # Regeln vom 31. Dezember 2026, Messschalter für den alten Stand
def kopf_genug(kopf, c, halter):
    """129 (Pascal) Der Regierungschef behält, was seinen Sitzen entspricht, sein Amt zählt mit. 1 Gewicht Spielraum."""
    if KOPFG is None or not PAKET12: return True
    return sum(GEWICHT.get(r, 1) for r, h in halter.items() if h == kopf) + KOPFG >= SITZE[kopf] / max(1, sum(SITZE[x] for x in c)) * TOPF - 1.0
def liste_sitze(f, c):
    """145 (Pascal) Die Sitze, mit denen f in Verhandlungen auftritt. In der Teilung stützen sich die Parteien einer Liste, solange sie mit am Tisch sitzen."""
    if not PAKET12 or not TEILEN[0]: return SITZE.get(f, 0)
    t = TEILEN[0][2]() if len(TEILEN[0]) > 2 else []
    k = next((m["f"] for m in t if m["fp"] == f), f); return sum(SITZE.get(x, 0) for x in {k} | {m["fp"] for m in t if m["f"] == k} if x in c or x == f)
def zugestehen(kopf, c, f, benannt, anzahl, gesetz, halter):
    # Gegenangebote nach ihrem Wert für den Fragenden statt in fester Reihenfolge (Empfehlung vom 6. Dezember 2026, gilt allgemein). Jede
    # mögliche Forderung wird gerechnet, der Verhandler muss mit ihr über 0 bleiben, gewählt wird die, die dem Fragenden am meisten
    # bringt. Für einen Kandidaten auf das Amt ist das die Rotation (Gantz 2020, Bennett 2021)
    _moeglich = []
    _boden = _alt_wert(kopf, c) if GEGEN_ALT else 0.0   # Frage DU
    _spk = MENSCH[0] is not None and MENSCH[0].fuehrt(kopf)   # verhandelt ein Spieler, entscheidet er selbst, was er gibt
    if _spk: _boden = float("-inf")
    for art in ("ressort", "gesetz", "gewicht", "rotation", "rotation_zuerst", "ohne_gb"):
        nb, nan, nges = dict(benannt), dict(anzahl), gesetz
        # v338 (Abweichung 56, Doc Rotation und Pokern) die Rotation ist Gegenangebot und Pokerziel machtbewusster Chefs (Karrierist,
        # Egoist, Strippenzieher), wenn es ohne sie keine Mehrheit gibt. Erst als Zweiter, ein Egoist verlangt danach, zuerst zu gehen
        if art == "rotation":
            if "_rot" in nb or CH[f]["typ"] not in ("Karrierist", "Egoist", "Strippenzieher") or sum(SITZE[x] for x in c) - liste_sitze(f, c) >= 61: continue
            # 63 (1.1.2) bevor der Kopf die Rotation abgibt, fragt er jeden Ersatz nach seinem Preis, gibt es eine Mehrheit ohne den
            # Fordernden, nimmt er die
            if not _spk and ersatz_ohne(kopf, c, f): continue
            nb["_rot"] = (kopf, f)
        elif art == "rotation_zuerst":
            if nb.get("_rot") != (kopf, f) or CH[f]["typ"] != "Egoist": continue
            nb["_rot"] = (f, kopf)
        elif art == "ohne_gb":   # 105 billig für den Kopf, er gibt kein Ministerium her
            og_ = ohne_gb(kopf, c, halter)
            if not PAKET12 or f in og_ or f in halter.values() or len(og_) >= OHNE_GB: continue
            nb["_og"] = tuple(og_) + (f,)
        if art == "ressort":
            # v338 (Lücke 269) die zählenden Wunschressorts (Erwartung durch 2, 1 bis 3), nicht nur das erste
            _erw = SITZE[f] / max(1, sum(SITZE[x] for x in c)) * 20
            kand = wichtig(f)[:3] if "--bestesfreies" in sys.argv else wichtig(f)[:max(1, min(3, round(_erw / 2)))]
            if PAKET12 and SITZE[f] / max(1, sum(SITZE[x] for x in c)) * TOPF < 3: kand = [x for x in kand if x not in GROSSE3]   # 129 ein großes Ressort nur, wer dafür groß genug ist
            frei = [x for x in kand if halter.get(x) != f and not ("--schutz" in sys.argv and x == wichtig(kopf)[0])
                      and not (x in nb and nb[x] != kopf)]
            r = frei[0] if frei else None
            if "--kompromiss" in sys.argv and frei:
                # Kompromiss (S): das leichteste Wunschressort, das die Lücke schließt, sonst das, das am meisten bringt
                def probe(x):
                    nb2 = {k: v for k, v in nb.items() if k != x}; nb2[x] = f; nan2 = dict(nan)
                    if sum(1 for y in nb2.values() if y == f) > nan2[f]: nan2[f] += 1; nan2[kopf] -= 1
                    if nan2[kopf] < 1: return -999
                    return summe(f, kopf, c, verteilen(kopf, c[1:], nan2, nb2), gesetz)[0]
                ok = sorted([x for x in frei if probe(x) >= 0], key=lambda x: GEWICHT[x])
                r = ok[0] if ok else max(frei, key=probe)
            if r is None: continue
            nb = {k: v for k, v in nb.items() if k != r}; nb[r] = f
            if sum(1 for x in nb.values() if x == f) > nan[f]: nan[f] += 1; nan[kopf] -= 1
        elif art == "gesetz":
            if gesetz is not None or not PRIO[f]: continue
            nges = (f, PRIO[f][0])
        elif art == "gewicht":
            if nan[kopf] <= 1: continue
            nan[f] += 1; nan[kopf] -= 1
        if nan[kopf] < 1: continue
        nh = verteilen(kopf, c[1:], nan, nb)
        # Folgeauftrag zu v21, Punkt 4 (BE), Prüfung Schritt 2 c, nur mit KT_AN=kopf_mp und KT_AN=kopf_grenze. Der Kopf gibt in der
        # Verhandlung kein Ressort mehr ab, wenn das Gewicht seiner Ressorts plus 4 für das Amt dadurch mehr als 1 unter seinem
        # Anspruch läge. Vorher zählte das Nachgeben nur die Zahl, der Likud behielt in der großen Koalition ein einziges Ressort
        if KOPFG is not None and KOPF_GRENZE and not _spk and art in ("ressort", "gewicht"):
            _gk = sum(GEWICHT.get(r_, 1) for r_, h_ in nh.items() if h_ == kopf) + KOPFG
            if _gk < SITZE[kopf] / max(1, sum(SITZE[x] for x in c)) * TOPF - 1.0: continue
        if "--umverteilen" in sys.argv and art != "gesetz" and nan[kopf] < anzahl[kopf]:
            # Umverteilen (S): statt selbst abzugeben, nimmt der Verhandler einem Partner, der deutlich im Grünen liegt, ein Ressort.
            # Ohne Alternative beim anderen Kandidaten muss der Partner mit weniger Abstand zufrieden sein
            best = (summe(kopf, kopf, c, nh, nges)[0], nb, nan, nh)
            for g in c[1:]:
                if g == f or nan[g] <= max(1, len(BEDS[g])): continue
                na2 = dict(nan); na2[g] -= 1; na2[kopf] += 1
                nb2 = {r: h for r, h in nb.items() if not (h == g and r not in BEDS[g] and sum(1 for x in nb.values() if x == g) > na2[g])}
                nh2 = verteilen(kopf, c[1:], na2, nb2)
                altg = _MARKS is not None and any(c2[0] != kopf and g in c2 and all(x[0] for x in m.values()) for c2, m in _MARKS.items())
                if summe(g, kopf, c, nh2, nges)[0] < (K("SPAR", 10) if altg else K("SPAR_OHNE", 0)): continue
                if summe(f, kopf, c, nh2, nges)[0] < summe(f, kopf, c, nh, nges)[0]: continue
                o = summe(kopf, kopf, c, nh2, nges)[0]
                if o > best[0]: best = (o, nb2, na2, nh2)
            _, nb, nan, nh = best
        if summe(kopf, kopf, c, nh, nges)[0] >= _boden:
            _moeglich.append((summe(f, kopf, c, nh, nges)[0], len(_moeglich), summe(kopf, kopf, c, nh, nges)[0], (nb, nan, nges, nh)))
    if not _moeglich: return None
    if GEGEN_ART == "fest": return _moeglich[0][3]   # alte feste Reihenfolge (Ressort, Gesetz, Gewicht, Rotation)
    if GEGEN_ART == "wert": return max(_moeglich, key=lambda z: (z[0], -z[1]))[3]   # was dem Fragenden am meisten bringt (v108)
    # Gegenvorschlag (Entscheidung offen). Der Verhandler zahlt nicht mehr als nötig. Unter den Forderungen, die den Fragenden auf seine
    # Ja-Grenze bringen (öffentliche Summe, den verdeckten Wert kennt er nicht), gibt er die, die ihn selbst am wenigsten kostet.
    # Reicht keine, bekommt der Fragende die, die ihm am meisten bringt. Die Rotation kommt so, wenn Ressort, Gesetz und Gewicht die
    # Lücke nicht schließen (Gantz 2020 mit dem anderen Kandidaten und der Anklage, Bennett 2021 im fremden Lager)
    ja_ = 5 if CH[f]["typ"] == "Strippenzieher" else 0
    reicht = [z for z in _moeglich if z[0] >= ja_]
    if reicht: return max(reicht, key=lambda z: (z[2], -z[1]))[3]
    return max(_moeglich, key=lambda z: (z[0], -z[1]))[3]

def nachbessern(kopf, c, ang, verdeckt, aufgedeckt):
    benannt, anzahl, gesetz, halter = dict(ang["benannt"]), dict(ang["anzahl"]), ang["gesetz"], ang["halter"]
    if "--nachbessern" in sys.argv:
        for _ in range(3):
            def real(f): return summe(f, kopf, c, halter, gesetz)[0] + verdeckt[(f, kopf)]
            schwach = [f for f in c[1:] if (f, kopf) in aufgedeckt and real(f) < (5 if CH[f]["typ"] == "Strippenzieher" else 0)]
            if not schwach: break
            z = zugestehen(kopf, c, min(schwach, key=real), benannt, anzahl, gesetz, halter)
            if not z: break
            benannt, anzahl, gesetz, halter = z
    return {"benannt": benannt, "anzahl": anzahl, "gesetz": gesetz, "halter": halter}

_MARKS = None
POKER = "--poker" in sys.argv
PSTAT = {"pokert": 0, "bekommt": 0, "nein": 0, "geht": 0, "wer": Counter()}
_ANG = {}
WER = [None]
MITGLIED_SITZE = {}; EMPF_GROLL = []   # v338 (Abweichung 35) Sitze je Partei (vom Spiel gesetzt), Groll aus verschiedenen Empfehlungen
POKER_FORMATION = []   # v338 (Abweichung 59) (Verhandler, Pokernder, Verlierer) bei jedem Nachgeben in der Regierungsbildung
VERSUCHE = []   # 326 (Folgeauftrag zu v41, Punkt 2), je Bildung die wirklich verhandelten Optionen (Kopf, Option, Antworten), regierung.bilden leert
_DBG_FORM = bool(_os.environ.get("KT_DBG_FORM"))   # nur Diagnose (Folgeauftrag zu v37, Punkt 3 a), Ausgabe der Antworten je Versuch
# 461 (Doc Ablauf der Regierungsbildung, Versuche nacheinander, alle 2 Wochen einer). Mit einem Spieler läuft die Bildung über Wochen. WOCHEN hält,
# was aus den früheren Wochen bleibt (kern/spiel.py, _regierung_bilden, gesichert in s.koalsuche). Nach jedem gescheiterten Versuch hält die
# Rechnung an, zwei Wochen später läuft sie von vorn, und der nächste Versuch kommt dran. Verdeckte Werte, versuchte Angebote und die
# Reihenfolge der Verhandler bleiben. Ohne Spieler ist WOCHEN leer, dann laufen alle Versuche wie bisher in einem Zug
WOCHEN = [None]; GEGANGEN = [None]
class BildungPause(BaseException): """Der Auftrag ist vergeben oder ein Versuch gescheitert, der nächste kommt in 2 Wochen."""
def _frueher(verdeckt, versuche, zaehl):
    """Zwischenstand dieser Stufe (Mehrheit, Minderheit, Rotation) aus den letzten Wochen, sonst None."""
    W_ = WOCHEN[0]
    if not W_ or NUR[0]: return None
    st = W_["stufen"].setdefault(("--toleranz" in sys.argv, "--minderheit_nach_scheitern" in sys.argv, tuple(sorted(ROTATION))), {"versuche": versuche, "weg": {}, "aufgedeckt": set(), "versucht": set(), "fehl": set()})
    for f, k in list(st["aufgedeckt"]):
        k3 = (f, k, (CH.get(f) or {}).get("name"))
        if k3 in VERDECKT_NEU: verdeckt[(f, k)] = VERDECKT_NEU[k3]
        else: st["aufgedeckt"].discard((f, k))   # ein neuer Chef hat einen neuen verdeckten Wert
    if W_["auftrag"] is None: W_["auftrag"] = (versuche[0][0], {k: int(round(n)) for k, n in zaehl.items()}); raise BildungPause()   # in der Wahlwoche Sondierung und Empfehlungen
    return st
def _pause(kopf, st, c=None, antw=None):
    if st is None: return
    st["weg"][kopf] = st["weg"].get(kopf, 0) + 1; W_ = WOCHEN[0]
    W_["log"].append((kopf, tuple(c) if c else None, dict(antw or {}), sorted(GEGANGEN[0]) if GEGANGEN[0] else None)); GEGANGEN[0] = None
    if W_["nr"] < W_["hoechstens"]: raise BildungPause()   # danach ist die Frist um, der Rest entscheidet sich in dieser Woche
def _verbraucht(kopf, n):
    """Ein Spieler als Verhandler hat seine Versuche einmal, nicht noch einmal in jeder Stufe, und wird je Woche einmal gefragt.
    0 frei, 1 seine Versuche sind um (nur Minderheiten gehen noch), 2 diese Woche schon verhandelt."""
    W_ = WOCHEN[0]
    if not W_ or NUR[0] or not (MENSCH[0] and MENSCH[0].fuehrt(kopf)): return 0
    if any(x[0] == kopf for x in W_["log"][W_["gemeldet"]:]): return 2
    return int(sum(1 for x in W_["log"] if x[0] == kopf) >= n)

# Fix 144 (1.1.3). Parteien einer gemeinsamen Fraktion sind nur beim Verhandeln selbst getrennt. Auswahl, Sondierung und Empfehlungen
# rechnen mit der ganzen Fraktion. TEILEN setzt das Spiel: (Kontext, der teilt, Funktion Ergebnis -> wieder ganze Fraktionen)
TEILEN = [None]
def teilung(): return TEILEN[0][0]() if TEILEN[0] else contextlib.nullcontext([])
def erweitern(c, teile_):
    """Die Option mit allen Parteien ihrer Fraktionen."""
    out = list(c)
    for m in teile_:
        if m["f"] in c: out.append(m["fp"])
        elif "~" + m["f"] in c: out.append("~" + m["fp"])
    return tuple(out)
def ganz(erg): return TEILEN[0][1](erg) if TEILEN[0] and erg else erg
def abspringer(kopf, P, antw, teile_, halter):
    """49 Sagt eine Partei einer Fraktion nein und reicht es ohne sie, geht es ohne sie weiter, sie verlässt die Fraktion."""
    los = [m["fp"] for m in teile_ if antw.get(m["fp"]) == "nein"]
    rest = tuple(f for f in P if f not in los)
    if not los or any(antw.get(f) != "ja" for f in rest[1:]) or sum(SITZE[f] for f in rest) < 61: return P, halter, []
    return rest, {r: (kopf if h in los else h) for r, h in halter.items()}, los

HAELT = [None]   # 191 vom Spiel gesetzt, (Kopf, Partner, Tolerierer, Ressorts) -> wer lieber Neuwahlen will
def ohne_sprenger(kopf, bew, fehl):
    """191 Wer die Regierung gleich wieder sprengen würde, sagt das, bevor verhandelt wird. Der Verhandler nimmt die nächste Möglichkeit und
    verbraucht dafür keinen Versuch. Vorher kam das Nein erst nach allen Zusagen."""
    if not HAELT[0] or NUR[0]: return bew
    i = 0
    while i < len(bew) and i < 6:
        c = bew[i][2]; P, T_ = teile(c)
        if not HAELT[0](kopf, P, T_, bew[i][3]["halter"], melden=i == 0): return bew[i:]
        fehl.add(c); i += 1
    return bew[i:]
def angebot_ohne_streit(kopf, c):
    """127 Scheitert die Koalition nur am Koalitionsgesetz, bietet der Verhandler zuerst ohne es an."""
    a = standardangebot(kopf, c)
    if not GESETZ_AUSWEG: return a
    wert = lambda f, x: summe(f, kopf, c, x["halter"], x["gesetz"])[0]
    kann = lambda x: all(dreieck_cdf(-15 - wert(f, x)) < 1 for f in c[1:])
    if kann(a): return a
    b = standardangebot(kopf, c, mit_gesetz=False) if a["gesetz"] else a
    if kann(b): return b
    if not AUSWEG_ZUSAGEN: return a
    # 61 (Alpha 1.2) In der Sondierung sagen alle ja, weil die Wunschressorts dort noch nicht zählen. Beim Angebot fielen solche Koalitionen dann
    # still heraus, sobald einer sein Wunschressort nicht bekam. Jetzt macht der Verhandler vorher dieselben Zugeständnisse wie auf ein
    # Gegenangebot, dem Schwächsten zuerst, je Partner höchstens zwei, solange er selbst nicht unter 0 fällt
    for x in (a, b):
        y = {"benannt": dict(x["benannt"]), "anzahl": dict(x["anzahl"]), "gesetz": x["gesetz"], "halter": x["halter"]}; mal = Counter()
        while True:
            schwach = [f for f in c[1:] if dreieck_cdf(-15 - wert(f, y)) >= 1]
            if not schwach: return y
            f = min(schwach, key=lambda q: (wert(q, y), q))
            z = zugestehen(kopf, c, f, y["benannt"], y["anzahl"], y["gesetz"], y["halter"]) if mal[f] < 2 else None
            if not z: break
            mal[f] += 1; y = dict(zip(("benannt", "anzahl", "gesetz", "halter"), z))
        if a is b: break
    return a
AUSWEG_ZUSAGEN = "ausweg_zusagen" not in (_os.environ.get("KT_AUS") or "").split(",")
GESETZ_AUSWEG = "gesetz_ausweg" not in (_os.environ.get("KT_AUS") or "").split(",")
EMPFEHLER_ZUERST = "empfehler_zuerst" not in (_os.environ.get("KT_AUS") or "").split(",")
def empfehler_vor(kopf, bew, wert):
    """48 Zuerst mit denen, die ihn empfohlen haben, andere nur dazu, wenn es ohne sie für 61 nicht reicht oder das gescheitert ist."""
    if not EMPFEHLER_ZUERST or NUR[0]: return bew
    return sorted(bew, key=lambda b: not (b[0] > 0 and wert(b) and all((WER[0] or {}).get(f) == kopf for f in b[2][1:])))
def _kappe(kopf, n, versuche):
    """170 höchstens 3, 2 und 1 Versuch je Kandidat, über Mehrheit und Minderheit zusammen. Sind alle verbraucht, entscheidet sich der Rest
    in dieser Woche als weitere Runden des letzten Versuchs."""
    W_ = WOCHEN[0]
    if not W_ or NUR[0] or W_["nr"] >= W_["hoechstens"]: return False
    war = Counter(k for k, _ in {(x[0], i) for i, x in enumerate(W_["log"])})
    if all(war[k] >= m for k, m in versuche): W_["nr"] = W_["hoechstens"]; return False
    return war[kopf] >= n
def formation(seed, log=False):
    global _MARKS
    memo_leeren()
    rnd = random.Random(seed); POKER_FORMATION.clear()
    if _MARKS is None: _MARKS = sondierung()
    marks = _MARKS
    if MENSCH[0]: MENSCH[0].marken(marks)
    # Empfehlungen
    empf = {}
    plan = {}
    if "--plan" in sys.argv:
        # erste Wahl jedes Kandidaten nach seinem Wert und der Erfolgschance aus den öffentlichen Markierungen
        for k in KANDIDAT:
            opts = []
            for c, m in marks.items():
                if c[0] != k or not all(x[0] for x in m.values()): continue
                ch = 1.0
                for f in c[1:]: ch *= 1 - dreieck_cdf(-15 - m[f][1])
                opts.append((m[k][1] * ch, m[k][1], c))
            if opts: plan[k] = max(opts)[2]
    for f in F:
        if f in KANDIDAT: empf[f] = f; continue
        if "--plan" in sys.argv:
            drin = [(marks[c][f][1], k) for k, c in plan.items() if f in c and marks[c][f][0]]
            if drin: empf[f] = max(drin)[1]; continue
            empf[f] = None
            if "--uebel" in sys.argv:
                lag = [k for k in KANDIDAT if LAGER[(f, k)]]
                if len(lag) == 1:
                    k = lag[0]; o = [x for x in KANDIDAT if x != k][0]
                    abst = {"pragmatisch": 20, "prinzipientreu": 40, "kompromisslos": None}[CH[f]["anteil"]]
                    if abst is not None and BW[(f, k)] - BW[(f, o)] >= abst and streit(f, k) < 60: empf[f] = k   # v338 (Lücke 278) Koalitionssperre
            continue
        best = None
        for c, m in marks.items():
            moeglich = all(x[0] for x in m.values()) if "--empf_alle" in sys.argv else True
            if f in m and m[f][0] and moeglich:
                if best is None or m[f][1] > best[0]: best = (m[f][1], c[0])
        empf[f] = best[1] if best else None
    if MENSCH[0]: MENSCH[0].empfehlungen(empf, plan)
    zaehl = Counter()
    # v338 (Abweichung 35, Doc Empfehlung) Parteien einer gemeinsamen Liste empfehlen jede für sich, mit ihren eigenen Summen. Empfehlen
    # sie verschieden, +15 Groll gegen den Partner, +30, wenn der Partner einen Kandidaten mit Beziehungswert unter 0 empfiehlt
    EMPF_GROLL.clear(); empf_mitgl = {}
    for f in F:
        mitgl = [p for p in MITGLIEDER.get(f, [HAUPT[f]]) if MITGLIED_SITZE.get(p)]
        if f in KANDIDAT or len(mitgl) < 2 or "--plan" not in sys.argv: continue
        for p in mitgl:
            if MENSCH[0] and MENSCH[0].ist(p): empf_mitgl[p] = MENSCH[0].empfehlung(p, plan); continue
            with als_mitglied(f, p):
                drin = []
                for k, c in plan.items():
                    if f not in c: continue
                    a_ = _ANG.get((k, c)) or standardangebot(k, c, mit_gesetz=False)
                    sp = summe(f, k, c, a_["halter"], None)[0]
                    if sp >= grenze_p(p): drin.append((sp, k))
                empf_mitgl[p] = max(drin)[1] if drin else None
        for p in mitgl:
            for q in mitgl:
                if p != q and empf_mitgl.get(p) != empf_mitgl.get(q):
                    kq = empf_mitgl.get(q)
                    EMPF_GROLL.append((p, q, 30 if (kq and BW.get((f, kq), 0) < 0) else 15))
    for f, k in empf.items():
        mitgl = [p for p in MITGLIEDER.get(f, [HAUPT[f]]) if p in empf_mitgl]
        if mitgl:
            tot = sum(MITGLIED_SITZE.get(p, 0) for p in mitgl) or 1
            for p in mitgl:
                if empf_mitgl[p]: zaehl[empf_mitgl[p]] += SITZE[f] * MITGLIED_SITZE.get(p, 0) / tot
            continue
        if k: zaehl[k] += SITZE[f]
    WER[0] = dict(empf)
    ordnung = sorted(KANDIDAT, key=lambda k: -zaehl[k])
    # v338 (Abweichung 14, Doc Kandidaten) kommt keiner der beiden auf 61 Empfehlungen, empfiehlt ein Egoist sich selbst und wird
    # dritter Kandidat (Phase 3). Ü der größte Egoist außerhalb der Kandidaten, seine Optionen werden wie in der Sondierung markiert
    if len(KANDIDAT) == 2 and max([zaehl[k] for k in KANDIDAT] or [0]) < 61:
        ego = [f for f in F if SITZE.get(f, 0) > 0 and f not in KANDIDAT and (MENSCH[0].selbst(f) if MENSCH[0] and MENSCH[0].fuehrt(f) else CH[f]["typ"] == "Egoist")]
        if ego:
            e = max(ego, key=lambda f: SITZE[f])
            for c in kombis(e):
                if c in marks: continue
                ang = standardangebot(e, c, mit_gesetz=False); rl = rote_linie(c)
                marks[c] = {f: ((lambda sv: (sv >= grenze(f) and not rl, round(sv, 1)))(summe(f, e, c, ang["halter"], None)[0])) for f in c}
            empf[e] = e; zaehl[e] += SITZE[e]; ordnung = ordnung + [e]
            if MENSCH[0]: MENSCH[0].marken(marks)
    # v338 (Lücke 14) Auftrag automatisch ab 61 Empfehlungen oder mehr als 3 Sitzen Vorsprung, sonst entscheidet der Präsident
    if PRAES[0] is not None and len(ordnung) >= 2 and zaehl[ordnung[0]] < 61 and zaehl[ordnung[0]] - zaehl[ordnung[1]] <= 3:
        erst = PRAES[0](ordnung[:2], dict(zaehl)); ordnung = [erst] + [k for k in ordnung if k != erst]
    ordnung = ordnung[:1] + sorted(ordnung[1:], key=lambda k: -zaehl[k])   # 512 den zweiten Auftrag bekommt, wer nach dem Ersten die meisten Empfehlungen hat
    versuche = [(ordnung[0], 3), (ordnung[1], 2)] + [(k, 1) for k in ordnung[2:3]]   # Phase 3, ein Versuch (dritter Kandidat)
    if NUR[0]: versuche = [(NUR[0], 1)]
    verdeckt = {}; aufgedeckt = set(); gescheitert = set(); versucht = set(); _GESCH[0] = gescheitert
    fr_ = _frueher(verdeckt, versuche, zaehl); weg_ = fr_["weg"] if fr_ else {}
    if fr_: versuche, aufgedeckt, versucht, gescheitert = fr_["versuche"], fr_["aufgedeckt"], fr_["versucht"], fr_["fehl"]; _GESCH[0] = gescheitert
    nr = sum(weg_.values()); gesamt_v = sum(n for _, n in versuche)
    for kopf, n in versuche:
        for v in range(min(n, weg_.get(kopf, 0)), n):
            nr += 1; LETZTER[0] = nr == gesamt_v   # v338 (Abweichung 171) auch im Hauptweg zählt die Umfrage im letzten Versuch doppelt
            if _verbraucht(kopf, n) or not (MENSCH[0] and MENSCH[0].fuehrt(kopf)) and _kappe(kopf, n, versuche): continue
            if MENSCH[0]: MENSCH[0].vor_versuch(nr, kopf, marks, gescheitert)
            opts = [c for c, m in marks.items() if c[0] == kopf and all(x[0] for x in m.values()) and (c not in gescheitert or "--nachbessern" in sys.argv)]
            if not opts: continue
            def hv(f):
                if MENSCH[0] and MENSCH[0].beteiligt(f): return 0.0   # ein Spieler hat keinen verdeckten Wert, er antwortet selbst
                if (f, kopf) not in verdeckt:
                    # v338 (Lücke 268) ein Wert je Partner und Verhandler für die ganze Regierungsbildung, auch über erneute
                    # Rechnungen (Egoist als dritter Kandidat, Minderheitsregierung) hinweg
                    k3 = (f, kopf, CH[f].get("name"))
                    if k3 in VERDECKT_FEST: verdeckt[(f, kopf)] = VERDECKT_FEST[k3]
                    elif k3 in VERDECKT_NEU: verdeckt[(f, kopf)] = VERDECKT_NEU[k3]
                    else: verdeckt[(f, kopf)] = K('VERDECKT', 0.5) * (rnd.uniform(-10, 10) + rnd.uniform(-10, 10))
                    VERDECKT_NEU[k3] = verdeckt[(f, kopf)]
                return verdeckt[(f, kopf)]
            if MENSCH[0] and MENSCH[0].fuehrt(kopf):
                r_ = MENSCH[0].verhandeln(kopf, nr, v + 1, n, marks, opts, hv)
                if r_: r_.update(versuch=nr, empf=dict(zaehl), marks=marks); return r_
                _pause(kopf, fr_, *MENSCH[0].zuletzt)
                continue
            bewertet = []
            for c in opts:
                if (kopf, c) not in _ANG: _ANG[(kopf, c)] = angebot_ohne_streit(kopf, c)
                ang = nachbessern(kopf, c, _ANG[(kopf, c)], verdeckt, aufgedeckt)
                own = summe(kopf, kopf, c, ang["halter"], ang["gesetz"])[0]
                ch = 1.0
                for f in c[1:]:
                    s = summe(f, kopf, c, ang["halter"], ang["gesetz"])[0]
                    # Vorschlag FAO 1 (Bericht v38, KT_AN=aufgedeckt_ja). Wer seinen verdeckten Wert schon gezeigt hat, zählt in der
                    # Erfolgschance nur, wenn er ohne Gegenangebot ja sagt (Ja-Grenze 0, Strippenzieher 5), vorher reichte −15
                    if (f, kopf) in aufgedeckt: ch *= 1.0 if s + verdeckt[(f, kopf)] >= ((5 if CH[f]["typ"] == "Strippenzieher" else 0) if AUFG_JA else -15) else 0.0
                    else: ch *= 1 - dreieck_cdf(-15 - s)
                bewertet.append((max(own, 0.1) * ch, own, c, ang))
            bewertet.sort(key=lambda x: (-x[0], -x[1]))
            # v338 (Lücke 266) eine gescheiterte Kombination mit unverändertem Angebot fällt heraus, der Computer weicht auf die
            # nächste Option aus, statt den Versuch zu verbrauchen
            def _key(c_, a_): return (c_, tuple(sorted(a_["benannt"].items())), tuple(sorted(a_["anzahl"].items())), a_["gesetz"])
            frisch = [b for b in bewertet if _key(b[2], b[3]) not in versucht]
            # 514 Den anderen Kandidaten nimmt der Verhandler nur dazu, wenn das deutlich mehr bringt. Vorher entschieden 2015 in etwa
            # jedem dritten Lauf Zehntelpunkte zwischen dem eigenen Lager und einer großen Koalition. Schalter KT_AUS=ohne_rivale
            if OHNE_RIVALE and frisch and any(f in KANDIDAT for f in frisch[0][2][1:]):
                w0 = frisch[0][0]; frisch.sort(key=lambda b: not (b[0] >= RIVALE_NAH * w0 and not any(f in KANDIDAT for f in b[2][1:])))
            frisch = empfehler_vor(kopf, frisch, lambda b: True)
            for b in bewertet:
                if _key(b[2], b[3]) in versucht: gescheitert.add(b[2])
            if _DBG_FORM: print("DBG-FORM Versuch", nr, kopf, "Optionen", len(opts), "bewertet", [(round(float(b[0]), 1), b[2]) for b in bewertet[:5]], "frisch", len(frisch), flush=True)
            frisch = ohne_sprenger(kopf, frisch, gescheitert)
            if not frisch: continue
            wert, own, c, ang = frisch[0]
            # 61 Bleibt nur eine Koalition, bei der ein Partner sein Mindestes nicht bekommt, wird trotzdem verhandelt, dann steht in den Nachrichten,
            # wer nein gesagt hat. Übersprungen wird nur, wer sein Nein schon gezeigt hat
            if wert <= 0 and (not AUSWEG_ZUSAGEN or any((f, kopf) in aufgedeckt for f in c[1:])): gescheitert.add(c); continue
            set_reich(c)
            # Antworten mit bis zu 2 Runden Gegenangeboten
            versucht.add((c, tuple(sorted(ang["benannt"].items())), tuple(sorted(ang["anzahl"].items())), ang["gesetz"]))
            with teilung() as teile_:
                orig = c; c = erweitern(c, teile_); erg = None
                if c != orig:
                    set_reich(c); ang = nachbessern(kopf, c, angebot_ohne_streit(kopf, c), verdeckt, aufgedeckt)
                halter, gesetz, anzahl, benannt = ang["halter"], ang["gesetz"], dict(ang["anzahl"]), dict(ang["benannt"])
                ok = False; gepokert = set()
                def jag(f): return 5 if CH[f]["typ"] == "Strippenzieher" else 0
                for runde in range(3):
                    antw = {}
                    for f in c[1:]:
                        if MENSCH[0] and MENSCH[0].beteiligt(f):
                            antw[f] = MENSCH[0].antwort(f, kopf, c, (), halter, gesetz, anzahl, runde, nr); continue
                        s = summe(f, kopf, c, halter, gesetz)[0] + hv(f)
                        ja = jag(f)
                        antw[f] = "ja" if s >= ja else ("gegen" if s >= -15 else "nein")
                        if _DBG_FORM: print("DBG-FORM", kopf, c, "Runde", runde, f, antw[f], "Summe", round(float(s - hv(f)), 1), "verdeckt", round(float(hv(f)), 1), flush=True)
                        if POKER and runde == 0 and antw[f] == "ja" and TYPGEW[CH[f]["typ"]][1] >= 1.5 and sum(SITZE[x] for x in c) - SITZE[f] < 61:
                            antw[f] = "gegen"; gepokert.add(f); PSTAT["pokert"] += 1
                        else:
                            aufgedeckt.add((f, kopf))
                    if gepokert and all(antw[f] != "nein" for f in c[1:]):
                        # Pokern (S): Erwartungswert. Nachgeben: Zugeständnis an den Pokernden, die anderen antworten nach ihrer bekannten Summe.
                        # Nein: mit der Wahrscheinlichkeit einer echten Drohung bleibt die beste Alternative ohne ihn
                        def wert(hal, ges):
                            ch = 1.0
                            for f in c[1:]:
                                if f in gepokert: continue
                                sf = summe(f, kopf, c, hal, ges)[0] + hv(f)
                                ch *= 1.0 if sf >= jag(f) else (0.5 if sf >= -15 else 0.0)
                            return max(summe(kopf, kopf, c, hal, ges)[0], 0.1) * ch
                        alt = 0.0
                        for c2, m2 in marks.items():
                            if c2[0] != kopf or c2 == c or c2 in gescheitert or any(x in c2 for x in gepokert) or not all(x[0] for x in m2.values()): continue
                            if (kopf, c2) not in _ANG: _ANG[(kopf, c2)] = standardangebot(kopf, c2)
                            a2 = _ANG[(kopf, c2)]; ch2 = 1.0
                            for f in c2[1:]: ch2 *= 1 - dreieck_cdf(-15 - summe(f, kopf, c2, a2["halter"], a2["gesetz"])[0])
                            alt = max(alt, max(summe(kopf, kopf, c2, a2["halter"], a2["gesetz"])[0], 0.1) * ch2)
                        echt = 1.0
                        for f in sorted(gepokert): echt *= 1 - dreieck_cdf(jag(f) - summe(f, kopf, c, halter, gesetz)[0])
                        ev_nein = wert(halter, gesetz) * echt + (1 - echt) * alt
                        best = None
                        for f in gemischt(gepokert, kopf, c, seed):   # bei gleichem Wert gewinnt der Erste
                            z = zugestehen(kopf, c, f, benannt, anzahl, gesetz, halter)
                            if z and (best is None or wert(z[3], z[2]) > best[0]): best = (wert(z[3], z[2]), f, z)
                        if best and best[0] >= ev_nein:
                            # v338 (Abweichung 59) Verlierer ist, wer das Verlangte sonst bekommen hätte (Ressort, das den Halter wechselt)
                            verl = sorted({halter[x] for x in halter if halter.get(x) not in (None, best[1]) and best[2][3].get(x) == best[1]})
                            POKER_FORMATION.append((kopf, best[1], tuple(verl)))
                            benannt, anzahl, gesetz, halter = best[2]; PSTAT["bekommt"] += 1; PSTAT["wer"][best[1]] += 1
                        else:
                            PSTAT["nein"] += 1
                            if any(summe(f, kopf, c, halter, gesetz)[0] + hv(f) < jag(f) for f in gepokert):
                                PSTAT["geht"] += 1; GEGANGEN[0] = {f for f in gepokert if summe(f, kopf, c, halter, gesetz)[0] + hv(f) < jag(f)}; antw = {f: "nein" for f in c[1:]}
                        for f in gepokert: aufgedeckt.add((f, kopf))
                        gepokert = set()
                        if any(a == "nein" for a in antw.values()): break
                        for f in [x for x in c[1:] if antw[x] == "gegen" and MENSCH[0] and MENSCH[0].beteiligt(x)]:   # 450 das Gegenangebot eines Spielers ging sonst verloren, wenn zugleich ein anderer pokerte
                            z = MENSCH[0].forderung(f, kopf, c, (), benannt, anzahl, gesetz, halter)
                            if z: benannt, anzahl, gesetz, halter = z
                        continue
                    c_, halter, los = abspringer(kopf, c, antw, teile_, halter)
                    if los:
                        c = c_; antw = {f: a for f, a in antw.items() if f not in los}; benannt = {r: f for r, f in benannt.items() if f not in los}
                        anzahl = {f: n for f, n in anzahl.items() if f not in los}
                    if all(a == "ja" for a in antw.values()):
                        def bleibt(hal, ges_):
                            return summe(kopf, kopf, c, hal, ges_)[0] >= 0 and all(MENSCH[0] and MENSCH[0].beteiligt(f_) or summe(f_, kopf, c, hal, ges_)[0] + hv(f_) >= jag(f_) for f_ in c[1:])
                        (benannt, anzahl, gesetz, halter), bez_, weg_f, dag_ = mitglieder_klaeren(kopf, c, (), benannt, anzahl, gesetz, halter, bleibt)
                        if dag_: antw[dag_[0]] = "nein"; GEGANGEN[0] = {dag_[1]}; break
                        ok = True; break
                    if any(a == "nein" for a in antw.values()) or runde == 2: break
                    # Gegenangebote einarbeiten, solange der Verhandler nicht unter 0 fällt
                    for f in [x for x in c[1:] if antw[x] == "gegen"]:
                        if MENSCH[0] and MENSCH[0].beteiligt(f): z = MENSCH[0].forderung(f, kopf, c, (), benannt, anzahl, gesetz, halter)
                        else: z = zugestehen(kopf, c, f, benannt, anzahl, gesetz, halter)
                        if _DBG_FORM: print("DBG-FORM zugestehen", f, "nichts" if not z else "Angebot geändert", flush=True)
                        if z: benannt, anzahl, gesetz, halter = z
                if ok:
                    h_ = {r: x for r, x in halter.items() if not r.startswith("_")}   # v338 (Abweichung 56) Rotation getrennt
                    erg = ganz({"kopf": kopf, "combo": c, "halter": h_, "gesetz": gesetz, "versuch": nr, "empf": dict(zaehl), "marks": marks, "poker": list(POKER_FORMATION), "rot": halter.get("_rot"), "og": [HAUPT.get(x_, x_) for x_ in ohne_gb(kopf, c, halter)], "bezahlt": bez_, "gekuendigt": weg_f})
                c = orig
            VERSUCHE.append((kopf, tuple(c), "ok" if ok else dict(antw), dict(antw)))   # 326, wirklich verhandelte Optionen (für das Verhindern), dazu die Antworten
            if log:
                print(f"Versuch {nr} {kopf}: {c} -> {'ok' if ok else antw}")
            if not ok and "--nachbessern" not in sys.argv: gescheitert.add(c)
            if not ok: _pause(kopf, fr_, c, antw)
            if ok:
                return erg
    return {"kopf": None, "combo": None, "versuch": nr, "empf": dict(zaehl), "marks": marks}

# ---- Regierungsbildung mit Tolerierern (Test 2026) ----
_MIN = {}
def gesetz_min(kopf, P, T, halter):
    best = None
    base_k = summe(kopf, kopf, P, halter, None, tolq=T)[0]
    for f in list(P[1:]) + list(T):
        if not PRIO[f]: continue
        g = PRIO[f][0]
        if f in T:
            ohne = summe(f, kopf, P + (f,), halter, None, tol=(f,), tolq=[x for x in T if x != f])[0]
            mit = summe(f, kopf, P + (f,), halter, (f, g), tol=(f,), tolq=[x for x in T if x != f])[0]
        else:
            ohne = summe(f, kopf, P, halter, None, tolq=T)[0]; mit = summe(f, kopf, P, halter, (f, g), tolq=T)[0]
        kost = base_k - summe(kopf, kopf, P, halter, (f, g), tolq=T)[0]
        if kost < 20 and (best is None or mit - ohne > best[0]): best = (mit - ohne, (f, g))
    return best[1] if best else None

def s_partner(f, kopf, P, T, halter, gesetz): return summe(f, kopf, P, halter, gesetz, tolq=T)[0]
def s_tol(t, kopf, P, T, halter, gesetz): return summe(t, kopf, P + (t,), halter, gesetz, tol=(t,), tolq=[x for x in T if x != t])[0]

ENTH_TRAEGT = "enthaltung_traegt" not in (_os.environ.get("KT_AUS") or "").split(",")   # FAO 2 neu, von Pascal entschieden am 15. Dezember 2026 (329), Standard, Messschalter KT_AUS=enthaltung_traegt
PRIO_GEGEN = "prio_gegen" in (_os.environ.get("KT_AN") or "").split(",")   # Frage FAX, Vorschlag
PRIO_MITGL = {}
KANDIDAT_JUNIOR = "kandidat_junior" in (_os.environ.get("KT_AN") or "").split(",")   # Frage FAP, Vorschlag
TOL_FRISCH = "tol_frisch" not in (_os.environ.get("KT_AUS") or "").split(",")   # 306 b
def formation_tol(seed, log=False):
    global _MARKS
    memo_leeren()
    rnd = random.Random(seed); POKER_FORMATION.clear()
    if _MARKS is None: _MARKS = sondierung()
    marks = dict(_MARKS)
    if MENSCH[0]: MENSCH[0].marken(marks)
    def alle_ok(m): return all(x[0] for x in m.values())
    plan = {}
    for k in KANDIDAT:
        opts = []
        for c, m in marks.items():
            if c[0] != k or not alle_ok(m): continue
            ch = 1.0
            for f in c[1:]: ch *= 1 - dreieck_cdf(-15 - m[f][1])
            opts.append((m[k][1] * ch, m[k][1], c))
        if opts: plan[k] = max(opts)[2]
    empf = {}
    for f in F:
        if f in KANDIDAT: empf[f] = f; continue
        drin = []
        for k, c in plan.items():
            key = f if f in c else ("~" + f if "~" + f in c else None)
            if key and marks[c][key][0]: drin.append((marks[c][key][1], k))
        if drin: empf[f] = max(drin)[1]; continue
        empf[f] = None
        lag = [k for k in KANDIDAT if LAGER[(f, k)]]
        if len(lag) == 1:
            k = lag[0]; o = [x for x in KANDIDAT if x != k][0]
            abst = {"pragmatisch": 20, "prinzipientreu": 40, "kompromisslos": None}[CH[f]["anteil"]]
            if abst is not None and BW[(f, k)] - BW[(f, o)] >= abst: empf[f] = k
    if MENSCH[0]: MENSCH[0].empfehlungen(empf, plan)
    zaehl = Counter()
    for f, k in empf.items():
        if k: zaehl[k] += SITZE[f]
    ordnung = sorted(KANDIDAT, key=lambda k: -zaehl[k])
    # v338 (Lücke 14) Auftrag automatisch ab 61 Empfehlungen oder mehr als 3 Sitzen Vorsprung, sonst entscheidet der Präsident
    if PRAES[0] is not None and len(ordnung) >= 2 and zaehl[ordnung[0]] < 61 and zaehl[ordnung[0]] - zaehl[ordnung[1]] <= 3:
        erst = PRAES[0](ordnung[:2], dict(zaehl)); ordnung = [erst] + [k for k in ordnung if k != erst]
    ordnung = ordnung[:1] + sorted(ordnung[1:], key=lambda k: -zaehl[k])   # 512 den zweiten Auftrag bekommt, wer nach dem Ersten die meisten Empfehlungen hat
    versuche = [(ordnung[0], 3), (ordnung[1], 2)] + [(k, 1) for k in ordnung[2:3]]   # Phase 3, ein Versuch (dritter Kandidat)
    if NUR[0]: versuche = [(NUR[0], 1)]
    verdeckt = {}; aufgedeckt = set(); versucht = set(); fehl = set(); _GESCH[0] = fehl
    fr_ = _frueher(verdeckt, versuche, zaehl); weg_ = fr_["weg"] if fr_ else {}
    if fr_: versuche, aufgedeckt, versucht, fehl = fr_["versuche"], fr_["aufgedeckt"], fr_["versucht"], fr_["fehl"]; _GESCH[0] = fehl
    nr = sum(weg_.values()); protokoll = []
    def hv(f, kopf):
        if MENSCH[0] and MENSCH[0].beteiligt(f): return 0.0
        if (f, kopf) not in verdeckt:
            # v338 (Lücke 172) in der Nachverhandlung bleibt der verdeckte Wert aus der Regierungsbildung (vom Spiel gesetzt)
            if (f, kopf, CH[f].get("name")) in VERDECKT_FEST: verdeckt[(f, kopf)] = VERDECKT_FEST[(f, kopf, CH[f].get("name"))]
            elif (f, kopf, CH[f].get("name")) in VERDECKT_NEU: verdeckt[(f, kopf)] = VERDECKT_NEU[(f, kopf, CH[f].get("name"))]   # v338 (Lücke 268)
            else: verdeckt[(f, kopf)] = K('VERDECKT', 0.5) * (rnd.uniform(-10, 10) + rnd.uniform(-10, 10))
            VERDECKT_NEU[(f, kopf, CH[f].get("name"))] = verdeckt[(f, kopf)]
        return verdeckt[(f, kopf)]
    gesamt = sum(n for _, n in versuche)
    for kopf, n in versuche:
        for v in range(min(n, weg_.get(kopf, 0)), n):
            nr += 1; LETZTER[0] = nr == gesamt
            mehr = [c for c, m in marks.items() if c[0] == kopf and alle_ok(m) and not teile(c)[1]]
            um_ = _verbraucht(kopf, n)
            if um_ == 2 or not (MENSCH[0] and MENSCH[0].fuehrt(kopf)) and _kappe(kopf, n, versuche): continue
            if um_: fehl.update(mehr)
            if "--minderheit_nach_scheitern" in sys.argv and all(c in fehl for c in mehr):
                if kopf not in _MIN: _MIN[kopf] = minderheit_marks(kopf)
                for c, m in _MIN[kopf].items(): marks.setdefault(c, m)
                if MENSCH[0]: MENSCH[0].marken(marks)
            if MENSCH[0]: MENSCH[0].vor_versuch(nr, kopf, marks, fehl)
            opts = [c for c, m in marks.items() if c[0] == kopf and alle_ok(m) and not (um_ and not teile(c)[1])]
            if _DBG_FORM: print("DBG-TOL Versuch", nr, kopf, "Optionen", len(opts), [o_ for o_ in opts if teile(o_)[1]][:6], flush=True)
            if not opts: protokoll.append((nr, kopf, None, "keine Option")); continue
            if MENSCH[0] and MENSCH[0].fuehrt(kopf):
                r_ = MENSCH[0].verhandeln(kopf, nr, v + 1, n, marks, opts, lambda f_: hv(f_, kopf))
                if r_: r_.update(versuch=nr, empf=dict(zaehl), wer=empf, protokoll=protokoll, plan=plan); return r_
                if "--minderheit_nach_scheitern" in sys.argv and kopf not in _MIN:   # nach einem Fehlschlag kommen die Minderheiten dazu
                    fehl.update(mehr)
                _pause(kopf, fr_, *MENSCH[0].zuletzt)
                continue
            bewertet = []
            for c in opts:
                P, T = teile(c)
                if (kopf, c) not in _ANG:
                    a = standardangebot(kopf, P, mit_gesetz=not T)
                    if T: a["gesetz"] = gesetz_min(kopf, P, T, a["halter"])
                    _ANG[(kopf, c)] = a
                ang = _ANG[(kopf, c)] if T else nachbessern(kopf, P, _ANG[(kopf, c)], verdeckt, aufgedeckt)
                own = summe(kopf, kopf, P, ang["halter"], ang["gesetz"], tolq=T)[0]
                ch = 1.0
                for f in P[1:] + T:
                    s = s_tol(f, kopf, P, T, ang["halter"], ang["gesetz"]) if f in T else s_partner(f, kopf, P, T, ang["halter"], ang["gesetz"])
                    # 311 (Folgeauftrag zu v38, Berichtigung zu 308). FAO 1 gilt in der ganzen Regierungsbildung, auch bei den Optionen mit
                    # Tolerierern. Ein aufgedeckter Partner oder Tolerierer zählt erst ab seiner Ja-Grenze. Schalter wie 308
                    if (f, kopf) in aufgedeckt: ch *= 1.0 if s + verdeckt[(f, kopf)] >= ((5 if CH[f]["typ"] == "Strippenzieher" else 0) if AUFG_JA else -15) else 0.0
                    else: ch *= 1 - dreieck_cdf(-15 - s)
                bewertet.append((max(own, 0.1) * ch, own, c, ang))
            bewertet.sort(key=lambda x: (-x[0], -x[1]))
            if TOL_FRISCH:
                # 306 b (Folgeauftrag zu v37, Punkt 3 c, Berichtigung nach dem Doc wie Lücke 266 in formation, Schalter KT_AUS=tol_frisch).
                # Eine schon versuchte Option mit unverändertem Angebot und eine Option ohne Erfolgschance fallen heraus, der Computer weicht
                # auf die nächste aus, statt den Versuch zu verbrauchen. Vorher verbrauchte jede tote Option einen Versuch, die Minderheiten
                # kamen erst dazu, wenn alle Mehrheitsoptionen gescheitert waren, und die drei Versuche reichten nicht (2015, Block 60)
                def _k(c_, a_): return (c_, tuple(sorted(a_["benannt"].items())), tuple(sorted(a_["anzahl"].items())), a_["gesetz"])
                _fr = []
                for b_ in bewertet:
                    if b_[0] <= 0 or _k(b_[2], b_[3]) in versucht: fehl.add(b_[2])
                    else: _fr.append(b_)
                if not _fr:
                    protokoll.append((nr, kopf, None, "keine frische Option"))
                    if "--minderheit_nach_scheitern" in sys.argv and kopf not in _MIN and all(c_ in fehl for c_ in mehr):
                        _MIN[kopf] = minderheit_marks(kopf)
                        for c_, m_ in _MIN[kopf].items(): marks.setdefault(c_, m_)
                        if MENSCH[0]: MENSCH[0].marken(marks)
                    continue
                bewertet = _fr
            bewertet = empfehler_vor(kopf, bewertet, lambda b: not teile(b[2])[1])
            bewertet = ohne_sprenger(kopf, bewertet, fehl)
            if not bewertet: protokoll.append((nr, kopf, None, "keine Option")); continue
            wert, own, c, ang = bewertet[0]
            P, T = teile(c)
            if wert <= 0: fehl.add(c); protokoll.append((nr, kopf, c, "Wert 0")); continue
            set_reich(P)
            key = (c, tuple(sorted(ang["benannt"].items())), tuple(sorted(ang["anzahl"].items())), ang["gesetz"])
            if key in versucht: fehl.add(c); protokoll.append((nr, kopf, c, "schon versucht")); continue
            versucht.add(key)
            with teilung() as teile_:
                orig = c; c = erweitern(c, teile_); erg = None
                if c != orig:
                    P, T = teile(c); set_reich(P); a = standardangebot(kopf, P, mit_gesetz=not T)
                    if T: a["gesetz"] = gesetz_min(kopf, P, T, a["halter"])
                    ang = a if T else nachbessern(kopf, P, a, verdeckt, aufgedeckt)
                halter, gesetz, anzahl, benannt = ang["halter"], ang["gesetz"], dict(ang["anzahl"]), dict(ang["benannt"])
                ok = False; antw = {}; stimmen = None
                for runde in range(3):
                    antw = {}
                    for f in P[1:]:
                        if MENSCH[0] and MENSCH[0].beteiligt(f): antw[f] = MENSCH[0].antwort(f, kopf, P, T, halter, gesetz, anzahl, runde, nr); continue
                        s = s_partner(f, kopf, P, T, halter, gesetz) + hv(f, kopf); aufgedeckt.add((f, kopf))
                        ja = 5 if CH[f]["typ"] == "Strippenzieher" else 0
                        antw[f] = "ja" if s >= ja else ("gegen" if s >= -15 else "nein")
                    for t in T:
                        if MENSCH[0] and MENSCH[0].beteiligt(t): antw["~" + t] = MENSCH[0].tolerieren(t, kopf, P, T, gesetz, runde, nr); continue
                        s = s_tol(t, kopf, P, T, halter, gesetz) + hv(t, kopf); aufgedeckt.add((t, kopf))
                        antw["~" + t] = "ja" if s >= 0 else ("ent" if (s >= -15 and (RESSORT_ALT or ENTH_TRAEGT)) else "nein")   # V b, eine Enthaltung trägt keine Minderheit mehr (S), Vorbild Lieberman Mai 2019. Vorschlag FAO 2 KT_AN=enthaltung_traegt stellt nur die Enthaltung zurück (Doc vor V b, Regierung steht mit mehr Ja als Nein)
                    if _DBG_FORM: print("DBG-TOL", nr, kopf, c, "Runde", runde, {k_: v_ for k_, v_ in antw.items()}, {f_: round(float((s_tol(f_, kopf, P, T, halter, gesetz) if f_ in T else s_partner(f_, kopf, P, T, halter, gesetz)) + hv(f_, kopf)), 1) for f_ in list(P[1:]) + list(T)}, flush=True)
                    ja_s = sum(SITZE[x] for x in P) + sum(SITZE[t] for t in T if antw["~" + t] == "ja")
                    nein_s = 120 - sum(SITZE[x] for x in P) - sum(SITZE[t] for t in T) + sum(SITZE[t] for t in T if antw["~" + t] == "nein")
                    stimmen = (ja_s, nein_s)
                    # v338 (Lücke 283) Pokern gilt in jeder Verhandlung gleich. In der ersten Runde verlangt ein machtbewusster Partner
                    # (Ämtergewicht ab 1,5), ohne den die Mehrheit nicht steht, ein Zugeständnis. Der Kopf gibt nach, wenn er danach nicht
                    # unter 0 fällt, sonst bleibt die Antwort ja (Ü vereinfacht ohne Erwartungswert der Alternative)
                    if POKER and runde == 0:
                        for f in [x for x in P[1:] if antw[x] == "ja" and not (MENSCH[0] and MENSCH[0].beteiligt(x)) and tg(x, 1) >= 1.5 and ja_s - SITZE[x] <= nein_s]:
                            z = zugestehen(kopf, P, f, benannt, anzahl, gesetz, halter)
                            if z and summe(kopf, kopf, P, z[3], z[2], tolq=T)[0] >= 0:
                                benannt, anzahl, gesetz, halter = z; POKER_FORMATION.append((kopf, f, ()))
                    P, halter, los = abspringer(kopf, P, antw, teile_, halter)
                    if los:
                        c = tuple(x for x in c if x not in los); antw = {f: a for f, a in antw.items() if f not in los}; benannt = {r: f for r, f in benannt.items() if f not in los}
                        anzahl = {f: n for f, n in anzahl.items() if f not in los}; ja_s = sum(SITZE[x] for x in P) + sum(SITZE[x] for x in T if antw["~" + x] == "ja"); stimmen = (ja_s, nein_s)
                    partner_ok = all(antw[f] == "ja" for f in P[1:])
                    if partner_ok and ja_s > nein_s:
                        def bleibt(hal, ges_):
                            return summe(kopf, kopf, P, hal, ges_, tolq=T)[0] >= 0 and all(MENSCH[0] and MENSCH[0].beteiligt(f_) or s_partner(f_, kopf, P, T, hal, ges_) + hv(f_, kopf) >= (5 if CH[f_]["typ"] == "Strippenzieher" else 0) for f_ in P[1:]) \
                                and all(MENSCH[0] and MENSCH[0].beteiligt(t_) or antw["~" + t_] != "ja" or s_tol(t_, kopf, P, T, hal, ges_) + hv(t_, kopf) >= 0 for t_ in T)
                        (benannt, anzahl, gesetz, halter), bez_, weg_f, dag_ = mitglieder_klaeren(kopf, P, T, benannt, anzahl, gesetz, halter, bleibt)
                        if dag_: antw[dag_[0]] = "nein"; GEGANGEN[0] = {dag_[1]}; break
                        ok = True; break
                    if any(antw[f] == "nein" for f in P[1:]) or runde == 2: break
                    geaendert = False
                    for f in [x for x in P[1:] if antw[x] == "gegen"]:
                        if MENSCH[0] and MENSCH[0].beteiligt(f): z = MENSCH[0].forderung(f, kopf, P, T, benannt, anzahl, gesetz, halter); geaendert = True   # 450 nach einem Nein liegt das alte Angebot noch einmal vor ihm (Doc Pokern, Zeile Spieler)
                        else: z = zugestehen(kopf, P, f, benannt, anzahl, gesetz, halter)
                        if z: benannt, anzahl, gesetz, halter = z; geaendert = True
                    if partner_ok and ja_s <= nein_s and (gesetz is None or gesetz[0] not in T):   # 195 der Tolerierer bekommt es, wenn er sonst nicht ja sagt und die Partner auch ohne es bleiben
                        for t in sorted([x for x in T if antw["~" + x] != "ja"], key=lambda x: -SITZE[x]):
                            mensch_ = MENSCH[0] and MENSCH[0].beteiligt(t); gs_ = [MENSCH[0].__dict__.get("tol_ford", {}).pop(t, None)] if mensch_ else PRIO[t]
                            g_ = next((g for g in gs_ if g and summe(kopf, kopf, P, halter, (t, g), tolq=T)[0] >= 0 and (mensch_ or s_tol(t, kopf, P, T, halter, (t, g)) + hv(t, kopf) >= 0)
                                       and all(MENSCH[0] and MENSCH[0].beteiligt(f) or s_partner(f, kopf, P, T, halter, (t, g)) + hv(f, kopf) >= (5 if CH[f]["typ"] == "Strippenzieher" else 0) for f in P[1:])), None)
                            if g_: gesetz = (t, g_); geaendert = True; break
                            if mensch_ and gs_[0]: geaendert = True   # nach einem Nein liegt das alte Angebot noch einmal vor ihm
                    if not geaendert: break
                if ok:
                    erg = ganz({"kopf": kopf, "combo": c, "halter": {r: x for r, x in halter.items() if not r.startswith("_")}, "rot": halter.get("_rot"), "og": [HAUPT.get(x_, x_) for x_ in ohne_gb(kopf, c, halter)], "gesetz": gesetz, "versuch": nr, "empf": dict(zaehl), "wer": empf,
                                "stimmen": stimmen, "protokoll": protokoll, "plan": plan, "poker": list(POKER_FORMATION), "bezahlt": bez_, "gekuendigt": weg_f})
                c = orig
            protokoll.append((nr, kopf, c, "ok" if ok else dict(antw), stimmen))
            VERSUCHE.append((kopf, tuple(c), "ok" if ok else dict(antw), dict(antw)))   # 326, dazu die Antworten
            if log: print(f"Versuch {nr} {kopf}: {c} -> {'ok' if ok else antw} Stimmen {stimmen}")
            if not ok: fehl.add(c); _pause(kopf, fr_, c, antw)
            if ok:
                return erg
    return {"kopf": None, "combo": None, "versuch": nr, "empf": dict(zaehl), "wer": empf, "protokoll": protokoll, "plan": plan}

def lauf_tol(N):
    r0 = formation_tol(0, log=True)
    print("Empfehlungen", r0["empf"], r0["wer"])
    print("Erste Wahl", r0["plan"])
    erg = Counter(); ress = defaultdict(Counter); ges = Counter(); vers = Counter(); st = Counter()
    for i in range(N):
        r = formation_tol(i)
        key = "+".join(r["combo"]) if r["combo"] else "Neuwahl"
        erg[key] += 1; vers[r["versuch"]] += 1
        if r["combo"]:
            ges[str(r["gesetz"])] += 1; st[str(r["stimmen"])] += 1
            for rr, h in r["halter"].items(): ress[rr][h] += 1
    print("Ergebnisse", erg.most_common(10))
    print("Versuche", sorted(vers.items()))
    print("Stimmen", st.most_common(5))
    print("Koalitionsgesetz", ges.most_common(5))
    for rr in RESSORTS: print(f"  {rr:32}", ress[rr].most_common(3))

if __name__ == "__main__" and "--toleranz" in sys.argv:
    lauf_tol(int(sys.argv[1]) if len(sys.argv) > 1 else 1000); sys.exit()
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    r0 = formation(0, log=True)
    erg = Counter(); ress = defaultdict(Counter); ges = Counter(); vers = Counter()
    for i in range(N):
        r = formation(i)
        key = "+".join(r["combo"]) if r["combo"] else "Neuwahl"
        erg[key] += 1; vers[r["versuch"]] += 1
        if r["combo"]:
            ges[str(r["gesetz"])] += 1
            for rr, h in r["halter"].items(): ress[rr][h] += 1
    print("Empfehlungen", r0["empf"], WER[0])
    if POKER: print("Pokern", PSTAT)
    print("Ergebnisse", erg.most_common(8))
    print("Versuche", sorted(vers.items()))
    print("Koalitionsgesetz", ges.most_common(5))
    for rr in RESSORTS: print(f"  {rr:32}", ress[rr].most_common(3))

