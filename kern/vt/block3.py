"""Test Block 3, Ereignis Listen vor der Wahl 2015 (gemeinsame Listen, Verzicht, Stimmteilungsabkommen).
Nur Mechanik, alle Werte (S). Spielt keinen Spielcode ab."""
import os as _os; _DATEN = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), "daten")
import os as _os_fad; OHNE_BW60 = "bw60_alt" not in (_os_fad.environ.get("KT_AN") or "").split(",")   # 301 (FAD) Linie −60 weg, KT_AN=bw60_alt stellt sie her
import sys, random, math, json, itertools
from collections import Counter, defaultdict
from abgeleitet import D, POS, ST, TYP, ZIEL, REL, MIL, WZ, w, achsabstand
from rob import K

# Stimmen 2015 je Partei in Prozent, aus den Sitzen im Doc (Sitze / 120 * 95,4), Otzma mit Yachad 2,97
SITZE15 = {"Likud": 30, "Awoda": 19, "Hatnua": 5, "Hadash": 5, "Ra'am": 3, "Balad": 3, "Ta'al": 2, "Yesh Atid": 11,
           "Kulanu": 10, "Jüdisches Heim": 6, "Tkuma": 2, "Shas": 7, "Yisrael Beiteinu": 6, "UTJ": 6, "Meretz": 5}
V = {p: s / 120 * 95.4 for p, s in SITZE15.items()}; V["Otzma"] = 1.76; V["Yachad"] = 1.21   # Otzma LeYisrael 2013, Rest von 2,97
if "--wahl" not in sys.argv:
    # Umfragen vor der Listenbildung (Dezember 2014 und Januar 2015), Sitze mal 0,8 als Prozent, Hatnua und Otzma knapp unter der Hürde
    # Dezember 2014, die Woche der Listenbildung (Ereignis 16 Wochen vor der Wahl). Awoda 17 und Hatnua unter der Hürde aus der Frage
    # nach getrennten Listen, Shas, UTJ und arabische Listen aus der Umfrage von Israel Radio, Paare halbiert.
    # Jüdisches Heim (18) geteilt nach dem Wähleranteil aus dem Doc (kern/waehler.py WAEHLER_ANTEIL, Jüdisches Heim 2,87 und Tkuma 2,65,
    # Entscheidung vom 4. Dezember 2026), also 9,36 und 8,64. Vorher nach den Sitzen der Liste 6 zu 2 (13,5 und 4,5), das war der
    # Listenschlüssel und nicht die Stärke bei den Wählern (Entscheidung vom 6. Dezember 2026)
    _JH = float(_os.environ.get("KT_TKUMA_ALT", "0")) and (13.5, 4.5) or ((round(18 * 2.87 / 5.52, 2), round(18 * 2.65 / 5.52, 2)) if _os.environ.get("KT_TKUMA_62") else (round(4.05 / 0.8, 2), round(3.33 / 0.8, 2)))
    # Folgeauftrag 2 zu v29, Punkt 3a. Entschieden ist 62 (Umfrage Dezember 2014 mal Wähleranteil). Gemessen v282, damit wird die feste
    # Prüfung test_listen_2015 rot (Tkuma tritt in 60 von 300 Fällen ohne das Jüdische Heim an). Feste Prüfungen werden nicht gelockert,
    # deshalb bleibt bis zur Antwort von Pascal 69 im Standard, 62 mit KT_TKUMA_62=1 (Frage EQ im Bericht v30)
    # Gegenvorschlag aus doc_aenderungen 62 (Entscheidung offen). Stärke, die das Spiel beim Start selbst für jede der beiden allein
    # ausrechnet (Umfrage des Spiels, mit dem Wähleranteil des Docs, Jüdisches Heim 4,05 und Tkuma 3,33 %), statt der Umfrage vom
    # Dezember 2014 (18 Sitze) mal Wähleranteil. KT_TKUMA_UMFRAGE=1 rechnet mit dieser, KT_TKUMA_ALT=1 mit 6 zu 2
    VOR = {"Likud": 21, "Awoda": 17, "Jüdisches Heim": _JH[0], "Tkuma": _JH[1], "Yisrael Beiteinu": 9, "Yesh Atid": 12, "Kulanu": 10,
           "Meretz": 7, "Shas": 8, "UTJ": 7, "Hadash": 4, "Ta'al": 2, "Balad": 2.5, "Ra'am": 2.5}
    V = {p: s * 0.8 for p, s in VOR.items()}; V["Hatnua"] = 2.9; V["Otzma"] = 1.7; V["Yachad"] = 1.2
P = list(V)
WZK = {"Likud": "Likud", "Awoda": "Zionistische Union", "Hatnua": "Zionistische Union", "Hadash": "Vereinte Liste",
       "Ra'am": "Vereinte Liste", "Balad": "Vereinte Liste", "Ta'al": "Vereinte Liste", "Yesh Atid": "Yesh Atid",
       "Kulanu": "Kulanu", "Jüdisches Heim": "Jüdisches Heim", "Tkuma": "Jüdisches Heim", "Shas": "Shas",
       "Yisrael Beiteinu": "Yisrael Beiteinu", "UTJ": "UTJ", "Meretz": "Meretz", "Otzma": "Yachad", "Yachad": "Yachad"}
CH = dict(D["CHEFS"])
CH["Jüdisches Heim"] = dict(CH["Jüdisches Heim"], anteil="pragmatisch")   # Startdaten v180
CH["Yesh Atid"] = dict(CH["Yesh Atid"], typ="Überzeugter")   # Startdaten im Doc (wie vtest --typen_neu)
TYPGEW = {"Loyalist": (1, 1, 1), "Karrierist": (0.5, 2, 1), "Egoist": (0.5, 1.5, 1.5), "Überzeugter": (2, 0.5, 0.5),
          "Volkstribun": (1, 0.5, 2), "Strippenzieher": (1, 1.5, 1)}
def tg(p, i): return TYPGEW[CH[p]["typ"]][i]
# 253 (Folgeauftrag zu v31, Punkt A, von Pascal entschieden). Die Spitze einer gemeinsamen Liste hat denselben Wert wie bei Gründung,
# Wechsel und Abspaltung nach 248 a. 20 mal Ämtergewicht (Egoist dreifach) mal min(1, erwartete Ämter), weiter mal Hürdenchance, für
# Verlust und Gewinn gleich. Erwartete Ämter wie in 248 a, Sitze allein an 61 mal 10 Ressorts mal Chance zu regieren (vom Spiel beim
# Ereignis Listen gesetzt, kern/politiker.py _chance_reg). Ohne Spiel (eigene Prüfungen von Block 3) zählt die Chance 1. Die Rotationen
# (Spitze der Liste und Amt des MP) rechnen wie im Doc. Schalter KT_AUS=spitze_aemter (im Standard ab v321)
SPITZE_AEMTER = "spitze_aemter" not in (__import__("os").environ.get("KT_AUS") or "").split(",")   # 253 im Standard ab v321
CHANCE_REG = {}
_AEMTERGEWICHT = {"Karrierist": 1.5, "Egoist": 1.5, "Strippenzieher": 1.5}   # wie kern/politiker.py AEMTERGEWICHT
AEMTER_DOC = "aemter_doc" not in (__import__("os").environ.get("KT_AUS") or "").split(",")   # 255, Schalter KT_AUS=aemter_doc
def spitze_w(x):
    """Wert der Spitze für x ohne die Hürdenchance."""
    if KOMMUNAL is not None: return 20 * (3 if CH[x]["typ"] == "Egoist" else tg(x, 1)) * bchance((x,), x)
    if not SPITZE_AEMTER: return K('SPITZE', 20) * (3 if CH[x]["typ"] == "Egoist" else tg(x, 1))
    al_ = sitze([[y] for y in P])[0].get((x,), 0.0)
    a_ = al_ / 61 * _Ab.n_ressorts() * CHANCE_REG.get(x, 1.0)   # Punkt D, Zahl der Ressorts statt fest 10
    # Ämtergewicht nach der Tabelle Was die Typen tun (TYPGEW, Spalte Ämter), beim Egoisten zählt der Parteivorsitz ×3 statt ×1,5
    # (Berichtigung v320, vorher ×1,5 mal 3 und 1,0 für Überzeugte und Volkstribune, Widerspruch zum Doc, siehe 255)
    if AEMTER_DOC: return 20 * (3 if CH[x]["typ"] == "Egoist" else tg(x, 1)) * min(1.0, max(0.0, a_))
    return 20 * _AEMTERGEWICHT.get(CH[x]["typ"], 1.0) * (3 if CH[x]["typ"] == "Egoist" else 1) * min(1.0, max(0.0, a_))
NUR_KOSTEN = "--alt" not in sys.argv
RANG_VOLL = "--rangkosten" not in sys.argv   # Nähe entscheidet, mit wem, aber nicht, ob (Vorschlag)   # Nähe macht nur billiger, ein Plus gibt es dort nicht (Vorschlag)
SD = K('SD', 0.8)            # nur noch für alte Aufrufe, gerechnet wird mit sd(v)
BEFRAGTE = 1000              # eigene Umfrage beim Ereignis Listen (kern/listenereignis.py)
BEWEGUNG = K('BEWEGUNG', 1.3)   # Bewegung von der Umfrage beim Ereignis Listen bis zum Ergebnis samt Wahltag, in Punkten (S, aus der
                                # Messung v86 abgeleitet, zusammen etwa 1,6 Punkte bei Parteien von 3,25 bis 6,5 %)
BEWEG_P = {}   # Bewegung je Partei aus der Streuung ihrer öffentlichen Umfragen der letzten 2 Jahre (kern/listenereignis.py)
def sd(v, p=None):
    """Unsicherheit der Partei über ihr Ergebnis (Entscheidung vom 5. Dezember 2026). Zwei Teile, der Messfehler der eigenen Umfrage
    nach der Zahl der Befragten (wie fehler in kern/umfragen.py, 1,4 mal Stichprobenfehler) und die Bewegung bis zur Wahl,
    zusammen als Wurzel aus der Summe der Quadrate."""
    a = min(0.99, max(0.0005, v / 100))
    return math.hypot(140 * math.sqrt(a * (1 - a) / BEFRAGTE), BEWEG_P.get(p, BEWEGUNG))
HUERDE = 3.25
ALPHA = K('ALPHA', 0.05); MOBIL = K('MOBIL', 0.03)

import abgeleitet as _Ab
_LWC = {}
def lagerwert(p, q):
    a, b = WZ[WZK[p]], WZ[WZK[q]]
    # Laufzeit: je Paar der Wählermischungen und Stand von REL einmal gerechnet. Die Mischungen werden im Spiel immer als neues
    # Wörterbuch gesetzt, der Speicher hält sie fest und vergleicht sie mit is (gleiches Ergebnis)
    k_ = (WZK[p], WZK[q]); e_ = _LWC.get(k_)
    if e_ is not None and e_[0] is a and e_[1] is b and e_[2] == _Ab.REL_GEN[0]: return e_[3]
    v_ = sum(a[m] * b[n] * REL[m][n] for m in MIL for n in MIL)
    if len(_LWC) > 4000: _LWC.clear()
    _LWC[k_] = (a, b, _Ab.REL_GEN[0], v_)
    return v_
def bw(p, q):
    if p == q: return 100
    d, k = achsabstand(p, q)
    fk = 2 / 3 if TYP[p] == 'Klientel' else 1.0   # v338 (Lücke 123) Doc Gedächtnis und Startwerte, Achsen aus Sicht der Klientelpartei zu 2/3
    return max(-100, min(_Ab.deckel(p, q), 100 - fk * (100 * d + (30 if k else 0)) + K('LAGERBW', 20) * lagerwert(p, q)))
BW = {(p, q): bw(p, q) for p in P for q in P}
LAGER = {(p, q): lagerwert(p, q) >= K('LAGERGRENZE', 0) for p in P for q in P}
def groll(p, q): return D["GROLL"].get(f"{CH[p]['name']}|{CH[q]['name']}", 0.0)
def pfall(v, p=None): return 0.5 * (1 + math.erf((HUERDE - v) / (sd(v, p) * math.sqrt(2))))
WIRK_SD = K('WIRK_SD', 1.6)
def pfall_w(v): return 0.5 * (1 + math.erf((HUERDE - v) / (WIRK_SD * math.sqrt(2))))   # Wähler, Wirksamkeit wie in kern/waehler.py WIRK_SD

def abneigung(p, andere):
    """Anteil der Wähler von p, die die Milieus der anderen nicht mögen (wie Ärger der Wähler, als Anteil)."""
    zs = WZ[WZK[p]]; s = 0.0
    tot = sum(V[q] for q in andere)
    for m in MIL:
        r = sum(V[q] / tot * sum(WZ[WZK[q]][n] * REL[m][n] for n in MIL) for q in andere)
        if r < 0: s += zs[m] * (-r) * ALPHA
        if SACHE:   # wie der Ärger der Wähler in Block 1, Partner außerhalb der Spanne des Milieus
            for q in andere:
                pq = POS[q]
                sach = sum(lvl * min(1.0, max(lo - pq[a], pq[a] - hi, 0) / 50) for a, (lo, hi, lvl) in SPAN[m].items() if lvl)
                s += zs[m] * V[q] / tot * sach * ALPHA
    return s
SPAN = json.load(open(_DATEN + "/spannen.json", encoding="utf-8"))
if "russ_gewichte" in (_os.environ.get("KT_AUS") or "").split(","): SPAN["Russischsprachige"]["R"][2] = 1.0; SPAN["Russischsprachige"]["N"][2] = 0.0   # 214, alte Stufen
SACHE = "--ohnesache" not in sys.argv

VERDRUSS_WIRK = 0.27   # (Ü) Anteil der Beteiligung über der Untergrenze im Mittel der Milieus, (b0 − Untergrenze) / b0

import os as _osv
VERDRUSS_ALT = "verdruss_bruch" in (_osv.environ.get("KT_AUS") or "").split(",")
_VEREIN = float(_osv.environ.get("KT_VEREINIGUNG", "15"))   # Doc Verdruss, Zeile Vereinigung, Messwert (Bericht v31, Schritt C)
def _verdruss_faktor(L):
    """v338 (Lücke 273, Doc Verdruss) statt eines pauschalen Lagerbonus wirkt die Verdrussregel auf die Beteiligung. Vereinigung von
    Parteien, die zuletzt getrennt antraten, −15 Verdruss, Zerfall einer alten gemeinsamen Liste +30 (Ü als Faktor auf die Stimmen)."""
    f = 1.0; Ls = set(L)
    alt = [set(a) for a in ALT_LISTEN if len(a) > 1]
    if len(L) > 1 and not any(Ls <= a for a in alt): f *= 1 + _VEREIN / 100 * VERDRUSS_WIRK
    # Entscheidung K (Folgeauftrag zu v12). Verdruss über den Zerfall nur, wenn danach beide Teile antreten. Wer bricht, rechnet mit der
    # Entscheidung des Partners an der Hürde, ab 80 % Chance zu scheitern tritt der nicht allein an (dieselbe Schwelle wie beim Verzicht
    # in kern/buendnis.py). Vorbild Vereinte Liste 2019, Gegenprobe Union 2019. Schalter KT_AUS=verdruss_bruch
    def _tritt_an(q):
        try: return pfall(V[q], q) < 0.80
        except Exception: return True
    if any((Ls & a) and not (a <= Ls) and (VERDRUSS_ALT or any(_tritt_an(q) for q in a - Ls if q in V)) for a in alt): f *= 1 - 0.30 * VERDRUSS_WIRK
    return f

def ausschluss(p, andere):
    """Anteil der Wähler von p, für die eine gemeinsame Liste mit den anderen aus der Vorauswahl fällt (Doc, Vom Wähler zur Partei:
    die Vorauswahl gilt gegen jede Partei auf der Liste). Prinzipientreue und Kompromisslose eines Milieus fallen weg, wenn das
    Verhältnis ihres Milieus zu den Zielmilieus eines Partners im Mittel unter 0 liegt, die Pragmatischen ab −2. Wer einer
    geistigen Führung folgt, bleibt bei seiner Partei mit Rat. So rechnen die Parteien mit dem, was das Wählermodell danach tut."""
    try:
        import kern.waehler as _W, kern.modell as _MM
        ant = _W.M.D["anteile"]; rat = _MM.RAT
    except Exception: return 0.0
    zs = WZ.get(WZK.get(p, p)) or {}; out = 0.0
    for m in MIL:
        if not zs.get(m): continue
        r = min((sum((2 if z == m else REL[m].get(z, 0)) for z in ZIEL.get(q) or [m]) / max(1, len(ZIEL.get(q) or [m]))) for q in andere)
        a = ant.get(m, {}); tot = sum(a.get(k, 0) for k in ("prag", "prinz", "kompr")) or 1.0
        weg = 0.0
        if r < 0 and not (m == "Ultraorthodoxe" and p in rat): weg += (a.get("prinz", 0) + a.get("kompr", 0)) / tot
        if r <= -1.99: weg += a.get("prag", 0) / tot
        out += zs[m] * weg
    return min(1.0, out / (sum(zs.values()) or 1.0))

# 213 (Entscheidung von Pascal vom 8. Dezember 2026, 22:39 Uhr, Punkt 1 c, gleichziehen wie bei CX und DE). Die Parteien rechnen die
# Stimmen einer gemeinsamen Liste mit dem Wählermodell selbst, also so, wie die Wähler die ganze Liste danach prüfen. Gemessen
# (uebergabe/diag/liste_vorauswahl.py, Läufe 3 und 6). Die Vorauswahl gegen jede Partei der Liste rechneten die Parteien schon mit
# (UTJ mit Jüdischem Heim, Schätzung 0,53 bis 0,59 der getrennten Stimmen, Modell 0,63 bis 0,65). Die Stimmen gewöhnlicher Listen
# schätzten sie aber 5 bis 20 % zu hoch (Likud mit Kulanu Schätzung 1,02, Modell 0,81 bis 0,87, Arbeitspartei mit Hatnua 0,95 gegen
# 0,85, Gantz mit Yesh Atid 1,03 gegen 0,94 bis 0,96). MODELL_FAKTOR setzt kern/listenereignis.py, er gibt für eine Liste das
# Verhältnis ihrer Stimmen im Wählermodell zur Summe der Partner getrennt. Wie sich der Verlust auf die Partner verteilt, folgt
# weiter Abneigung und Ausschluss. Der Verdruss kommt wie bisher dazu. Schalter KT_AUS=liste_modell
MODELL_FAKTOR = None; _MF = {}
_LISTE_MODELL = "liste_modell" not in (_os.environ.get("KT_AUS") or "").split(",")   # 213 im Standard (Entscheidung DM), aus nur mit KT_AUS=liste_modell
_LISTE_EIGEN = "liste_eigen" in (_os.environ.get("KT_AN") or "").split(","); EIGEN = {}   # Frage DO, Wert der Eigenständigkeit je Partei (setzt kern/listenereignis.py)
# Vorschlag zu Punkt B a (Bericht v32, Entscheidung offen, KT_AN=verdruss_einfach). Seit 226 rechnet das Spiel den Verdruss einer
# Aufstellung im Wählermodell (kern/listenereignis.py _beteiligung_wie, auch in der Umfrage aller Parteien getrennt). Der alte Faktor
# auf die Stimmen (Lücke 273) kommt hier noch einmal oben drauf, der Verdruss zählt doppelt. Mit dem Schalter nur noch einmal, im Modell
_VERDRUSS_EINFACH = "verdruss_einfach" not in (_osv.environ.get("KT_AUS") or "").split(",")   # 258 im Standard (FA, von Pascal entschieden)
def _vf(L):
    if KOMMUNAL is not None: return 1.0
    if _VERDRUSS_EINFACH and _LISTE_MODELL and MODELL_FAKTOR is not None: return 1.0
    return _verdruss_faktor(L)
def listenstimmen(L):
    if len(L) == 1: v = V[L[0]] * _vf(L); return v, {L[0]: v}
    eig = {p: V[p] * (1 - K('LISTE_AERGER', 2) * abneigung(p, [q for q in L if q != p])) * (1 - ausschluss(p, [q for q in L if q != p])) for p in L}   # auf einer Liste doppelt (S)
    if _LISTE_MODELL and MODELL_FAKTOR is not None:
        k_ = tuple(sorted(L))
        if k_ not in _MF:
            try: _MF[k_] = MODELL_FAKTOR(k_)
            except Exception: _MF[k_] = None
        r_ = _MF[k_]; se = sum(eig.values())
        if r_ is not None and se > 0:
            f_ = r_ * sum(V[p] for p in L) / se
            eig = {p: e * f_ for p, e in eig.items()}
    ges = sum(eig.values()) * _vf(L)
    return ges, eig

# 240 Das Ereignis Listen liegt jetzt 7 Wochen vor der Wahl, im Wahlkampf (Stichtag 14 Wochen). Die Umfrage zeigt den Bonus für das Amt
# dann schon voll (AMT_AKTIV im Wahlkampf 1), es bleibt nichts hochzurechnen. Vorher 16 Wochen, vor dem Stichtag, zur Hälfte (AMT_ZWISCHEN)
AMT_REST = K('AMT_REST', 0.5 if "listen_7" in (_os.environ.get("KT_AUS") or "").split(",") else 0.0)   # Rest des Bonus für das Amt, der hochgerechnet wird
TAU_S = K('TAU_S', 1.8)   # (S) mittlere Streuung der Wähler (pragmatisch 1, prinzipientreu 2,5, kompromisslos 3)
STRATEGISCH = "--ohnestrategie" not in sys.argv

def strategisch(st):
    """Die Parteien schätzen die Wahl mit derselben Regel wie die Wähler (Doc Wahl des Regierungschefs und Wirksamkeit). Verhandelt
    wird 16 Wochen vor der Wahl mit aufrichtigen Umfragen, strategisch gewählt wird erst danach. Jede Liste über der Hürde hat eine
    Chance auf das Amt, Stimmen zum Quadrat durch die Summe der Quadrate, ihr Nutzen steigt um 1,18 mal Chance mal Knappheit.
    An der Hürde sinkt er um 0,4 mal die Chance zu scheitern. Umgerechnet über die mittlere Streuung, die Stimmen bleiben im Lager
    (Lager der beiden stärksten Listen), Listen in keinem der beiden Lager gewinnen nichts dazu."""
    if not STRATEGISCH or len(st) < 2: return dict(st)
    drin = {L: v for L, v in st.items() if v >= HUERDE}
    if len(drin) < 2: return dict(st)
    top = sorted(drin, key=lambda L: -drin[L])[:2]
    q = sum(v * v for v in drin.values()) or 1.0
    a = drin[top[0]] ** 2 / (drin[top[0]] ** 2 + drin[top[1]] ** 2)
    knapp = 4 * a * (1 - a)
    if _SCHAETZ_LAGER: return _strategisch_lager(st, drin, top)
    kopf = {L: max(L, key=lambda x: V[x]) for L in st}
    def lager(L):
        if L in top: return top.index(L)
        in0, in1 = LAGER[(kopf[L], kopf[top[0]])], LAGER[(kopf[L], kopf[top[1]])]
        if in0 and in1: return 0 if BW[(kopf[L], kopf[top[0]])] >= BW[(kopf[L], kopf[top[1]])] else 1
        return 0 if in0 else (1 if in1 else None)
    lg = {L: lager(L) for L in st}
    roh = {L: v * math.exp(((AMT_REST * 1.18 * knapp * (v * v / q) if L in drin and lg[L] is not None else 0.0) - 0.4 * pfall_w(v)) / TAU_S) for L, v in st.items()}
    out = dict(roh)
    for g in (0, 1):
        alt = sum(st[L] for L in st if lg[L] == g); neu = sum(roh[L] for L in st if lg[L] == g)
        if neu > 0:
            for L in st:
                if lg[L] == g: out[L] = roh[L] * alt / neu
    return out

# 195 (CX, Entscheidung von Pascal vom 8. Dezember 2026, 16:07 Uhr). Die Parteien schätzen die Wahl mit derselben Regel wie die
# Wähler (25), auch mit der Koordination im Lager (176). Chance Stimmen hoch 3 durch die Summe im Lager, Knappheit aus den Summen
# der beiden Lager. Vorher Quadrat über alle Listen. Schalter KT_AUS=schaetzung_lager
_SCHAETZ_LAGER = "schaetzung_lager" not in (_os.environ.get("KT_AUS") or "").split(",")
_KOORD = float(_os.environ.get("KT_AMT_KOORD", "3"))
_SCHAETZ_ALTBONUS = "schaetzung_altbonus" not in (_os.environ.get("KT_AUS") or "").split(",")   # DE, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr, jetzt Standard
_LAGER_POL = "lager_listen" not in (_os.environ.get("KT_AUS") or "").split(",")   # 204, Lager beim Ereignis Listen politisch
def _strategisch_lager(st, drin, top):
    kopf = {L: max(L, key=lambda x: V[x]) for L in st}
    def lager(L):
        if _LAGER_POL: return pol_lager(kopf[L])   # 204, dieselbe Einteilung wie bei den Wählern (198)
        if L in top: return top.index(L)
        in0, in1 = LAGER[(kopf[L], kopf[top[0]])], LAGER[(kopf[L], kopf[top[1]])]
        if in0 and in1: return 0 if BW[(kopf[L], kopf[top[0]])] >= BW[(kopf[L], kopf[top[1]])] else 1
        return 0 if in0 else (1 if in1 else None)
    lg = {L: lager(L) for L in st}
    sk = [sum(v ** _KOORD for L, v in drin.items() if lg[L] == g) or 1.0 for g in (0, 1)]
    ss = [sum(v for L, v in drin.items() if lg[L] == g) for g in (0, 1)]
    a = ss[0] ** 2 / ((ss[0] ** 2 + ss[1] ** 2) or 1.0); knapp = 4 * a * (1 - a)
    if _SCHAETZ_ALTBONUS:
        # 208 (DE, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr, Schalter KT_AUS=schaetzung_altbonus). Beim Ereignis Listen
        # rechnen die Parteien mit dem heutigen Feld einschließlich neuer Parteien, wie bei CX. Die Stärken beim Ereignis Listen
        # enthalten den halben Bonus für das Amt schon, aber verteilt nach den Chancen, mit denen die Wähler gerade rechnen (aus den
        # letzten Umfragen). Führt inzwischen eine andere Liste das Lager (Gantz zwei Wochen nach der Gründung statt Yesh Atid), zieht
        # die Schätzung den alten halben Bonus je Partei ab und rechnet den vollen nach den neuen Chancen dazu. Sind alte und neue
        # Chancen gleich, ist es die bisherige Rechnung
        Wm = sys.modules.get("kern.waehler"); alt_c = {}; kn_alt = 0.0
        if Wm is not None and Wm.AMT_KAND:
            kn_alt = float(Wm.AMT_KNAPP[0]); kopf_c = dict(Wm.AMT_KAND)
            for Ln, ps in (getattr(Wm, "AMT_LISTEN", None) or {}).items():
                c_ = kopf_c.get(ps[0], 0.0) if ps else 0.0
                for q in ps: alt_c[q] = c_
        def alt_faktor(L):
            ges, eig = listenstimmen(list(L)); tot = sum(eig.values()) or 1.0
            return sum(e * math.exp(-(1 - AMT_REST) * 1.18 * kn_alt * alt_c.get(q, 0.0) / TAU_S) for q, e in eig.items()) / tot
        roh = {L: v * alt_faktor(L) * math.exp(((1.18 * knapp * (v ** _KOORD / sk[lg[L]]) if L in drin and lg[L] is not None else 0.0) - 0.4 * pfall_w(v)) / TAU_S) for L, v in st.items()}
    else:
        roh = {L: v * math.exp(((AMT_REST * 1.18 * knapp * (v ** _KOORD / sk[lg[L]]) if L in drin and lg[L] is not None else 0.0) - 0.4 * pfall_w(v)) / TAU_S) for L, v in st.items()}
    out = dict(roh)
    for g in (0, 1):
        alt = sum(st[L] for L in st if lg[L] == g); neu = sum(roh[L] for L in st if lg[L] == g)
        if neu > 0:
            for L in st:
                if lg[L] == g: out[L] = roh[L] * alt / neu
    return out

def _dhondt(st, n=120):
    import heapq
    alloc = {k: 0 for k in st}; h = [(-v, k) for k, v in st.items() if v > 0]; heapq.heapify(h)
    for _ in range(n if h else 0):
        q, k = heapq.heappop(h); alloc[k] += 1; heapq.heappush(h, (-st[k] / (alloc[k] + 1), k))
    return alloc

# Laufzeit (Bericht v30, Schritt 3). Zwischenspeicher für sitze, Schlüssel sind die Listen in ihrer Reihenfolge und alles, woraus
# listenstimmen und strategisch rechnen (Stimmen der Parteien, alte Listen, Verdruss, Wählermodell an oder aus, Faktoren des Modells).
# Gleiche Eingabe, gleiches Ergebnis. Schalter KT_AUS=sitze_speicher
_SITZE_SP = {}; _SITZE_Z = [0, 0]
import atexit as _ae
if _os.environ.get("KT_DBG_SITZE"): _ae.register(lambda: print("DBG-SITZE neu", _SITZE_Z[0], "gespeichert", _SITZE_Z[1], flush=True))
_SITZE_AN = "sitze_speicher" not in (_os.environ.get("KT_AUS") or "").split(",")
def sitze(listen):
    if not _SITZE_AN: return _sitze(listen)
    key = (tuple(tuple(L) for L in listen), _LISTE_MODELL, tuple(sorted(V.items())), tuple(tuple(a) for a in ALT_LISTEN),
           VERDRUSS_WIRK, INH_FAKTOR)
    r = _SITZE_SP.get(key)
    _SITZE_Z[0 if r is None else 1] += 1
    if r is None:
        if len(_SITZE_SP) > 4000: _SITZE_SP.clear()
        r = _SITZE_SP[key] = _sitze(listen)
    return dict(r[0]), dict(r[1])
def _sitze(listen):
    """Erwartete Sitze je Liste. v338 (Lücke 273) Listen über der Hürde nach Bader-Ofer (d'Hondt, Restsitze), darunter anteilig,
    jeweils mal der Chance, die Hürde zu schaffen."""
    st = strategisch({tuple(L): listenstimmen(L)[0] for L in listen})
    ok = sum(v for v in st.values() if v >= HUERDE) or 1.0
    bo = _dhondt({L: v for L, v in st.items() if v >= HUERDE})
    return {L: (bo[L] if L in bo else 120 * v / ok) * (1 - pfall(v)) for L, v in st.items()}, st

_DBG_T = []
# 256 (Bericht v32, Punkt B, Berichtigung, Widerspruch zwischen Doc und Code). Die Rückfallposition einer alten Liste (Teilliste, 42) wurde mit der vollen
# Summe gerechnet, die alte Liste selbst nur mit den Kosten (Doc, Nähe macht billiger, aber nicht lohnend). Die Teilliste bekam so Lager +10,
# Beziehungswert und Inhalte als Plus, die alte Liste nicht. KT_TEIL_MASS=kosten rechnet beides nur mit den Kosten, =voll beides voll
TEIL_MASS = _os.environ.get("KT_TEIL_MASS", "kosten")   # 256 im Standard (Berichtigung), alte Rechnung mit KT_TEIL_MASS=alt
_DBG_LISTE = set(filter(None, (_os.environ.get("KT_DBG_LISTE") or "").split(",")))
# Folgeauftrag zu v47, Punkt 2 c, nur Messung (KT_SPUR_LISTE=1). Teile der Summe von Yesh Atid für die Liste mit Gantz, je Aufruf kumuliert
_SPUR_YA = bool(_os.environ.get("KT_SPUR_LISTE")); SPUR_YA = []
# Folgeauftrag zu v48, Punkt 2, nur Messung (KT_SPUR_LISTE=1). Ablauf des Ereignisses Listen für Gantz und Yesh Atid
SPUR_GY = []; _GY = ("Partei Gantz", "Yesh Atid")
def _gy(L, M=()): return any(x in _GY for x in L) and (not M or any(x in _GY for x in M)) and any(x in _GY for x in tuple(L) + tuple(M)) and (set(_GY) <= set(tuple(L) + tuple(M)) or not M)
def _rd(x): return round(float(x), 1)
def _dbg(p, L): return (_DBG_LISTE and p in _DBG_LISTE) or (_SPUR_YA and p == "Yesh Atid" and sorted(L) == ["Partei Gantz", "Yesh Atid"])
# 272 (Pascal, 31. Dezember 2026) Die Parteien im eigenen Milieu sind die naheliegendsten Verbündeten und zugleich die ersten Konkurrenten. Nähe
# schreckt nicht ab, aber auf einer Liste kämpft jede um denselben Kuchen. Gibt es Erfolg und viel zu verteilen, sind alle zufrieden, sonst
# reibt es. Vorher gab Ähnlichkeit nur Pluspunkte. Abzug nach dem Teil der Wähler, die beide haben (bis in Anteil und Flügel), mal der
# Reibung. Neue oder stabile Liste 0,5, je 10 % weniger Sitze als bei der letzten Wahl 0,2 mehr (höchstens 1,5), bei Zuwachs weniger, wer
# regiert, 0,5 weniger (S). Nur soweit die Partei allein sicher über die Hürde kommt. Bei Fusion und Anschluss zählt es nicht, dort
# spricht Nähe dafür
RIVALE = float(_os.environ.get("KT_RIVALE", "40")); UEBERLAPP = {}; LETZTE = {}; REGIERT = set(); STRESS = {}   # gesetzt vom Ereignis Listen
def reibung(p, q):
    f = 0.5
    alt = next((A_ for A_ in ALT_LISTEN if p in A_ and q in A_), None); vor = sum(LETZTE.get(x, 0.0) for x in alt) if alt else 0.0
    if vor > 0: f = max(0.0, min(1.5, 0.5 - 2.0 * (1.2 * sum(V.get(x, 0.0) for x in alt) - vor) / vor))
    return max(0.0, f - (0.5 if p in REGIERT else 0.0))
def rivale(p, L):
    if KOMMUNAL is not None or INH_FAKTOR != 1.0: return 0.0
    andere = [q for q in L if q != p]; t = sum(V[q] for q in andere)
    if not t: return 0.0
    # 274 dazu der Stress aus Abstimmungen, bei denen man sich nicht einig war (0 bis 1), ob man dieselben Wähler hat oder nicht
    # 327 (Pascal, 1. Januar 2027) jede weitere Partei mit denselben Wählern macht es enger, große Listen sind möglich, aber selten haltbar
    eng = 1.0 + K('RIVALE_MEHR', 0.5) * max(0.0, sum(UEBERLAPP.get((p, q), 0.0) for q in andere) - 1.0)
    return RIVALE * eng * (1 - pfall(V[p], p)) * sum(V[q] / t * (UEBERLAPP.get((p, q), 0.0) * reibung(p, q) + STRESS.get((p, q), 0.0)) for q in andere)
# 327 (Pascal, 1. Januar 2027) Aussicht auf Platz 1. Die Parteien fragten nur, ob ihr Block laut Umfrage schon 61 Sitze hat. War das nicht so, war
# ihnen Platz 1 nichts wert, Gantz und Yesh Atid blieben getrennt, obwohl sie zusammen in Reichweite des Likud lagen. Wer die größte Liste hat,
# darf die Regierung als Erster versuchen (wie pregier, 50 %), und bis zur Wahl kann sich noch einiges bewegen (je Liste 3 Prozentpunkte, S)
AUSSICHT = "aussicht" not in (_os.environ.get("KT_AUS") or "").split(",")
def p1_weit(L):
    sw = K('P1_SD', 3.0); v = listenstimmen(list(L))[0]
    return math.prod(0.5 * (1 + math.erf((v - V[x]) / (math.sqrt(2) * math.hypot(sw, sw)))) for x in P if x not in L)
def wechsel(L):
    """328 (Pascal, 1. Januar 2027) Liste für den Kampf um Platz 1, der Wechsel im Amt zwischen Nummer 1 und Nummer 2 ist von Anfang an vereinbart, „warum
    sollte die Nummer 2 sonst mitmachen“, und Nummer 1 braucht sie, „Wechsel-MP sein ist besser als kein MP sein“. Gibt (Erster, Zweiter) oder
    None. Nur wenn erst die Liste Platz 1 in Reichweite bringt und der Zweite wirklich etwas mitbringt (ein Drittel des Ersten, S)."""
    if not AUSSICHT or KOMMUNAL is not None or len(L) < 2: return None
    r = sorted(L, key=lambda x: -V[x]); andere = [V[x] for x in P if x not in L]
    if not andere or V[r[0]] >= max(andere) or V[r[1]] < V[r[0]] / 3: return None
    c = p1_weit(L)
    return (r[0], r[1]) if c >= K('P1_AB', 0.1) and c >= 2 * max(p1_weit((x,)) for x in L) else None
def summe(p, L, fraktion, listen_rest, spitze=None, voll=False):
    global NUR_KOSTEN
    if voll:
        alt = NUR_KOSTEN; NUR_KOSTEN = False
        try: return summe(p, L, fraktion, listen_rest, spitze)
        finally: NUR_KOSTEN = alt
    """Summe von p für die Liste L (Tupel, p darin) gegen allein antreten."""
    if len(L) == 1: return 0.0
    if _dbg(p, L): _DBG_T.clear()
    andere = [q for q in L if q != p]
    for q in andere:
        # FAD (Folgeauftrag zu v35, Punkt 8, Messschalter KT_AN=ohne_bw60). Das Doc kennt die Linie bei Beziehungswert −60 nicht, gemessen wird ohne sie
        if groll(p, q) >= 60 or (BW[(p, q)] < -60 and not OHNE_BW60): return -999
    if rat_konflikt(L): return -999   # 212, Partei mit Rat nur mit Rat oder Rabbiner
    if rand(L, bool(fraktion)): return -999   # 59
    # Sitze
    allein, _ = sitze([[x] for x in P if x not in L] + [[x] for x in L])
    seats_allein = allein[(p,)]; v_allein = V[p]
    seats_allein -= K('HUERDE_EXTRA', 1) * pfall(v_allein, p) * 120 * v_allein / 100   # drohender Verlust zählt doppelt
    mit, st = sitze([[x] for x in P if x not in L] + [list(L)])
    ges, eig = listenstimmen(L)
    # Berichtigung (Bericht v29). Haben alle Partner im Wählermodell 0 Stimmen (v263, Lauf 9, Division durch 0), zählt jeder gleich
    anteil = eig[p] / sum(eig.values()) if sum(eig.values()) > 0 else 1.0 / len(L)
    _sk = SCHL_AKTIV.get(tuple(sorted(L)))
    if _sk and p in _sk: anteil = _sk[p]   # alte Liste, zuerst mit dem Schlüssel der letzten Wahl
    s = (mit[tuple(L)] * anteil - seats_allein) * K('SITZ', 5) * tg(p, 2)
    if _dbg(p, L): _DBG_T.append(('sitze', round(float(s), 1)))
    leiter = spitze or max(L, key=lambda x: V[x])
    if KOMMUNAL is not None:   # 484 vor Ort geht es um den Bürgermeister (in den Restregionen den Vorsitz des Regionalrats), wer die Liste anführt, tritt dafür an
        if p == leiter: s += (bchance(L, p) - bchance((p,), p)) * K('MP', 50) * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
    elif BLOCKCHANCE:
        # Kandidat für das Amt wird der Chef einer der beiden größten Listen (Doc gemeinsame Liste mit Fraktion). Für den Chef der
        # Liste zählt deshalb die Chance, unter die beiden Größten zu kommen, mal die Chance zu regieren, mit Liste gegen allein.
        # Für die beiden heute größten Parteien ist das wie bisher. Ein Partner, der nicht Chef wird, rechnet die erwarteten Ämter,
        # Sitzanteil an 61 mal Gesamtgewicht 20, je Punkt 5 (Doc Gewinn durch die Neuwahl), mal dem Zuwachs der Chance zu regieren
        def _kand(Lx):
            vx = listenstimmen(list(Lx))[0]
            return prang(vx, [V[x] for x in P if x not in Lx])[1]
        def _amt(Lx, c):
            w_ = _kand(Lx) * bchance(Lx, c)
            return max(w_, 0.5 * p1_weit(Lx)) if AUSSICHT else w_
        _ws = wechsel(L)
        if _ws and p in _ws:   # 328 beide rechnen mit der halben Amtszeit
            s += (0.5 * _amt(L, _ws[0]) - _amt((p,), p)) * K('MP', 50) * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
        elif p == leiter:
            s += (_amt(L, p) - _amt((p,), p)) * K('MP', 50) * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
            # Frage EH (Folgeauftrag zu v27, Schritt 2, neuer Mechanismus, Standard aus, an mit KT_AN=platz1_wert, Wert S). Platz 1 hat einen
            # eigenen Wert für den Chef der Liste, wie die Spitze 20 mal Ämtergewicht (Egoist dreifach), mal dem Zuwachs der Chance, die
            # größte Liste zu werden. Doc nennt Blau-Weiß 2019 als Liste, die die größte werden wollte, die Chance zu regieren war 0
            if _PLATZ1:
                vx_ = listenstimmen(list(L))[0]
                c1_l = prang(vx_, [V[x] for x in P if x not in L])[0]; c1_a = prang(V[p], [V[x] for x in P if x != p])[0]
                s += max(0.0, c1_l - c1_a) * K('SPITZE', 20) * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
        elif p in CAND:
            s += (bchance(L, p) - bchance((p,), p)) * K('MP', 50) * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
        else:
            ohne = max([_amt((c,), c) for c in CAND if LAGER[(p, c)]] + [0.0])
            zu = _amt(L, leiter)
            # 58 die Liste kann auch Partner eines Kandidaten werden, für den alle auf ihr im Lager sind. Eine Klientelpartei rechnet so
            # nur, wenn allein die Hürde wackelt, sie bündelt sonst keine Kraft
            if TYP[p] != "Klientel" or pfall(V[p], p) > K('AUSL_HUERDE', 0.20):
                zu = max([zu] + [_amt((c,), c) for c in CAND if all(LAGER[(q, c)] for q in L)])
            s += (zu - ohne) * (mit[tuple(L)] * anteil / 61 * _Ab.ges_gewicht()) * 5 * tg(p, 1)   # Punkt D
    # Vorschlag FAB (Folgeauftrag zu v33, Schritt 6, Ra'am 2021, KT_AN=patt_chance, Werte S). Eine Partei außerhalb beider Lager mit
    # pragmatischem Chef rechnet die Chance, mit ihren Sitzen einem der beiden Kandidaten die 61 zu bringen (Patt), mal 50 wie die
    # Chance des Kandidaten auf das Amt, mal Ämtergewicht. Auf einer Liste zählt die Chance nur, wenn jeder Partner einen
    # pragmatischen Chef hat und außerhalb der Lager steht (Balad empfahl im September 2019 Gantz nicht)
    if _PATT and _patt_bereit(p):
        auf_l = patt_chance(L, p) if all(_patt_bereit(q) for q in L) else 0.0
        s += (auf_l - patt_chance((p,), p)) * K('PATT', 50) * tg(p, 1)
    if _dbg(p, L): _DBG_T.append(('kandidat', round(float(s), 1)))
    # Frage DO (Vorschlag, Standard aus, KT_AN=liste_eigen). Auf einer Liste mit einem mindestens doppelt so großen Partner zahlt der
    # kleinere Partner die Hälfte seines Werts der Eigenständigkeit (wie bei Anschluss und Fusion, S). Vorbild Kulanu lehnte im Februar
    # 2019 an der Hürde ab und ging erst nach der Wahl im Likud auf, Likud Beiteinu 2013
    if _LISTE_EIGEN and EIGEN and INH_FAKTOR == 1.0 and p != leiter and V[leiter] >= 2 * V[p]: s -= 0.5 * EIGEN.get(p, 0.0)   # nicht bei Anschluss und Fusion, dort zählt sie schon
    # Spitze
    if leiter != p:
        s -= (spitze_w(p) * (1 - pfall(v_allein, p))) if SPITZE_AEMTER else K('SPITZE', 20) * (1 - pfall(v_allein, p)) * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
    elif fraktion and FRAKTIONSWERT:
        # Vorschlag v11, kein Rang, der Chef zählt die Sitze der Partner in seiner Fraktion halb (S),
        # mit --nurnaehe nur bei Nähe zu allen Partnern (Kraft bündeln wie beim Auslöser Nähe)
        if KLIENTEL and TYP[p] == "Klientel": pass
        elif "--nurnaehe" not in sys.argv or all(LAGER[(p, q)] and BW[(p, q)] >= 60 for q in andere):
            s += K('FRAKTION', 0.5) * mit[tuple(L)] * (1 - anteil) * K('SITZ', 5) * tg(p, 2)
    elif fraktion and RANGCHANCE:
        p1, p2 = prang(st[tuple(L)], [st[k] for k in st if k != tuple(L)])
        q1, q2 = prang(V[p], [V[x] for x in P if x != p])
        s += (20 * p1 + 10 * (p2 - p1) - 20 * q1 - 10 * (q2 - q1)) * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
    elif fraktion:
        rang = sorted([st[k] for k in st], reverse=True)
        if st[tuple(L)] == rang[0] and sorted([V[x] for x in P], reverse=True)[0] > V[p]: s += 20 * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
        elif st[tuple(L)] >= rang[1] and sorted([V[x] for x in P], reverse=True)[1] > V[p]: s += 10 * (3 if CH[p]["typ"] == "Egoist" else tg(p, 1))
    if _dbg(p, L): _DBG_T.append(('spitze_rang', round(float(s), 1)))
    # Inhalte
    tot = sum(V[q] for q in andere); inh = 0.0
    for a in "WRSFN":
        pos = sum(V[q] / tot * POS[q][a] for q in andere)
        inh += w(p, a) * max(-1, min(1, 1 - abs(POS[p][a] - pos) / K("INHFENSTER", 50)))
    inh = max(-20, min(20, inh)) * (1.0 if fraktion else 0.5) * INH_FAKTOR   # v338 bei Anschluss und Fusion doppelt
    if NUR_KOSTEN: inh = min(0.0, inh)
    if TYP[p] == "Klientel": inh *= 0.5
    elif TYP[p] == "Programm" and inh < 0: inh *= 2
    s += inh * tg(p, 0)
    if _dbg(p, L): _DBG_T.append(('inhalte', round(float(s), 1)))
    # Beziehung, Groll, Lager
    b = sum(V[q] / tot * BW[(p, q)] for q in andere)
    s += (0.0 if NUR_KOSTEN else b / 10) if b >= 0 else b / 5
    s -= sum(groll(p, q) for q in andere) / 4
    s -= rivale(p, L)
    s += (0 if NUR_KOSTEN else 10) if all(LAGER[(p, q)] for q in andere) else -10
    if _dbg(p, L): _DBG_T.append(('beziehung_groll_lager', round(float(s), 1)))
    # Groll der eigenen Gruppen
    zs = WZ[WZK[p]]; gg = 0.0
    for m in MIL:
        r = sum(V[q] / tot * sum(WZ[WZK[q]][n] * REL[m][n] for n in MIL) for q in andere)
        if r < 0: gg += zs[m] * K('GRUPPEN', 15) * (-r)
    s -= gg / 4 * (2 if CH[p]["typ"] == "Loyalist" else 1)
    if _dbg(p, L): _DBG_T.append(('gruppen', round(float(s), 1)))
    if _DBG_LISTE and p in _DBG_LISTE: print('DBG-SUMME', p, '+'.join(L), 'Fraktion' if fraktion else 'ohne', 'kumuliert', _DBG_T, flush=True)
    if _SPUR_YA and p == "Yesh Atid" and sorted(L) == ["Partei Gantz", "Yesh Atid"]: SPUR_YA.append((spitze or "", bool(fraktion), list(_DBG_T)))
    # Vorschlag FAM 3 (Folgeauftrag zu v36, Entscheidung 5, hinter KT_AN=yaalon_chance). Die Partei Ya'alon rechnet für eine Liste mit dem
    # führenden Herausforderer die Chance zu regieren aus der Sondierung, auf der Liste gegen allein, wie 294 (mal Sitze durch 61 mal
    # Gesamtgewicht mal 5 mal Ämtergewicht). Vorbild Telem in Blau-Weiß 2019
    if YAALON_CHANCE and p == "Partei Ya'alon" and CHANCE_FN[0] is not None and HERAUS[0] in L and not NUR_KOSTEN:
        try:
            cl = CHANCE_FN[0](list(L), None); ca = CHANCE_FN[0]([y for y in L if y != p], p)
            mit_, _ = sitze([[y] for y in P if y not in L] + [list(L)]); ganz_ = mit_[tuple(L)]
            al_, _ = sitze([[y] for y in P if y not in L] + [[y for y in L if y != p], [p]])
            _, eigx = listenstimmen(list(L)); anx = eigx[p] / (sum(eigx.values()) or 1.0)
            d_ = (cl.get(p, 0.0) * ganz_ * anx - ca.get(p, 0.0) * al_.get((p,), 0)) / 61 * _Ab.ges_gewicht() * 5 * tg(p, 1)
            s += d_; CHANCE_LOG.append((p, "+".join(L), round(cl.get(p, 0.0), 2), round(ca.get(p, 0.0), 2), round(d_, 1)))
        except Exception: pass
    return s

INH_FAKTOR = 1.0
ZUGESTAENDNIS = {}   # v338 (Lücken 270, 271) (Liste, Partei) -> [(Art, Geber)]
ALT_LISTEN = []; ALT_FORM = {}; PLATZ_EXTRA = {}; POKER_GROLL = []   # v338 Listenschlüssel, zusätzliche Plätze aus dem Gegenangebot   # v338 Listen und Form der letzten Wahl (vom Spiel gesetzt)
RANGCHANCE = "--rangchance" in sys.argv
FRAKTIONSWERT = "--fraktionswert" in sys.argv
def prang(v, andere):
    """Chance, größte und unter den zwei größten zu sein, aus derselben Streuung wie bei der Hürde."""
    ph = [0.5 * (1 + math.erf((v - o) / (math.sqrt(2) * math.hypot(sd(v), sd(o))))) for o in andere]
    p1 = math.prod(ph)
    p2 = p1 + sum((1 - ph[j]) * math.prod(ph[k] for k in range(len(ph)) if k != j) for j in range(len(ph)))
    return p1, p2

def pregier(L):
    """Chance, dass die Liste die Regierung bildet, als größte 50 %, als zweitgrößte 25 % (S)."""
    andere = sorted([V[x] for x in P if x not in L], reverse=True)
    v = listenstimmen(list(L))[0]
    if RANGCHANCE:
        p1, p2 = prang(v, andere); return 0.5 * p1 + 0.25 * (p2 - p1)
    if v > andere[0]: return 0.5
    if v > andere[1]: return 0.25
    return 0.0

BLOCKCHANCE = "--blockchance" in sys.argv   # v208, Chance zu regieren aus Block und Empfehlung
CAND = sorted(P, key=lambda x: -V[x])[:2]   # Chefs der beiden größten Parteien
EMPF_SKALA = K('EMPF_SKALA', 10.0)   # Beziehungswert durch 10 wie in der Summe, als Unterschied der beiden Kandidaten (S)
def p_empf(q, c):
    """Chance, dass q den Kandidaten c empfiehlt. Nur im eigenen Lager, liegt sie in beiden, nach höherer Summe,
    angenähert über den Beziehungswert durch 10, mit dem verdeckten Wert (Dreieck) als Unsicherheit."""
    if q == c: return 1.0
    o = [x for x in CAND if x != c][0]
    if q == o: return 0.0
    inc, ino = LAGER[(q, c)], LAGER[(q, o)]
    if inc and not ino: return 1.0
    if ino and not inc: return 0.0
    if not inc and not ino: return 0.0
    return dreieck_cdf((BW[(q, c)] - BW[(q, o)]) / EMPF_SKALA)
from math import tau as _TWOPI, sqrt as _sqrt, log as _log, cos as _cos, sin as _sin
_BC = {}
# Laufzeit (Bericht v30, Schritt 3, gleiches Ergebnis). Die Würfe von bchance laufen in C (kern/vt/c/bchance.c), mit denselben
# Zufallszahlen aus random.Random(7) in derselben Reihenfolge (als Feld, numpy RandomState([7]) liefert dieselbe Folge) und denselben
# Rechenschritten, auch der Summe nach Neumaier wie sum() in Python. Geprüft an 300 zufälligen Fällen ohne Abweichung. Ohne Compiler
# oder mit KT_AUS=bchance_c rechnet Python wie vorher
_BC_C = [None]
def _bc_lib():
    if _BC_C[0] is not None: return _BC_C[0] or None
    _BC_C[0] = False
    if "bchance_c" in (_os.environ.get("KT_AUS") or "").split(","): return None
    try:
        import ctypes, hashlib, tempfile, subprocess, numpy as _np
        src = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "c", "bchance.c")
        h = hashlib.sha1(open(src, "rb").read()).hexdigest()[:12]
        ziel = _os.path.join(tempfile.gettempdir(), f"kt_bchance_{h}.so")
        if not _os.path.exists(ziel):
            tmp = f"{ziel}.{_os.getpid()}"
            subprocess.run(["gcc", "-O2", "-ffp-contract=off", "-shared", "-fPIC", "-o", tmp, src, "-lm"], check=True, capture_output=True)
            _os.replace(tmp, ziel)
        lib = ctypes.CDLL(ziel)
        D = ctypes.POINTER(ctypes.c_double); I = ctypes.POINTER(ctypes.c_int)
        lib.bchance.restype = ctypes.c_int
        lib.bchance.argtypes = [ctypes.c_int, ctypes.c_int, D, D, I, D, D, D, ctypes.c_double, D, ctypes.c_long]
        buf = _np.random.RandomState([7]).random_sample(400000)
        _BC_C[0] = (lib, buf, D, I, _np)
    except Exception:
        _BC_C[0] = False
    return _BC_C[0] or None

def bchance(L, c, n=600):
    """Chance, dass die Parteien, die c empfehlen würden, mit dem Messfehler der Umfrage auf 61 Sitze kommen.
    L ist eine gemeinsame Liste, alle anderen treten allein an. Parteien einer Liste empfehlen jede für sich."""
    k = (tuple(sorted(L)), c)
    if k in _BC: return _BC[k]
    if KOMMUNAL is not None:   # 484 Chance, dass die Liste vor Ort die stärkste ist
        _BC[k] = prang(listenstimmen(list(L))[0], [V[x] for x in P if x not in L])[0]; return _BC[k]
    if c == 'Awoda' and K('HERZOG', -1) >= 0: return K('HERZOG', -1)   # nur Robustheitstest, Chance von Herzog fest
    r = random.Random(7); hit = 0
    listen = [list(L)] + [[x] for x in P if x not in L]
    basis = [listenstimmen(M) for M in listen]
    pe = {q: p_empf(q, c) for q in P}
    sds = [sd(g) for g, _ in basis]   # je Liste einmal, nicht je Wurf
    _cl = _bc_lib()
    if _cl is not None and len(listen) <= 512:
        lib, buf, D, I, _np = _cl
        g_ = _np.array([float(g) for g, _ in basis]); s_a = _np.array([float(x) for x in sds])
        npl = _np.array([len(M) for M in listen], dtype=_np.int32)
        pe_a = _np.array([float(pe[q]) for M in listen for q in M]); eig_a = _np.array([float(basis[i][1][q]) for i, M in enumerate(listen) for q in M])
        ges_a = _np.array([float(sum(eig.values())) for g, eig in basis])
        h_ = lib.bchance(n, len(listen), g_.ctypes.data_as(D), s_a.ctypes.data_as(D), npl.ctypes.data_as(I), pe_a.ctypes.data_as(D),
                         eig_a.ctypes.data_as(D), ges_a.ctypes.data_as(D), float(HUERDE), buf.ctypes.data_as(D), len(buf))
        if h_ >= 0:
            _BC[k] = h_ / n
            return _BC[k]
    # Laufzeit: dieselben Würfe in derselben Reihenfolge wie r.gauss und r.random, nur ohne den Funktionsaufruf je Wurf (die Formel
    # von random.gauss steht hier aus, mit ihrem zweiten Wert für den nächsten Aufruf). Die Summe der Wähler einer Liste wird einmal
    # gerechnet statt je Wurf. Gleiches Ergebnis
    rnd_ = r.random; nxt_ = None; hu_ = HUERDE
    gs_ = [(g, s_) for (g, _), s_ in zip(basis, sds)]
    le_ = [(M, eig, sum(eig.values()), [(pe[q], eig[q]) for q in M]) for M, (g, eig) in zip(listen, basis)]
    for _ in range(n):
        st = []
        for g, s_ in gs_:
            z = nxt_; nxt_ = None
            if z is None:
                x2pi = rnd_() * _TWOPI; g2rad = _sqrt(-2.0 * _log(1.0 - rnd_()))
                z = _cos(x2pi) * g2rad; nxt_ = _sin(x2pi) * g2rad
            v = g + (0 + z * s_)
            st.append(v if v > 0.0 else 0.0)
        tot = sum([x for x in st if x >= hu_]); sz = 0.0
        for (M, eig, ges, pq_), x in zip(le_, st):
            if x < hu_: continue
            seats = 120 * x / tot
            for pe_q, eig_q in pq_:
                if rnd_() < pe_q: sz += seats * eig_q / ges
        if sz >= 61: hit += 1
    _BC[k] = hit / n
    return _BC[k]
_PATT = "patt_chance" in (_os.environ.get("KT_AN") or "").split(",")
_PT = {}
def _patt_bereit(q): return CH[q]["anteil"] == "pragmatisch" and not any(LAGER.get((q, c)) for c in CAND)
def patt_chance(L, p, n=400):
    """Vorschlag FAB. Anteil der Würfe (Messfehler der Umfrage wie bchance), in denen die Liste L mit p über der Hürde ist und einem
    Kandidaten genau die fehlenden Sitze bringt, die Empfehlenden ohne L unter 61, mit L mindestens 61. Alle anderen allein."""
    k = (tuple(sorted(L)), p)
    if k in _PT: return _PT[k]
    r = random.Random(11); hit = 0
    listen = [list(L)] + [[x] for x in P if x not in L]
    basis = [listenstimmen(M) for M in listen]; sds = [sd(g) for g, _ in basis]
    pe = {c: {q: p_empf(q, c) for q in P} for c in CAND}
    for _ in range(n):
        st = [max(0.0, g + r.gauss(0, s_)) for (g, _), s_ in zip(basis, sds)]
        if st[0] < HUERDE: continue
        tot = sum(x for x in st if x >= HUERDE); ich = 120 * st[0] / tot
        for c in CAND:
            sz = 0.0
            for i in range(1, len(listen)):
                x = st[i]
                if x < HUERDE: continue
                eig = basis[i][1]; ges = sum(eig.values()) or 1.0
                for q in listen[i]:
                    if r.random() < pe[c][q]: sz += 120 * x / tot * eig[q] / ges
            if sz < 61 <= sz + ich: hit += 1; break
    _PT[k] = hit / n
    return _PT[k]

def chance_reg(L):
    """Chance, dass die Liste die Regierung bildet, nur wenn ihr Kopf Kandidat ist (S)."""
    kopf = max(L, key=lambda x: V[x])
    return bchance(L, kopf) if kopf in CAND or KOMMUNAL is not None else 0.0

KLIENTEL = "--klientel" in sys.argv   # Vorschlag, Klientelparteien bündeln keine Kraft, nur Hürde, kein Wert der Fraktion als Chef
FREUND_WERT, FREUND_FENSTER = 50, 50
def freunde(p, q):
    """113 (Pascal) Vor Ort zählt eine gute Beziehung. Ab 50 auf beiden Seiten dürfen die Inhalte bis 50 auseinanderliegen."""
    return FREUND_FENSTER if KOMMUNAL is not None and PLATZ1_NEU and min(BW.get((p, q), 0), BW.get((q, p), 0)) >= FREUND_WERT else 0
def redet(p, q, weit=1.0):
    """v337 (48) Gespräch nur, wenn auf jeder Kernachse (Gewicht zusammen mindestens 5) der Abstand höchstens INHFENSTER ist.
    200 (Entscheidung von Pascal vom 8. Dezember 2026, 17:00 Uhr). In der Not an der Hürde gilt das doppelte Fenster (weit=2, S)."""
    return all(abs(POS[p][a] - POS[q][a]) <= max(weit * K("INHFENSTER", 25), freunde(p, q)) for a in "WRSFN" if w(p, a) + w(q, a) >= 5)
NOT_FENSTER = 2.0   # (S)
_NAEHE_POL = "naehe_lager" in (_os.environ.get("KT_AN") or "").split(",")
_PLATZ1 = "platz1_wert" in (_os.environ.get("KT_AN") or "").split(",")   # Frage EH, Standard aus
_ZWEITER = "lager_zweiter" not in (_os.environ.get("KT_AUS") or "").split(",")   # 206 (Frage DH), wie bei den Wählern
POL_FERN = 0.1 if _ZWEITER else 0.2      # (S) wie AMT_FERN_POL bei den Wählern (198, 206)
def pol_lager(x):
    """200, 198 und 206. Politisches Lager einer Partei beim Ereignis Listen, 0 bei der Partei des amtierenden Ministerpräsidenten,
    1 bei der stärksten Partei außerhalb seiner Koalition (wo das nicht entscheidet, 0 beim Stärksten und 1 beim Stärksten, dessen
    Positionen ihm fern stehen), je nachdem, wem die eigenen Positionen näher stehen. Klientelparteien führen kein Lager."""
    k = ("__pol__",)
    if k not in _BC:
        fuehr = [q for q in sorted(P, key=lambda y: -V[y]) if TYP.get(q) != "Klientel"]
        c1 = fuehr[0] if fuehr else None
        # führen kann nur eine Partei, deren Wähler die des Stärksten nicht rundweg ablehnen (Verhältnis ab −1, S)
        Wm = sys.modules.get("kern.waehler")
        kol = list(getattr(Wm, "AMT_KOAL", None) or []) if (Wm is not None and "lager_regierung" not in (_os.environ.get("KT_AUS") or "").split(",")) else []
        ko = set(kol); c2 = None
        # 206 (DH, Entscheidung von Pascal vom 8. Dezember 2026, 20:46 Uhr). Ein Lager führt die Partei des amtierenden
        # Ministerpräsidenten, das andere die stärkste Partei außerhalb seiner Koalition. Nur wo das nicht entscheidet, der Stärkste
        # und der Stärkste, dessen Positionen ihm fern stehen (ab POL_FERN)
        if _ZWEITER and kol and kol[0] in P:
            # 345, große Koalition. Ein Partner, dessen Positionen dem Ministerpräsidenten fern stehen, führt das andere Lager (Gantz 2020)
            if getattr(Wm, "GROSSE_KOALITION", False) and getattr(Wm, "LAGER_GK_ABSTAND", False):
                c2 = next((q for q in fuehr if q != kol[0] and q in ko and achsabstand(q, kol[0])[0] >= POL_FERN and lagerwert(q, kol[0]) >= -1.0), None)
            elif getattr(Wm, "GROSSE_KOALITION", False) and len(getattr(Wm, "FUEHR_WAHL", [])) == 2 and all(y in ko for y in Wm.FUEHR_WAHL) and kol[0] in Wm.FUEHR_WAHL:
                c2 = next((q for q in Wm.FUEHR_WAHL if q != kol[0] and q in P), None)
            if c2 is None: c2 = next((q for q in fuehr if q != kol[0] and q not in ko and lagerwert(q, kol[0]) >= -1.0), None)
            if c2 is not None: c1 = kol[0]
        if c2 is None:
            c2 = next((q for q in fuehr[1:] if achsabstand(q, c1)[0] >= POL_FERN and lagerwert(q, c1) >= -1.0), None) if c1 else None
        _BC[k] = (c1, c2, ko)
    c1, c2, ko = _BC[k]
    if c1 is None or c2 is None: return 0
    if x == c1: return 0
    if x == c2: return 1
    # Ausnahme wie in 198, Parteien, deren Wähler beide Führenden ablehnen, gehören zu keinem Lager
    if lagerwert(x, c1) < 0 and lagerwert(x, c2) < 0: return None
    # 203, wer mit genau einem der beiden Führenden regiert, gehört zu dessen Lager
    if x in ko and (c1 in ko) != (c2 in ko): return 0 if c1 in ko else 1
    # 362 (Schalter KT_AN=lager_sperre), Koalitionssperre gegen genau einen Führenden, anderes Lager, gegen beide, keines
    if "lager_sperre" in (_os.environ.get("KT_AN") or "").split(","):
        try: g1, g2 = groll(x, c1) >= 60, groll(x, c2) >= 60
        except KeyError: g1 = g2 = False
        _PE = sys.modules.get("kern.personen")   # 364 (Vorschlag FCH)
        if _PE is not None and _PE.ANKLAGE_LIBERAL:
            try: g1 = g1 or _PE.liberal_gegen(CH[x]["name"], CH[c1]["name"]); g2 = g2 or _PE.liberal_gegen(CH[x]["name"], CH[c2]["name"])
            except KeyError: pass
        if g1 and g2: return None
        if g1 != g2: return 1 if g1 else 0
    return 0 if achsabstand(x, c1)[0] <= achsabstand(x, c2)[0] else 1
def pol_gleich(p, q):
    """204 (DB und Auftrag vom 8. Dezember 2026, 19:56 Uhr). Zwei Parteien stehen im selben Lager, wenn sie politisch im selben
    Lager stehen (pol_lager). Zwei Parteien ohne Lager (ihre Wähler lehnen beide Führenden ab) gelten untereinander nach der
    Wählermischung wie bisher."""
    if p == q: return True
    a, b = pol_lager(p), pol_lager(q)
    if a is None or b is None: return (a is None and b is None) and lagerwert(p, q) >= 0
    return a == b
_NOT_INHALT = "not_inhalt" not in (_os.environ.get("KT_AUS") or "").split(",")
# 212 (Entscheidung von Pascal vom 8. Dezember 2026, 22:39 Uhr). Eine Partei mit Rat geht eine gemeinsame Liste nur mit einer anderen
# Partei mit Rat oder mit einer ultraorthodoxen Partei mit Rabbiner ein. Der Rat setzt Chef und Liste ein und teilt das nicht mit
# einer Partei ohne Rat. Gegenproben UTJ nie mit dem Jüdischen Heim oder dem Likud, Shas mit UTJ möglich. Gilt für neue Listen
# (Auslöser) und für alte Listen (Summe). Die Mengen setzt kern/listenereignis.py aus dem Spiel. Schalter KT_AUS=rat_liste
RAT_STRENG = set()     # Parteien mit Rat
RAT_FUEHRUNG = set()   # Parteien mit Rat oder mit einem Politiker, der einen eigenen Rabbiner hat
_RAT_LISTE = "rat_liste" not in (_os.environ.get("KT_AUS") or "").split(",")   # 212 im Standard (Entscheidung DM), aus nur mit KT_AUS=rat_liste
# Vorschlag zu Punkt 2 (Folgeauftrag zu v59, Frage FDN, Schalter KT_AN=rabbiner_liste, nicht im Standard). Eine Partei, deren Politiker
# einen eigenen Rabbiner hat, bindet sich bei Listen wie eine Partei mit Rat, nur mit Rat oder Rabbiner. Vorbild Rabbi Mazuz, der 2019
# die Liste von Yachad mit Jüdischem Heim und Tkuma ablehnte (Wikipedia Yachad)
RABBINER_LISTE = "rabbiner_liste" in (_os.environ.get("KT_AN") or "").split(",")
def rat_konflikt(L):
    if not _RAT_LISTE or not RAT_STRENG: return False
    if RABBINER_LISTE and any(p in RAT_FUEHRUNG for p in L) and any(q not in RAT_FUEHRUNG and q not in RAT_STRENG for q in L): return True
    # 505. Sitzt eine Partei mit Rat mit einer ohne Rat in einer Fraktion, darf sie mit ihr weitermachen und mit ihr zu Dritten gehen
    for p in L:
        if p not in RAT_STRENG: continue
        fremd = [q for q in L if q not in RAT_FUEHRUNG and q not in RAT_STRENG]
        if fremd and not any(q in BUND.get(p, ()) for q in fremd): return True
    return False
BUND = {}        # 505. Partei -> Parteien in derselben Fraktion, gesetzt von kern/listenereignis.einstellen
ALLEIN = set()   # 507. Parteien, die diese Wahl sicher allein antreten
# 59 (Pascal, 31. Dezember 2026) Wer in einem Feld in der Mitte liegt, geht mit keiner Partei auf eine Liste, die dort weit am Rand liegt, egal wie
# wichtig ihm das Feld ist. Ausnahme ist die Not an der Hürde, dann nur ohne gemeinsame Fraktion. Kommunal gilt es nicht
RAND_AN = "liste_rand" not in (_os.environ.get("KT_AUS") or "").split(","); RAND_MITTE = float(_os.environ.get("KT_RAND_MITTE", "30")); RAND_AB = float(_os.environ.get("KT_RAND_AB", "80"))
def rand(L, fraktion=True):
    """(Partei am Rand, Partei in der Mitte, Achse), wenn die Liste daran scheitert, sonst None."""
    if not RAND_AN or KOMMUNAL is not None: return None
    for p, q in itertools.permutations(L, 2):
        if not fraktion and p in V and pfall(V[p], p) > K('AUSL_HUERDE', 0.20): continue
        for a in "SNRWF":
            if abs(POS[p][a]) <= RAND_MITTE and abs(POS[q][a]) >= RAND_AB: return q, p, a
    return None
def konflikt(L):
    if len(L) > 1 and rand(L, False): return True
    if ALLEIN and len(L) > 1 and any(p in ALLEIN for p in L): return True
    if rat_konflikt(L): return True
    """v337 (60) Zwei Parteien mit derselben Kernachse (beide Gewicht 3) liegen dort mehr als 50 auseinander,
    und keine dritte Partei der Liste liegt zu beiden höchstens 50 entfernt (Bindeglied wie die Nationale Union)."""
    for p, q in itertools.combinations(L, 2):
        for a in "WRSFN":
            if w(p, a) == 3 and w(q, a) == 3 and abs(POS[p][a] - POS[q][a]) > 50:
                if not any(abs(POS[x][a] - POS[p][a]) <= 50 and abs(POS[x][a] - POS[q][a]) <= 50 for x in L if x not in (p, q)): return True
    return False
def passen(L):
    """483 Jede Partei passt zu jeder anderen, ein Bindeglied zählt hier nicht."""
    return not konflikt(L) and not any(konflikt([a, b]) for a, b in itertools.combinations(L, 2))
GRUND = {}
import os as _os3; ALTE_LISTE_EINMAL = "alte_liste_einmal" not in (_os3.environ.get("KT_AUS") or "").split(",")
ALT_KEY = {}      # Schlüssel der letzten Wahl je alter Liste, {Partei: Anteil} (kern/listenereignis.py)
SCHL_AKTIV = {}   # gilt nur, während eine alte Liste geprüft wird
SCHL_NEU = {}     # Schlüssel der alten Listen, die gehalten haben, nach den Zugeständnissen
ALT_BILANZ = []   # nur Messung, (alte Liste, gehalten, wer ging)
VERZICHT_ANGEBOT = "verzicht_angebot" in (_os.environ.get("KT_AN") or "").split(",")   # Vorschlag FDL, nicht im Standard
VERZICHT_LOG = []   # nur Messung, (alte Liste, wer geht, Wert Verzicht, Wert Liste)
LISTE_HUERDE = "liste_huerde" in (_os.environ.get("KT_AN") or "").split(",")   # 393, Entscheidung Pascal, Standard folgt mit G7
LISTE_HUERDE_GRENZE = float(_os.environ.get("KT_LISTE_HUERDE") or 0.8)   # (S)
HUERDE_LOG = []   # nur Messung, (Runde, Liste, Stimmen, Chance zu scheitern)
# 397 (Entscheidung Pascal, Folgeauftrag zu v59, Punkt 1, Ergänzung zu Antreten oder verzichten, Schalter KT_AN=verzicht_runde, Wert S 0,8).
# Für jede Partei, die allein klar unter der Hürde liegt (Chance zu scheitern allein ab 80 %), ist der Verzicht gegen Zusage in jeder
# Runde ein normales Angebot neben den Listenangeboten, auch wenn sie schon auf einer alten oder neuen Liste steht. Sie vergleicht ihn
# nach Wert mal Erfolgschance. Wert wie beim Verzicht (Ministeramt 20 mal Chance zu regieren, sichere Plätze 10, gegen 20 mal die eigene
# Chance an der Hürde), Erfolgschance die Chance, dass der Partner zusagt (sein Zuwachs an Wählern gegen die Plätze und das Amt, mit dem
# verdeckten Wert, wie in kern/buendnis.py). Gegen den Wert ihrer Liste (Summe, das Risiko der Liste steckt darin). Ob ein Partner am
# Ende zusagt, entscheidet der Verzicht beim Ereignis Listen wie bisher. 393 bleibt daneben
VERZICHT_RUNDE = "verzicht_runde" in (_os.environ.get("KT_AN") or "").split(",")
ZUWACHS_FN = [None]   # vom Spiel gesetzt, Partei -> Zuwachs der übrigen Parteien in Prozentpunkten, wenn sie fehlt
VERZICHT_RUNDE_LOG = []   # nur Messung, (Runde, Liste, Partei, Erwartung Verzicht, Wert Liste, Partner)
def verzicht_wert(x, L):
    """397. Bester Verzicht für x (Wert mal Erfolgschance) und der Partner, Partner außerhalb von L."""
    if pfall(V[x], x) < 0.8: return None, None
    zuw = ZUWACHS_FN[0](x) if ZUWACHS_FN[0] else {}
    best = (None, None)
    for q in P:
        if q in L or q == x or not LAGER.get((q, x)) or BW.get((q, x), 0) < 0 or pfall(V[q], q) >= 0.2: continue
        ch = chance_reg((q, x)) if BLOCKCHANCE else pregier((q, x))
        vz = 20 * ch + 10 - 20 * (1 - pfall(V[x], x))
        vq = (zuw.get(q, 0.0) - V[x]) * 1.2 * 5 * tg(q, 2) - 20 * ch * tg(q, 1)
        e = vz * (1 - dreieck_cdf(-vq))
        if best[0] is None or e > best[0]: best = (e, q)
    return best
AUSL_SITZE = "ausl_sitze" not in (_os.environ.get("KT_AUS") or "").split(",")   # 261 im Standard ab v331, Schalter KT_AUS=ausl_sitze
AUSL_OHNE_HUERDE = "ausl_ohne_huerde" in (_os.environ.get("KT_AN") or "").split(",")   # Prüfung, ob die Hürde als eigener Auslöser noch nötig ist
SITZ_AUSL = float(_os.environ.get("KT_SITZ_AUSL", "0.5"))   # (S) halber Sitz, gerundet einer mehr
_SG = {}
def sitz_gewinn(p, partner):
    """Erwartete Sitze von p auf der gemeinsamen Liste (Anteil an den Stimmen der Liste) minus allein, alle übrigen Parteien allein."""
    L = [p] + list(partner); k = (tuple(sorted(L)), p, tuple(sorted(V.items())), tuple(tuple(a) for a in ALT_LISTEN))
    if k in _SG: return _SG[k]
    if len(_SG) > 20000: _SG.clear()
    allein, _ = sitze([[x] for x in P])
    mit, _ = sitze([[x] for x in P if x not in L] + [list(L)])
    _, eig = listenstimmen(L); te = sum(eig.values()) or 1.0
    r = _SG[k] = mit[tuple(L)] * eig.get(p, 0.0) / te - allein.get((p,), 0.0)
    return r
PLATZ1_NEU = "platz1_neu" not in (_os.environ.get("KT_AUS") or "").split(","); PLATZ1_NAH = 4.0
def haupt(p):
    """Das Hauptmilieu der Partei wie im Wahlmodell, ohne das Spiel das Zielmilieu mit den meisten Wählern."""
    wn = sys.modules.get("kern.wahlneu")
    if wn is not None and wn.AN: return wn.hauptmilieu(p)
    z = _Ab.ZIEL.get(p) or ()
    return max(z, key=lambda m: WZ[WZK[p]].get(m, 0.0)) if z and WZK.get(p) in WZ else (z[0] if z else None)
def platz1(p, partner):
    """211, 212 (Pascal, 31. Dezember 2026) Der Kampf um Platz 1, wie Blau Weiß 2019. Zusammen wären sie wahrscheinlich die größte Liste, und allein ist
    das niemandem sicher (höchstens 4 Punkte Vorsprung). Mit demselben Zielmilieu dürfen sie weiter auseinanderliegen, sonst müssen sie nahe sein."""
    if not PLATZ1_NEU or not partner or KOMMUNAL is not None: return False
    L = [p] + list(partner); andere = [V[x] for x in P if x not in L]
    if not AUSSICHT and len(L) > 3 or not andere or any(pfall(V[x], x) > K('AUSL_HUERDE', 0.20) for x in L) or max(V[x] for x in L) - max(andere) > PLATZ1_NAH: return False
    for q in partner:
        if not LAGER[(p, q)] or pol_lager(p) != pol_lager(q): return False
        gleich = haupt(p) == haupt(q)   # sonst müssen beide etwa gleich groß sein, der Likud soll nicht das Jüdische Heim aufsammeln
        if not redet(p, q, NOT_FENSTER if gleich else 1.0) or not gleich and min(V[p], V[q]) < (1 / 2 if AUSSICHT else 2 / 3) * max(V[p], V[q]): return False
    if wechsel(L): return True   # 327 auch ohne sichere Mehrheit, wenn erst die Liste Platz 1 in Reichweite bringt
    return prang(listenstimmen(L)[0], andere)[0] > 0.5
def ausloeser(p, partner):
    if konflikt([p] + list(partner)): return None
    if platz1(p, partner): return "Platz 1"
    if V[p] >= max(V.values(), default=0): return None   # v337 (54) Platz 1 hat kein Eigeninteresse an einer gemeinsamen Liste
    # 200. Die Not an der Hürde lockert die Prüfung der Inhalte (doppeltes Fenster), schaltet sie aber nicht ab. Vorher reichte das Lager
    # und die Liste entsteht nur innerhalb eines politischen Lagers (pol_lager)
    if not (AUSL_SITZE and AUSL_OHNE_HUERDE) and pfall(V[p], p) > K('AUSL_HUERDE', 0.20) and all(LAGER[(p, q)] for q in partner) \
            and (not _NOT_INHALT or (all(redet(p, q, NOT_FENSTER) for q in partner) and all(pol_lager(p) == pol_lager(q) for q in partner))): return "Hürde"
    if not all(redet(p, q) for q in partner): return None
    # Eine sichere Partei, die mehr als doppelt so groß ist, sammelt keine kleine aus einem anderen Milieu, der Likud nicht das Jüdische Heim (Pascal, 31. Dezember 2026)
    if PLATZ1_NEU and KOMMUNAL is None and pfall(V[p], p) <= K('AUSL_HUERDE', 0.20) and any(V[p] > 2 * V[q] and haupt(p) != haupt(q) for q in partner): return None
    # 261 (Folgeauftrag zu v32, Punkt C, von Pascal entschieden). Auslöser ist auch, wenn die Partei gemeinsam laut Wählermodell (mit
    # Verdruss) mehr Sitze erwartet als allein, mindestens SITZ_AUSL (S). Die Hürde ist ein Sonderfall davon. Gilt auch für
    # Klientelparteien, wie die Hürde. Schalter KT_AUS=ausl_sitze
    if AUSL_SITZE and sitz_gewinn(p, partner) >= SITZ_AUSL: return "Sitze"
    if TYP[p] == "Klientel": return None   # v337 (48) Klientelparteien nur wegen der Hürde
    if V[p] >= max(V.values(), default=0): return None   # v337 (54) wer Platz 1 erwartet, teilt seine Macht nicht ohne Not
    if KLIENTEL and TYP[p] == "Klientel": return None
    # Frage DB (Vorschlag, Entscheidung offen, Standard aus, KT_AN=naehe_lager). Auch der Auslöser Nähe verlangt dasselbe politische
    # Lager. Ohne das bleibt die Liste Barak mit Yisrael Beiteinu über die Nähe möglich (Beziehungswert 69, geprüft wird nur Religion)
    if _NAEHE_POL and not all(pol_lager(p) == pol_lager(q) for q in partner): return None
    if all(LAGER[(p, q)] and BW[(p, q)] >= K('AUSL_NAEHE', 60) for q in partner): return "Nähe"
    # Auslöser Platz 1 (Entscheidung vom 5. Dezember 2026). Partner im eigenen Lager, mit denen die Liste wahrscheinlich die größte
    # wird, während keine Partei der Liste es allein wäre. Wer auf den Ersten aufspringt, ist kein Fall dafür. Er steht hinter redet
    # wie die Nähe, nur die Not an der Hürde überspringt das Gespräch. Vorbilder Zionistische Union 2015 und Blau-Weiß 2019
    if partner and all(LAGER[(p, q)] for q in partner):
        Lp = [p] + list(partner)
        if prang(listenstimmen(Lp)[0], [V[x] for x in P if x not in Lp])[0] > 0.5 \
                and all(prang(V[y], [V[x] for x in P if x != y])[0] <= 0.5 for y in Lp): return "Platz 1"
    return None

def dreieck_cdf(x):
    w = 20 * K('VERDECKT', 0.5)   # verdeckter Wert, zwei Würfe, v213 von -5 bis +5, zusammen -10 bis +10
    if x <= -w: return 0.0
    if x >= w: return 1.0
    return (x + w) ** 2 / (2 * w * w) if x <= 0 else 1 - (w - x) ** 2 / (2 * w * w)

PST = Counter()
# Vorschlag EV (Bericht v31, Entscheidung offen, KT_AN=einheit). Gemeinsame Listen der vorletzten Wahl, die an der letzten Wahl
# zerfallen sind, werden in Runde 1 vor den Listen der letzten Wahl wieder angeboten, mit ihrem alten Schlüssel. Wird vom Spiel gesetzt
EINHEIT_LISTEN = []
CHANCE_LISTE = "chance_liste" in (_os.environ.get("KT_AN") or "").split(","); CHANCE_FN = [None]; CHANCE_LOG = []
YAALON_CHANCE = "yaalon_chance" in (_os.environ.get("KT_AN") or "").split(","); HERAUS = [None]   # Vorschlag FAM 3
KOPF_FORDERT = "kopf_fordert" not in (_os.environ.get("KT_AUS") or "").split(",")   # 285 (FAA, Folgeauftrag zu v34, Entscheidung 1, Berichtigung nach dem Doc)
KOPF_ERST = "kopf_nein_alt" not in (_os.environ.get("KT_AUS") or "").split(",")   # 363
_DBG_LISTE = set(filter(None, (_os.environ.get("KT_DBG_LISTE") or "").split(",")))   # nur Ausgabe zur Fehlersuche, ohne Wirkung
# Vorschlag zu Punkt 6 (Folgeauftrag zu v57, Frage FDG, Schalter KT_AN=ausl_rettung, nicht im Standard). Auslöser Rettung. Eine
# Partei hat einen eigenen Grund für die gemeinsame Liste, wenn die andere Liste allein wahrscheinlich an der Hürde scheitert
# (Chance über 50 %, S), mindestens 1 % der Stimmen hat (S) und im eigenen Lager steht. Die Inhalte prüft sie wie bei der Hürde mit
# dem doppelten Fenster und demselben politischen Lager. Ob die Liste kommt, entscheidet wie immer die Summe. Vorbild Jüdisches Heim
# mit Otzma 2019 und 2021, die Stimmen des Lagers sollen nicht verfallen
RETTUNG = "ausl_rettung" in (_os.environ.get("KT_AN") or "").split(",")
def _rettung(p, andere):
    if not RETTUNG or not andere or p in andere: return None
    if konflikt([p] + list(andere)) or V[p] >= max(V.values(), default=0): return None   # wie ausloeser, Platz 1 rettet nicht
    va = listenstimmen(list(andere))[0]
    if va < 1.0 or pfall(va) <= 0.5: return None
    if not all(LAGER[(p, q)] for q in andere): return None
    if not all(redet(p, q, NOT_FENSTER) and pol_lager(p) == pol_lager(q) for q in andere): return None
    return "Rettung"
# 500. Nahe Partner ohne Not. Wer sicher reinkommt, nimmt nur Partner, die bei jedem Kernthema
# beider Seiten höchstens NAH_FENSTER entfernt sind. An der Hürde gilt wie bisher auch ein weiter entfernter. Schalter KT_AUS=nah_partner
NAH = "nah_partner" not in (_os.environ.get("KT_AUS") or "").split(",")
NAH_FENSTER = 25
# Sicher ist eine Liste, wenn eine ihrer Parteien es auch allein wäre. Kleine Parteien, die erst zusammen reinkommen, bleiben in Not und dürfen
# weitere dazunehmen, sonst käme die Jamia 2015 nicht zustande (zwei Paare, die sich nicht mehr verbinden)
def sicher(own): return any(pfall(listenstimmen([p])[0], p) <= K('AUSL_HUERDE', 0.20) for p in own)
def nah(x, q):
    return all(abs(POS[x][a] - POS[q][a]) <= max(K("NAH_FENSTER", NAH_FENSTER), freunde(x, q)) for a in "SNRWF" if w(x, a) == 3 or w(q, a) == 3 or w(x, a) + w(q, a) >= 5)
def inhalt_ok(x, own, andere):
    """500 und 508. Prüft die angefragte Partei x die Inhalte, wenn ein Spieler fragt. Sicher drin, nur nahe Partner. An der Hürde dieselbe
    Prüfung wie bei Computerparteien, doppeltes Fenster und dasselbe politische Lager."""
    if not NAH or not andere: return True
    if sicher(own): return all(nah(x, q) for q in andere)
    return all(LAGER.get((x, q)) and redet(x, q, NOT_FENSTER) and pol_lager(x) == pol_lager(q) for q in andere)
def _au(x, neu, L, M):
    a = ausloeser(x, [y for y in neu if y != x])
    if not a and RETTUNG: a = _rettung(x, M if x in L else L)
    if not a or not NAH: return a
    own, andere = (L, M) if x in L else (M, L)
    return a if a == "Platz 1" or not sicher(own) or all(nah(x, q) for q in andere) else None
NUR_ALTE = False    # 502. Zu Beginn des Wahlkampfs nur die alten Listen prüfen
ALTE_FEST = False   # 503. Beim Ereignis Listen stehen die zu Wahlkampfbeginn geprüften Listen fest, es kommen nur Partner dazu
GESCHEITERT = []    # 503. Alte Listen, die zu Wahlkampfbeginn nicht gehalten haben
PLATZ_W = 5   # Wert eines Platzes, je Sitz in der Summe. Kommunal gerechnet auf die Größe des Rats (484)
KOMMUNAL = None   # 484 Verhandlung für eine Kommunalwahl, {"stadt": gibt es einen Bürgermeister}, gesetzt von kern/kommunal_listen.py
MENSCH = [None]   # Verhandlungen der Spieler, gesetzt von kern/listenereignis.py, ohne Spieler None
def ereignis(seed, log=False):
    """Treibt die Verhandlung. Wo ein Spieler am Zug ist, hält sie an, hier antwortet MENSCH, kommunal kern/kommunal_listen.py."""
    g = verhandlung(seed, log); r = None
    while True:
        try: art, x = g.send(r)
        except StopIteration as e: return e.value
        r = getattr(MENSCH[0], art)(*x)
def anteil_fair(L):
    """200 (Pascal) Anteil jeder Partei an den Plätzen. Wer allein wahrscheinlich an der Hürde scheitert, zählt halb, die anderen tragen ihn ja mit."""
    g = {x: max(0.01, V.get(x, 0.0)) * (0.5 if x in V and pfall(V[x], x) > 0.5 else 1.0) for x in L}
    if all(x in V and pfall(V[x], x) > 0.5 for x in L): g = {x: max(0.01, V[x]) for x in L}
    t = sum(g.values()); return {x: v / t for x, v in g.items()}
def verhandlung(seed, log=False):
    rnd = random.Random(seed); MN = MENSCH[0]
    def mensch(x): return MN is not None and MN.ist(x)
    if _SPUR_YA: SPUR_GY.append(("start", [x for x in _GY if x in P], {x: _rd(V[x]) for x in _GY if x in P}))
    verdeckt = {}
    def hv(a, b):
        k = tuple(sorted((a, b)))
        if k not in verdeckt: verdeckt[k] = K('VERDECKT', 0.5) * (rnd.uniform(-10, 10) + rnd.uniform(-10, 10))
        return verdeckt[k]
    listen = [[p] for p in P]; form = {}
    versucht = set(); PLATZ_EXTRA.clear(); POKER_GROLL.clear(); ZUGESTAENDNIS.clear()
    # v338 (Lücke 30) In Runde 1 ist eine Liste der letzten Wahl das erste Angebot an ihre Mitglieder, mit dem Listenschlüssel
    # nach den neuen Umfragen. Jedes Mitglied prüft sie mit derselben Summe wie eine neue Liste, sagt es nein, geht es.
    SCHL_NEU.clear(); del ALT_BILANZ[:]
    if ALTE_FEST:
        versucht.update(tuple(sorted(x)) for x in GESCHEITERT)   # zu Wahlkampfbeginn gescheitert, entsteht diese Wahl nicht neu
        for alt in ALT_LISTEN:
            L = [x for x in alt if [x] in listen and x not in ALLEIN]
            if len(L) < 2: continue
            kL = tuple(sorted(L)); key0 = ALT_KEY.get(tuple(sorted(alt)))
            for x in L: listen.remove([x])
            listen.append(list(L)); form[kL] = ALT_FORM.get("+".join(sorted(alt)), True); versucht.add(kL)
            if key0 and all(x in key0 for x in L): t0 = sum(key0[x] for x in L) or 1.0; SCHL_NEU[kL] = {x: key0[x] / t0 for x in L}
    for alt in ([] if ALTE_FEST else EINHEIT_LISTEN + ALT_LISTEN if EINHEIT_LISTEN else ALT_LISTEN):
        L = [x for x in alt if x in P and x not in ALLEIN and (not EINHEIT_LISTEN or [x] in listen)]; weg = []
        key0 = ALT_KEY.get(tuple(sorted(alt)))
        while len(L) > 1:
            fr = ALT_FORM.get("+".join(sorted(alt)), ALT_FORM.get("+".join(sorted(L)), True))   # 507 die vereinbarte Form bleibt, wenn einer geht
            # Die alte Liste wird zuerst mit dem Schlüssel der letzten Wahl angeboten (Entscheidung vom 5. Dezember 2026), unter den
            # verbliebenen Mitgliedern neu auf 1 gerechnet. Wer nach seiner eigenen Umfrage mindestens einen Sitz mehr verdient oder
            # unter seiner Schwelle liegt, verlangt die fehlenden Plätze über das Gegenangebot. Geber sind die Mitglieder, die nach dem
            # alten Schlüssel mehr haben als nach der Umfrage, sonst der Kopf. Fällt ein Geber dadurch unter 0, bleibt die Lücke, und
            # der Fordernde geht (Vorbild Ta'al 2019)
            kL = tuple(sorted(L)); key = None
            if key0 and all(x in key0 for x in L):
                t0 = sum(key0[x] for x in L) or 1.0; key = {x: key0[x] / t0 for x in L}
            SCHL_AKTIV.clear()
            if key: SCHL_AKTIV[kL] = key
            kopf_a = max(L, key=lambda y: V[y]); nein = []
            if _DBG_LISTE and any(q in _DBG_LISTE for q in L):
                _gs = listenstimmen(L)[0]; print("DBG-LISTE alt-chance", "+".join(L), "Stimmen", round(float(_gs), 2), "scheitern", round(float(pfall(_gs)), 2), "allein", {x: (round(float(V[x]), 2), round(float(pfall(V[x], x)), 2)) for x in L}, flush=True)   # nur Ausgabe
            erw = sitze([[x] for x in P if x not in L] + [list(L)])[0][tuple(L)]
            _, eig_ = listenstimmen(L); te_ = sum(eig_.values()) or 1.0
            w = {x: summe(x, tuple(L), fr, None) for x in L}
            # Rückfallposition ist die beste Teilliste der alten Partner, die die Hürde schafft, nicht allein antreten (Entscheidung vom
            # 5. Dezember 2026, für alle alten Listen). Eine Teilliste zählt, wenn sie die Hürde sicher schafft (Chance zu scheitern
            # bis 5 %) und keines ihrer Mitglieder gegen allein antreten verliert. Wer die Teilliste anführen würde, auf der alten Liste
            # aber nicht vorn steht, zieht den Wert der Spitze ab, gerechnet mit der Chance der Teilliste, beim Egoisten dreifach
            SCHL_AKTIV.clear()
            if len(L) > 2:
                teil = {}
                for n_ in range(2, len(L)):
                    for S in itertools.combinations(L, n_):
                        gs = listenstimmen(list(S))[0]
                        if pfall(gs) > 0.05: continue
                        ws = {x: summe(x, S, fr, None, voll=(TEIL_MASS != "kosten")) for x in S}
                        if min(ws.values()) < 0: continue
                        fu = max(S, key=lambda y: V[y])
                        sp_ = {x: ((spitze_w(x) * (1 - pfall(gs)) if SPITZE_AEMTER else K('SPITZE', 20) * (1 - pfall(gs)) * (3 if CH[x]["typ"] == "Egoist" else tg(x, 1))) if (x == fu and x != kopf_a) else 0.0) for x in S}
                        # Die Teilliste ist nur dann eine Rückfallposition, wenn jedes ihrer Mitglieder mit ihr mindestens so gut
                        # fährt wie mit der alten Liste, sonst kommt sie nicht zustande (v97 ohne diese Bedingung, fast jede Liste zerbrach)
                        if any(ws[x] + sp_[x] < (w[x] if TEIL_MASS != "voll" else summe(x, tuple(L), fr, None, voll=True)) for x in S): continue
                        for x in S:
                            if x not in teil or ws[x] + sp_[x] > teil[x]: teil[x] = ws[x] + sp_[x]
                if TEIL_MASS == "voll":   # 256 Vorschlag b, beide Seiten mit der vollen Summe, wo es eine Teilliste gibt
                    wv_ = {x: summe(x, tuple(L), fr, None, voll=True) for x in L if x in teil}
                    w = {x: (wv_[x] - teil[x]) if x in teil and teil[x] > 0 else w[x] for x in L}
                else: w = {x: w[x] - max(0.0, teil.get(x, 0.0)) for x in L}
            # 294 (R5, Folgeauftrag zu v34, Entscheidung 10, Vorschlag hinter KT_AN=chance_liste). Eine Partei außerhalb beider Lager
            # rechnet bei der alten Liste die Chance zu regieren aus der Sondierung (vom Spiel gesetzt, CHANCE_FN), allein gegen auf der
            # Liste, mal ihren Sitzen durch 61 mal Gesamtgewicht mal 5 mal Ämtergewicht wie die Partner im Kandidatenterm
            if CHANCE_LISTE and CHANCE_FN[0] is not None:
                for x in L:
                    if any(LAGER.get((x, c)) for c in CAND): continue
                    try:
                        cl = CHANCE_FN[0](list(L), None); ca = CHANCE_FN[0]([y for y in L if y != x], x)
                        mit_, _ = sitze([[y] for y in P if y not in L] + [list(L)]); ganz_ = mit_[tuple(L)]
                        al_, _ = sitze([[y] for y in P if y not in L] + [[y for y in L if y != x], [x]])
                        _, eigx = listenstimmen(L); anx = eigx[x] / (sum(eigx.values()) or 1.0)
                        d_ = (cl.get(x, 0.0) * ganz_ * anx - ca.get(x, 0.0) * al_.get((x,), 0)) / 61 * _Ab.ges_gewicht() * 5 * tg(x, 1)
                        w[x] += d_; CHANCE_LOG.append((x, "+".join(L), round(cl.get(x, 0.0), 2), round(ca.get(x, 0.0), 2), round(d_, 1)))
                    except Exception: pass
            if key: SCHL_AKTIV[kL] = key
            # 363 (Folgeauftrag zu v48, Punkt 2 b, Berichtigung nach dem Doc und 285, Messschalter KT_AUS=kopf_nein_alt). Die stärkste
            # Partei sagte nein, sobald ihre Summe mit dem alten Schlüssel unter 0 lag, bevor sie wie jedes Mitglied die fehlenden Plätze
            # verlangen konnte (285 nimmt niemanden aus). Jetzt verlangt sie zuerst, nein erst, wenn die Plätze die Lücke nicht schließen.
            # Vorbild Blau-Weiß 2019 bis 2020, Yesh Atid lag in Umfragen vor Gantz, die Liste blieb
            if not mensch(kopf_a) and w[kopf_a] + hv(kopf_a, kopf_a) < 0 and not (KOPF_FORDERT and key is not None and KOPF_ERST): nein.append(kopf_a)
            # Vorschlag zu Punkt 1 (Folgeauftrag zu v58, Frage FDL, Schalter KT_AN=verzicht_angebot). Doc Antreten oder verzichten,
            # „Liegt eine Partei klar unter der Hürde und macht ihr ein Partner aus dem eigenen Lager beim Ereignis Listen ein Angebot,
            # darf sie verzichten“. Der Code prüfte den Verzicht nur für Parteien, die nach den Runden allein stehen. Jetzt vergleicht
            # ein Mitglied der alten Liste, das allein klar unter der Hürde liegt (Chance zu scheitern ab 80 %, S), auf einer alten Liste,
            # die selbst wahrscheinlich scheitert (ab 50 %, S), die alte Liste mit
            # dem besten Verzicht (Ministeramt 20 mal Chance zu regieren, sichere Plätze 10, gegen 20 mal die eigene Chance an der
            # Hürde) wie zwei Angebote. Ist der Verzicht mehr wert, geht es. Ob ein Partner zusagt, entscheidet danach der Verzicht
            # beim Ereignis Listen wie bisher. Vorbild Yachad 2019 (Rückzug für UTJ, Otzma zur Liste mit dem Jüdischen Heim)
            if VERZICHT_ANGEBOT and not nein and pfall(listenstimmen(L)[0]) >= 0.5:   # nur wenn auch die alte Liste wahrscheinlich scheitert (S)
                for x in sorted(L, key=lambda y: V[y]):
                    if x == kopf_a and len(L) > 2: continue
                    if pfall(V[x], x) < 0.8 or mensch(x): continue
                    vz = [20 * (chance_reg((q, x)) if BLOCKCHANCE else pregier((q, x))) + 10 - 20 * (1 - pfall(V[x], x))
                          for q in P if q not in L and LAGER.get((q, x)) and BW.get((q, x), 0) >= 0 and pfall(V[q], q) < 0.2]
                    if vz and max(vz) > w[x] + hv(kopf_a, x):
                        VERZICHT_LOG.append(("+".join(L), x, round(float(max(vz)), 1), round(float(w[x] + hv(kopf_a, x)), 1)))
                        if _DBG_LISTE and any(q in _DBG_LISTE for q in L): print("DBG-LISTE verzicht statt alter Liste", "+".join(L), x, VERZICHT_LOG[-1], flush=True)
                        nein.append(x); break
            if _SPUR_YA and set(_GY) <= set(L): SPUR_GY.append(("alt", "+".join(L), {x: _rd(w[x]) for x in L}))   # ohne den verdeckten Wert, der Aufruf würde die Zufallsfolge ändern
            if _DBG_LISTE and any(q in _DBG_LISTE for q in L): print("DBG-LISTE alt", "+".join(L), "Kopf", kopf_a, "Werte", {x: round(w[x], 1) for x in L}, "Teilliste", {x: round(v, 1) for x, v in (teil.items() if len(L) > 2 else [])}, "Kopf nein" if nein else "", flush=True)
            # Vorschlag zu Entscheidung 8 (FU, Folgeauftrag zu v33, KT_AN=kopf_fordert). Das Doc sagt „jedes Mitglied“ und „wer“, der Code
            # nahm die stärkste Partei aus. Steht sie nach dem alten Schlüssel unter ihrer Umfrage, verlangt auch sie die Plätze
            # (Vorbild Ta'al 2019, Tibi mit der Umfrage in der Hand). Geber wie bei allen anderen, nie sie selbst
            _mit_kopf = KOPF_FORDERT and key is not None or mensch(kopf_a)
            for x in sorted((y for y in L if y != kopf_a or _mit_kopf), key=lambda y: -(eig_[y] / te_ - (key[y] if key else eig_[y] / te_))):
                if nein: break
                if mensch(x):
                    n_ = MN.alte_liste(x, L, key, eig_, erw, fr)
                    if n_ is None: nein.append(x); break
                    if not n_: continue
                schw = 5 if CH[x]["typ"] == "Strippenzieher" else 0
                v_ = w[x] + hv(kopf_a, x)
                fehlt = int(erw * (eig_[x] / te_ - key[x]) + 0.5) if key else 0
                if not mensch(x):
                    n_ = max(fehlt, int(math.ceil((schw - v_) / (PLATZ_W * tg(x, 1)))) if v_ < schw else 0)
                    # 175 (Pascal) niemand verlangt mehr, als er wert ist. Einen Platz mehr gibt es, wenn die anderen ihn für die Hürde brauchen
                    braucht = pfall(listenstimmen([y for y in L if y != x])[0]) > 0.5
                    n_ = min(n_, max(0, int(math.ceil(erw * eig_[x] / te_)) + (1 if braucht else 0) - int(erw * (key[x] if key else eig_[x] / te_))))
                    if v_ + PLATZ_W * tg(x, 1) * n_ < -15: nein.append(x); break
                if _DBG_LISTE and any(q in _DBG_LISTE for q in L): print("DBG-LISTE", "+".join(L), x, "Wert", round(w[x], 1), "mit Zufall", round(v_, 1), "fehlt", fehlt, "Plätze", n_, "Schlüssel", key and round(key[x], 3), "Umfrage", round(eig_[x] / te_, 3), flush=True)
                if n_ <= 0: continue
                geber = sorted((y for y in L if y != x and key and key[y] > eig_[y] / te_), key=lambda y: -(key[y] - eig_[y] / te_)) or ([kopf_a] if x != kopf_a else [])
                plan = {}; rest = n_
                for y in geber:
                    kann = int(max(0.0, w[y] + (hv(kopf_a, y) if y != kopf_a else 0)) / (PLATZ_W * tg(y, 1)))
                    if mensch(y): kann = rest if MN.plaetze_geben(y, x, L, rest) else 0
                    if key: kann = min(kann, int(erw * key[y]))
                    g_ = min(rest, kann)
                    if g_ > 0: plan[y] = g_; rest -= g_
                    if rest == 0: break
                if rest > 0 and mensch(x) and MN.alte_liste(x, L, key, eig_, erw, fr, abgelehnt=n_) is not None: continue
                if rest > 0:
                    if _DBG_LISTE and any(q in _DBG_LISTE for q in L): print("DBG-LISTE", "+".join(L), x, "geht, es fehlen", rest, "Plätze, Geber", {y: round(w[y], 1) for y in geber}, flush=True)
                    nein.append(x); break
                for y, g_ in plan.items():
                    w[y] -= PLATZ_W * tg(y, 1) * g_; w[x] += PLATZ_W * tg(x, 1) * g_
                    PLATZ_EXTRA[(kL, x)] = PLATZ_EXTRA.get((kL, x), 0) + g_; ZUGESTAENDNIS.setdefault((kL, x), []).append(("platz", y))
                    if key and erw > 0: key[y] -= g_ / erw; key[x] += g_ / erw
            SCHL_AKTIV.clear()
            if not nein:
                for x in L: listen.remove([x])
                listen.append(list(L)); form[tuple(sorted(L))] = fr; versucht.add(tuple(sorted(L)))
                if key: SCHL_NEU[kL] = dict(key)
                if log: print("alte Liste bleibt", "+".join(L))
                break
            if _SPUR_YA and set(_GY) <= set(L): SPUR_GY.append(("alt_nein", "+".join(L), nein[0]))
            weg.append(nein[0]); L = [x for x in L if x not in nein[:1]]   # wer nein sagt, geht, die übrigen prüfen neu (Ü)
        ALT_BILANZ.append(("+".join(sorted(alt)), len(L) > 1 and not weg, list(weg), [x for x in alt if x not in P]))
        # Änderung 177 (CG, Entscheidung von Pascal vom 8. Dezember 2026, Schalter KT_AUS=alte_liste_einmal). Eine alte Liste, bei der ein Mitglied nein gesagt
        # hat, ist in dieser Verhandlung gescheitert und wird in den offenen Runden nicht noch einmal in derselben Zusammensetzung
        # versucht, wie jede neue Liste, die abgelehnt wurde (versucht). Teillisten und Listen mit anderen Partnern bleiben möglich.
        # Vorbild Vereinte Liste 2019 (Ta'al ging im Streit um die Plätze, die vier fanden bis zum Stichtag nicht mehr zusammen), 2021
        # (Ra'am) und 2022 (Balad). Gegenprobe September 2019, zur nächsten Wahl ist die Viererliste eine neue Liste und entsteht wieder
        if weg and ALTE_LISTE_EINMAL: versucht.add(tuple(sorted(x for x in alt if x in P)))
    def _verzicht_runde(runde):
        # 397, ein Mitglied, für das der Verzicht mehr wert ist als seine Liste, verlässt sie (eins je Liste und Runde)
        for L in [L for L in listen if len(L) > 1]:
            kopf_v = max(L, key=lambda y: V[y]); fr_v = form.get(tuple(sorted(L)), True)
            for x in sorted(L, key=lambda y: V[y]):
                if mensch(x): continue
                e, q = verzicht_wert(x, L)
                if e is None: continue
                wl = summe(x, tuple(L), fr_v, None) + hv(kopf_v, x)
                if e > wl:
                    listen.remove(L); form.pop(tuple(sorted(L)), None); versucht.add(tuple(sorted(L)))
                    rest = [y for y in L if y != x]; listen.append(rest); listen.append([x])
                    if len(rest) > 1: form[tuple(sorted(rest))] = fr_v
                    VERZICHT_RUNDE_LOG.append((runde, "+".join(sorted(L)), x, round(float(e), 1), round(float(wl), 1), q))
                    if _DBG_LISTE and any(z in _DBG_LISTE for z in L): print("DBG-LISTE 397 verlässt Liste für Verzicht", VERZICHT_RUNDE_LOG[-1], flush=True)
                    break
    if NUR_ALTE: return listen, form
    for runde in range(3):
        if VERZICHT_RUNDE: _verzicht_runde(runde)
        angebote = []
        for L in listen:
            kopf = max(L, key=lambda x: V[x]); best = None
            if any(mensch(x) for x in L): continue   # der Spieler bietet selbst (MN.runde)
            for M in listen:
                if M is L: continue
                neu = tuple(L + M)
                # 505. Eine Partei mit Rat sucht von sich aus keine Liste mit Parteien ohne Rat, außer mit denen aus ihrer Fraktion
                if kopf in RAT_STRENG and any(q not in RAT_FUEHRUNG and q not in RAT_STRENG and q not in BUND.get(kopf, ()) for q in M): continue
                _sp = _SPUR_YA and set(_GY) <= set(neu)
                if tuple(sorted(neu)) in versucht:
                    if _sp: SPUR_GY.append(("versucht", runde, "+".join(L), "+".join(M)))
                    continue
                if _DBG_LISTE and any(q in _DBG_LISTE for q in neu) and not all(_au(x, neu, L, M) for x in neu): print("DBG-NEU", runde, "+".join(L), "bietet", "+".join(M), "ohne Auslöser", [x for x in neu if not _au(x, neu, L, M)], flush=True)
                if MN and any(mensch(x) for x in M):   # Angebot an einen Spieler, einen eigenen Auslöser braucht nur der Bieter
                    if not all(_au(x, neu, L, M) for x in neu if not mensch(x)): continue
                    for fr in (True, False):
                        w_c = {x: summe(x, neu, fr, None) for x in neu if not mensch(x)}
                        own = min(w_c[x] for x in L)
                        if own <= 0 or any(w_c[x] < -15 for x in w_c): continue
                        if best is None or own * 0.5 > best[0]: best = (own * 0.5, M, fr, w_c, kopf, w_c)   # wie wahrscheinlich ein Spieler ja sagt, weiß der Computer nicht, er rechnet mit der Hälfte (Vorschlag, S)
                    continue
                if not any(_au(x, neu, L, M) for x in neu): continue
                if _sp and not all(_au(x, neu, L, M) for x in neu): SPUR_GY.append(("ohne_ausloeser", runde, "+".join(L), "+".join(M), [x for x in neu if not _au(x, neu, L, M)]))
                if not all(_au(x, neu, L, M) for x in neu): continue   # v337 (61) jede Partei braucht einen eigenen Grund
                GRUND[tuple(sorted(neu))] = {x: _au(x, neu, L, M) for x in neu}   # nur Messung, für den Verlaufstest
                # 194 (Pascal) An der Hürde gehen alle lieber ohne gemeinsame Fraktion zusammen, außer sie liegen nahe beieinander
                lose = NAH and KOMMUNAL is None and any(pfall(V[x], x) > K('AUSL_HUERDE', 0.20) for x in neu) and not all(nah(x, y) for x, y in itertools.combinations(neu, 2))
                # Im Kampf um Platz 1 zählt für den Präsidenten nur eine gemeinsame Fraktion
                for fr in ((True,) if "Platz 1" in GRUND[tuple(sorted(neu))].values() else (True, False)):
                    werte = {x: summe(x, neu, fr, None) for x in neu}
                    own = min(werte[x] for x in L)
                    if _sp: SPUR_GY.append(("wert", runde, "+".join(L), "+".join(M), fr, {x: _rd(werte[x]) for x in neu}))
                    if _DBG_LISTE and any(q in _DBG_LISTE for q in neu): print("DBG-NEU", runde, "+".join(L), "bietet", "+".join(M), "Fraktion" if fr else "ohne", {x: round(float(werte[x]), 1) for x in neu}, "Spitze", {x: round(float(spitze_w(x)), 1) for x in neu} if SPITZE_AEMTER else "", flush=True)
                    if own <= 0: continue
                    voll = {x: summe(x, neu, fr, None, voll=True) for x in neu}
                    ch = 1.0
                    for x in M: ch *= 1 - dreieck_cdf(-15 - werte[x])
                    rang = min(voll[x] for x in L) if RANG_VOLL else own
                    if lose and fr: ch *= 0.5
                    if best is None or rang * ch > best[0]: best = (rang * ch, M, fr, werte, kopf, voll)
            if best: angebote.append((L,) + best[1:])
            if _SPUR_YA and any(x in _GY for x in L): SPUR_GY.append(("angebot", runde, "+".join(L), "+".join(best[1]) if best else None))
        # Antworten, mit einem Gegenangebot um einen Platz, dann nimmt jeder das beste Angebot an ihn
        annahme = []
        if MN:
            an_mich = [a for a in angebote if any(mensch(x) for x in a[1])]; angebote = [a for a in angebote if not any(mensch(x) for x in a[1])]
            for a in an_mich: versucht.add(tuple(sorted(a[0] + a[1])))
            annahme += yield ('runde', (runde, listen, an_mich, hv, versucht))
        for L, M, fr, werte, kopf, voll in angebote:
            neu = tuple(L + M); versucht.add(tuple(sorted(neu)))
            antw = {}; wert_m = []
            for x in M:
                v = werte[x] + hv(kopf, x)
                schwelle = 5 if CH[x]["typ"] == "Strippenzieher" else 0
                if VERZICHT_RUNDE and len(M) == 1:   # 397, der Verzicht ist das Vergleichsangebot
                    e_, q_ = verzicht_wert(x, L)
                    if e_ is not None: schwelle = max(schwelle, e_)
                if v < schwelle:
                    # Ein Gegenangebot wird gemacht, wenn es die Lücke schließen kann (Entscheidung vom 5. Dezember 2026). Vorher gab
                    # es eins nur von −15 bis 0. Schließen die Zugeständnisse die Lücke nicht, bleibt es beim Nein und nichts wird gebucht
                    v0_ = v; fr0_ = fr; zug_ = []
                    # v338 (Lücke 270, Doc Antwort) das Gegenangebot verlangt mehr Plätze, die Spitze, eine Rotation an der Spitze der
                    # Liste oder im Amt des Ministerpräsidenten, eine Liste ohne statt mit Fraktion oder eine Zusage, bis zu 2 Runden wie
                    # in Block 1. Je Runde das Zugeständnis, das x am meisten bringt, solange der Geber nicht unter 0 fällt
                    leiter = max(neu, key=lambda y: V[y]); kneu = tuple(sorted(neu))
                    chance_r = chance_reg(neu) if BLOCKCHANCE else pregier(neu)
                    # 327 (Pascal) auch der Wechsel im Amt lebt von der Aussicht auf Platz 1. Es gibt ihn nur einmal je Liste, nach dem Ersten und
                    # dem Zweiten geht jeder Weitere leer aus, Ressorts bekäme er auch als eigener Partner. Eine feste Obergrenze gibt es nicht
                    if AUSSICHT and KOMMUNAL is None: chance_r = max(chance_r, 0.5 * p1_weit(neu))
                    rot_weg = AUSSICHT and wechsel(neu) is not None or AUSSICHT and any(art_ == "rot_mp" and set(k_[0]) < set(neu) for k_, l_ in ZUGESTAENDNIS.items() for art_, _g in l_)
                    def gw(y): return 3 if CH[y]["typ"] == "Egoist" else tg(y, 1)
                    w_ = dict(werte); erhalten = set()
                    for _r in range(2):
                        opts = []
                        if min(w_[y] for y in L) - PLATZ_W * tg(kopf, 1) >= 0: opts.append((PLATZ_W * tg(x, 1), "platz", kopf, PLATZ_W * tg(kopf, 1)))
                        if x != leiter and "--ohnerotation" not in sys.argv and "rot_mp" not in erhalten and not rot_weg and KOMMUNAL is None:
                            # Rotation im Amt des Ministerpräsidenten, wer sie gibt, verliert dasselbe
                            opts.append((20 * chance_r * gw(x), "rot_mp", leiter, 20 * chance_r * gw(leiter)))
                        if x != leiter and "spitze" not in erhalten:
                            k_sp_rot = 20 * (1 - pfall(V[leiter], leiter)) * gw(leiter)   # Rotation der Spitze wie im Doc
                            k_sp = spitze_w(leiter) * (1 - pfall(V[leiter], leiter)) if SPITZE_AEMTER else k_sp_rot
                            g_sp = spitze_w(x) * (1 - pfall(V[x], x)) if SPITZE_AEMTER else K('SPITZE', 20) * (1 - pfall(V[x], x)) * gw(x)
                            if _PLATZ1:   # Frage EH, mit der Spitze wechselt auch der Wert von Platz 1
                                vx_ = listenstimmen(list(neu))[0]; c1_l = prang(vx_, [V[z] for z in P if z not in neu])[0]
                                g_sp += max(0.0, c1_l - prang(V[x], [V[z] for z in P if z != x])[0]) * K('SPITZE', 20) * gw(x)
                                k_sp += max(0.0, c1_l - prang(V[leiter], [V[z] for z in P if z != leiter])[0]) * K('SPITZE', 20) * gw(leiter)
                            opts.append((g_sp, "spitze", leiter, k_sp))
                            if "rot_spitze" not in erhalten and KOMMUNAL is None: opts.append((0.4 * K('SPITZE', 20) * (1 - pfall(V[x], x)) * gw(x), "rot_spitze", leiter, 0.4 * k_sp_rot))
                        if "form" not in erhalten:
                            d_x = summe(x, neu, not fr, None) - summe(x, neu, fr, None); d_k = summe(kopf, neu, not fr, None) - summe(kopf, neu, fr, None)
                            if d_x > 0: opts.append((d_x, "form", kopf, max(0.0, -d_k)))
                        if "zusage" not in erhalten and (KOMMUNAL is None or KOMMUNAL["stadt"]): opts.append((10 * chance_r * tg(x, 1), "zusage", kopf, 10 * chance_r * tg(kopf, 1)))
                        opts = [o for o in opts if o[0] > 0 and (o[2] not in w_ or w_[o[2]] - o[3] >= 0)]
                        if not opts or v >= schwelle: break
                        g_, art, geber, kost = max(opts)
                        v += g_; erhalten.add(art)
                        if geber in w_: w_[geber] -= kost
                        zug_.append((art, geber))
                        if art == "form": fr = not fr
                    if v >= schwelle:
                        for art, geber in zug_:
                            ZUGESTAENDNIS.setdefault((kneu, x), []).append((art, geber))
                            if art == "platz": PLATZ_EXTRA[(kneu, x)] = PLATZ_EXTRA.get((kneu, x), 0) + 1   # v338 (Lücke 51) gesicherter Platz
                        werte = w_
                    else: v = v0_; fr = fr0_
                elif "--poker" in sys.argv and v >= schwelle and tg(x, 1) >= 1.5 and min(werte[y] for y in L) > 0 \
                        and pfall(listenstimmen(L)[0]) > 0.05:   # v338 (Lücke 272) nur, wenn ohne ihn die Hürde der Liste nicht sicher ist
                    # Pokern (S): L braucht x für die Hürde, x verlangt Platz oder Rotation, der Kopf rechnet Erwartungswert
                    PST["pokert"] += 1
                    leiter = max(neu, key=lambda y: V[y]); chance_r = chance_reg(neu) if BLOCKCHANCE else pregier(neu)
                    preis = PLATZ_W * tg(kopf, 1)
                    own = min(werte[y] for y in L)
                    p_echt = dreieck_cdf(schwelle - werte[x])
                    if own - preis >= 0 and own - preis > (1 - p_echt) * own:
                        PST["bekommt"] += 1; werte = dict(werte); werte[kopf] = werte.get(kopf, 0) - preis
                        POKER_GROLL.append((kopf, x))   # v338 (Lücke 59) der Verhandler gibt nach, +15 gegen den Pokernden
                        PLATZ_EXTRA[(tuple(sorted(neu)), x)] = PLATZ_EXTRA.get((tuple(sorted(neu)), x), 0) + 1   # v338 (Lücke 272) Preis im Listenschlüssel
                    else:
                        PST["nein"] += 1
                antw[x] = "ja" if v >= schwelle else "nein"; wert_m.append((voll[x] if RANG_VOLL else werte[x]) + hv(kopf, x))
            if log: print("Runde", runde + 1, "+".join(L), "->", "+".join(M), "Fraktion" if fr else "ohne Fraktion", antw)
            if _SPUR_YA and set(_GY) <= set(neu): SPUR_GY.append(("antwort", runde, "+".join(L), "+".join(M), dict(antw), [[x_] + list(z) for x_ in M for z in ZUGESTAENDNIS.get((tuple(sorted(neu)), x_), [])]))
            if all(a == "ja" for a in antw.values()):
                # Vorschlag Robustheitstest, wer um denselben Partner konkurriert, bessert nach (Plätze, Rotation), bis zum eigenen Wert 0
                bonus = 0.0
                if "--bieten" in sys.argv:
                    rest = max(0.0, min(werte[y] for y in L))
                    xm = min(M, key=lambda y: werte[y])
                    bonus = rest * tg(xm, 1) / tg(kopf, 1)
                annahme.append((min(wert_m) + bonus, L, M, fr))
        # v338 (Abweichung 30, Doc Versteigerung) werben mehrere Listen um denselben Partner und wollen nicht selbst zusammen, bieten sie
        # gegeneinander. Jeder bessert nach, bis er selbst bei 0 steht, der Partner nimmt das beste Angebot, der Gewinner gibt nur so
        # viel, wie es braucht, den Zweiten zu schlagen (als Plätze gebucht, je Platz 5 mal Ämtergewicht, Ü). Wollen die Bieter auch
        # miteinander, wird daraus eine Liste zu dritt
        je_partner = defaultdict(list)
        for a in annahme: je_partner[id(a[2])].append(a)
        neu_annahme = []; zu_dritt = []
        for lst in je_partner.values():
            if len(lst) < 2: neu_annahme += lst; continue
            M = lst[0][2]; xm = min(M, key=lambda y: V[y])
            gebote = []
            for v, L, M_, fr in lst:
                kopf_b = max(L, key=lambda y: V[y])
                rest = max(0.0, min(summe(y, tuple(L + M_), fr, None) for y in L)) if not any(mensch(y) for y in L) else 0.0   # ein Spieler bessert selbst nach
                gebote.append((v + rest * tg(xm, 1) / max(0.1, tg(kopf_b, 1)), v, L, M_, fr))
            gebote.sort(key=lambda g: -g[0])
            for dabei in [g for g in gebote if any(mensch(y) for y in g[2])]:   # 485 der Spieler bessert nach, bevor der Partner entscheidet (Doc Versteigerung, Spieler)
                for n_ in range(3):
                    rest_ = max(g[0] for g in gebote if g is not dabei)
                    if dabei[0] > rest_: break
                    plus = yield ("nachbessern", (dabei[2], dabei[3], dabei[4], n_))
                    if not plus: break
                    neu_ = (dabei[0] + plus, dabei[1] + plus) + dabei[2:]; gebote[gebote.index(dabei)] = neu_; dabei = neu_
            gebote.sort(key=lambda g: -g[0])
            (g1, v1, L1, M1, fr1), (g2, v2, L2, M2, fr2) = gebote[0], gebote[1]
            drei = tuple(L1 + L2 + M1)
            # 483 Die Bieter müssen auch miteinander wollen (Doc Versteigerung), also jede Partei zu jeder anderen passen. Vorher zählte nur die
            # Summe, so kamen Yesh Atid und Zehut über die Partei von Gantz auf eine Liste. 215 Wer in Not ist, braucht wenigstens eine nahe
            # Partei auf der Liste (Vereinte Liste 2015), vorher wurde bei ihm gar nichts geprüft (Kulanu mit Jüdischem Heim, Tkuma und Otzma)
            if passen(drei) and (not NAH or all(_au(y, drei, T, [z for z in drei if z not in T]) or not sicher([y]) and any(redet(y, z) for z in drei if z != y) for T in (L1, L2, M1) for y in T)) and not any(mensch(y) for y in drei) and len(drei) <= 4 and not (ALTE_LISTE_EINMAL and tuple(sorted(drei)) in versucht) and all(summe(y, drei, fr1, None) >= 0 for y in drei):
                zu_dritt.append((L1, L2, M1, fr1)); continue
            preis = max(0.0, g2 - v1)
            n_pl = int(round(preis / (PLATZ_W * tg(xm, 1)))) if preis > 0 else 0
            if n_pl: PLATZ_EXTRA[(tuple(sorted(L1 + M1)), xm)] = PLATZ_EXTRA.get((tuple(sorted(L1 + M1)), xm), 0) + n_pl
            neu_annahme.append((v1 + preis, L1, M1, fr1))
        if _SPUR_YA:
            for lst in je_partner.values():
                if len(lst) >= 2 and any(x in _GY for a in lst for x in a[1] + a[2]): SPUR_GY.append(("versteigerung", runde, ["+".join(a[1]) + ">" + "+".join(a[2]) for a in lst]))
        annahme = neu_annahme
        for L1, L2, M1, fr1 in zu_dritt:
            if L1 in listen and L2 in listen and M1 in listen:
                listen.remove(L1); listen.remove(L2); listen.remove(M1); neu3 = L1 + L2 + M1; listen.append(neu3); form[tuple(sorted(neu3))] = fr1
                versucht.add(tuple(sorted(neu3)))
        vergeben = set()
        zugesagt_ = set(getattr(MN, "kette", None) or ())   # 15 wer für eine größere Liste schon zugesagt hat, geht vor
        for v, L, M, fr in sorted(annahme, key=lambda x: (tuple(sorted(x[1] + x[2])) not in zugesagt_, -x[0])):
            if id(L) in vergeben or id(M) in vergeben or L not in listen or M not in listen: continue
            vergeben |= {id(L), id(M)}
            listen.remove(L); listen.remove(M); neu = L + M; listen.append(neu); form[tuple(sorted(neu))] = fr; B_gerissen = False
            for M2, fr2, p2 in (MN.steht(neu) if MN else ()):   # 462 weitere Partner des Spielers aus derselben Runde
                if id(M2) in vergeben or M2 not in listen or B_gerissen: B_gerissen = True; MN.weg(p2, M2); continue   # sie sagten für die ganze Liste zu
                vergeben.add(id(M2)); listen.remove(neu); listen.remove(M2); form.pop(tuple(sorted(neu)), None); neu = neu + M2; listen.append(neu); form[tuple(sorted(neu))] = fr2
            if log: print("   steht", "+".join(neu))
            if _SPUR_YA and any(x in _GY for x in neu): SPUR_GY.append(("steht", runde, "+".join(neu)))
        # 393 (Entscheidung Pascal, Nachtrag 2 zu Folgeauftrag zu v58, Ergänzung zu Antreten oder verzichten, Schalter KT_AN=liste_huerde,
        # Wert S 0,8). Was für eine Partei allein gilt, die klar unter der Hürde liegt, gilt genauso für die Mitglieder einer Liste, die
        # klar unter der Hürde liegt (Chance zu scheitern ab 80 %, gemessen an der Liste). Geprüft wird nach jeder Runde, für alte und neue
        # Listen. Die Mitglieder verlassen die Liste und suchen in den übrigen Runden ein anderes Angebot oder machen selbst eins (Vorbild
        # Otzma 2019 mit Jüdischem Heim und Tkuma). Dieselbe Liste wird nicht noch einmal versucht. Wer nach der letzten Runde allein klar
        # unter der Hürde steht, verzichtet gegen eine Zusage oder löst sich auf wie bisher (kern/buendnis.py, Vorbilder Yachad März 2019,
        # Zehut September 2019, Hatnua Februar 2019, Telem 2021). Ein Mitglied allein hat nie mehr Stimmen als seine Liste, deshalb liegt
        # nach dem Austritt auch jedes übrige Mitglied klar unter der Hürde (Chance der übrigen neu gerechnet)
        if LISTE_HUERDE:
            for L in [L for L in listen if len(L) > 1]:
                gs_ = listenstimmen(L)[0]
                if pfall(gs_) < LISTE_HUERDE_GRENZE or any(mensch(x) for x in L): continue
                listen.remove(L); form.pop(tuple(sorted(L)), None); versucht.add(tuple(sorted(L)))
                for x in L: listen.append([x])
                HUERDE_LOG.append((runde, "+".join(sorted(L)), round(float(gs_), 2), round(float(pfall(gs_)), 2)))
                if _DBG_LISTE and any(q in _DBG_LISTE for q in L): print("DBG-LISTE klar unter der Hürde, Liste löst sich", runde, HUERDE_LOG[-1], flush=True)
    if MN:
        if BUND: MN.mitgehen(listen, form)
        MN.fertig(listen, form)
    if VERZICHT_RUNDE: _verzicht_runde(3)   # nach der letzten Runde, wer geht, verzichtet beim Ereignis Listen oder löst sich auf
    for L in listen:   # 328 die Abrede über den Wechsel im Amt gilt als Zusage
        ws_ = wechsel(L); k_ = tuple(sorted(L))
        if ws_ and not any(a_ == "rot_mp" for (kk_, _x), l_ in ZUGESTAENDNIS.items() if kk_ == k_ for a_, _g in l_): ZUGESTAENDNIS.setdefault((k_, ws_[1]), []).append(("rot_mp", ws_[0]))
    return listen, form

def stimmteilung(listen):
    """Nach höchstem gegenseitigem Beziehungswert, höchstens ein Partner, Listen mit sicherer Hürde zuerst."""
    ges = {tuple(L): listenstimmen(L)[0] for L in listen}
    # Arbeitsliste v18, Punkt 2 (Doc-Änderung 138). Das Doc verlangt nur, dass beide die Hürde schaffen, das entscheidet sich bei der
    # Zählung (ein Abkommen mit einer gescheiterten Liste gilt nicht). Der Code ließ nur Listen zu, die zu 95 % sicher über der Hürde
    # lagen, also ab etwa 5,9 %. Shas, UTJ, Yisrael Beiteinu und Meretz hatten so 2015 nie ein Abkommen, echt hatten alle vier eines.
    # Jetzt reicht es, dass eine Liste die Hürde eher schafft als nicht. Schalter KT_AUS=abkommen_sicher
    import os as _osb
    # 228 (Pascal) eine unsichere Hürde ist kein Nein, ein geplatztes Abkommen schadet niemandem. Zuerst finden sich die sicheren Listen,
    # danach nimmt, wer übrig ist, lieber ein unsicheres Abkommen als keins
    sicher = [L for L in ges if pfall(ges[L]) < 0.5]; unsicher = [L for L in ges if L not in sicher]
    def bwl(A, B): return sum(V[a] * V[b] * BW[(a, b)] for a in A for b in B) / (sum(V[a] for a in A) * sum(V[b] for b in B))
    paare = []; frei = set(sicher)
    while True:
        # v338 (Abweichung 85) bei einer gemeinsamen Liste müssen alle Teile zustimmen, jeder Teil hat zur anderen Liste einen
        # positiven Beziehungswert (nach Stimmen gemittelt)
        def alle(A, B): return all(sum(V[b] * BW[(a, b)] for b in B) / sum(V[b] for b in B) > 0 for a in A)
        cand = [(min(bwl(A, B), bwl(B, A)), A, B) for A in frei for B in frei if A < B and alle(A, B) and alle(B, A)]
        cand = [c for c in cand if c[0] > 0]
        if not cand:
            if not unsicher: break
            frei |= set(unsicher); unsicher = []; continue
        # beide wollen einander, also gegenseitig der beste
        c = max(cand)
        _, A, B = c; paare.append((A, B)); frei -= {A, B}
    return paare

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    print({p: round(pfall(V[p], p), 2) for p in P if pfall(V[p], p) > 0.01})
    ereignis(0, log=True)
    erg = Counter(); formen = Counter(); stl = Counter(); aufl = Counter()
    for i in range(N):
        listen, form = ereignis(i)
        for L in listen:
            if len(L) > 1:
                k = "+".join(sorted(L)); erg[k] += 1; formen[(k, "mit" if form[tuple(sorted(L))] else "ohne")] += 1
        # Auflösung (v196), allein und klar unter der Hürde, Chance zu scheitern ab 80 % (S)
        weg = [L for L in listen if len(L) == 1 and pfall(V[L[0]], L[0]) >= 0.8]
        for L in weg: aufl[L[0]] += 1
        listen = [L for L in listen if L not in weg]
        for A, B in stimmteilung(listen): stl["+".join(A) + " / " + "+".join(B)] += 1
    print("Listen", erg.most_common(12))
    print("Form", formen.most_common(12))
    print("Stimmteilung", stl.most_common(8))
    print("Auflösung", aufl.most_common())
