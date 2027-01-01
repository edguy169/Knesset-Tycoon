"""v338 (Lücke 9) Anschluss, Fusion, Verzicht gegen Zusage und Auflösung (Doc Verhandlungen zwischen Parteien, Dynamisches
Parteiensystem, Antreten oder verzichten). Vereinfachungen mit Ü, Schätzwerte mit S.
Ü insgesamt: eine Partei, die aufgeht oder sich auflöst, bleibt als ruhende Partei im Wählermodell (Ausgangswert −50, also
ohne Wähler) und in der Wahlstatistik. Die Fraktionen in der Knesset bleiben bis zur nächsten Wahl, wie sie sind. Der Name
bei der Fusion folgt der Chance aus dem Doc (Abweichung 9), der Typ wird nach jeder Fusion neu bestimmt."""
import os, sys
import numpy as np
from . import waehler as W, listen as LI
from .regierung import _V
from . import spieler as SP
A = sys.modules["abgeleitet"]; B = LI._B
RUHEND = set()
AUS = -50.0
GEFAHR = 0.10   # (S) Chance, an der Hürde zu scheitern, ab der eine Partei Anschluss oder Fusion sucht (Befund 115)

def _sitze_umfrage(s, V):
    """Sitze je Partei im Schnitt der letzten 3 öffentlichen Umfragen. Gemeinsame Listen werden nach den Anteilen der Parteien geteilt (Ü)."""
    um = (getattr(s, "umfragen", None) or [])[-3:]
    if not um: return {}
    listen = getattr(s, "listen", None) or W._START_LISTEN
    out = {}
    for _, sitze in um:
        for L, n in sitze.items():
            ps = listen.get(L, [L]); tot = sum(V.get(p, 0) for p in ps) or 1
            for p in ps: out[p] = out.get(p, 0.0) + n * V.get(p, 0) / tot / len(um)
    return out

def verlust(s, V):
    """Bedeutungsverlust, an der Hürde gescheitert oder in Wahl oder Umfragen mindestens die Hälfte der Sitze von zwei Wahlen vorher verloren (S)."""
    h = getattr(s, "sitze_hist", None) or []
    gescheitert = getattr(s, "gescheitert", set())
    if len(h) < 2: return {p for p in gescheitert if p not in RUHEND and V.get(p, 0) >= 0.3}   # (S) Bezug erst ab der zweiten Wahl im Spiel
    ref = h[-2]
    letzte = h[-1]; um = _sitze_umfrage(s, V); out = set()
    for p in W.PARTEIEN:
        if p in RUHEND or V.get(p, 0) < 0.3: continue
        if p in gescheitert: out.add(p); continue
        listen = getattr(s, "listen", None) or W._START_LISTEN
        if any(p in ps and len(ps) > 1 for ps in listen.values()): continue   # (Ü) auf einer gemeinsamen Liste trägt die Liste
        r = ref.get(p, 0)
        if r >= 2 and min(letzte.get(p, r), um.get(p, r)) <= r / 2: out.add(p)
    return out

def _wert(p, q, art, voll=False, klein=None):
    """Summe von p für Anschluss oder Fusion mit q, wie eine gemeinsame Liste mit Fraktion, Inhalte doppelt (Doc), dazu die Zusage
    beim Anschluss, Ministeramt +20 mal Chance zu regieren und sichere Plätze +10. Gegen das Alleinbleiben zählen Inhalte,
    Beziehungswert und Lager nur als Kosten, unter den Partnern entscheidet die volle Summe (Doc, wie bei Listen)."""
    alt = sys.argv; sys.argv = ["block3.py", "1"] + LI.REGELN; B.INH_FAKTOR = 2.0
    try:
        L = (p, q) if B.V[p] >= B.V[q] else (q, p)
        v = B.summe(p, L, True, None, voll=voll)
        if v <= -900: return v
        kl = B.V[p] < B.V[q] if klein is None else p == klein   # 134 wer in wem aufgeht, kann gewählt sein
        if art == "anschluss" and kl: v += (20 * (B.chance_reg(L) if B.BLOCKCHANCE else B.pregier(L)) + 10) * B.tg(p, 1)   # v338 (Abweichung 9) Chance aus Block und Empfehlung, mal Ämtergewicht des Typs (Doc Gewichte, Entscheidung vom 4. Dezember 2026)
        # FAS (Folgeauftrag zu v40, Punkt 2 c, von Pascal entschieden am 15. Dezember 2026, Standard, 322). Beim Anschluss bleibt der Chef der
        # größeren Partei Chef (Doc Anschluss, Zeile Chef), der Chef der kleineren verliert die Spitze. Ihr Wert wie bei der Gründung
        # (Doc Gründung, Abwägung, „die Spitze mit +20 mal Ämtergewicht, beim Egoisten dreifach“). Die Zusage des Ministeramts bleibt
        if SPITZE_PREIS and art == "anschluss" and kl:
            v -= 20 * B.tg(p, 1) * (3 if (B.CH.get(p) or {}).get("typ") == "Egoist" else 1)
        return v + mitgift(p, q)
    finally: sys.argv = alt; B.INH_FAKTOR = 1.0

AMT_WERT = 2.5; AMT_HOECHST = 25.0; FRAKTION_WERT = 10.0
def mitgift(p, q):
    """232, 134 (Pascal) Was für p noch dafür spricht, mit q zusammenzugehen. Die Posten, die q heute in der Regierung hat, nach ihrem Gewicht (halb so
    viel wie in Koalitionsverhandlungen, geteilt wird ja), und eine schon bestehende gemeinsame Fraktion (halb so viel wie ein Ministeramt)."""
    from .regierung import _V
    from .politiker import FRAKTION_DER_PARTEI as FP
    from . import finanzen as FI
    s = FI._S[0]; r = getattr(s, "regierung", None) or {}; fp, fq = FP.get(p), FP.get(q); x = 0.0
    if fp and fp == fq: return FRAKTION_WERT
    if fq in (r.get("koalition") or ()) and not r.get("uebergang"):
        x = sum(_V.GEWICHT.get(k, 1) for k, h in (r.get("ressorts") or {}).items() if h == fq) + (4 if r["koalition"][0] == fq else 2 if (getattr(s, "rotation", None) or {}).get("zweiter") == fq else 0)
    return min(AMT_HOECHST, AMT_WERT * x * B.tg(p, 1))
FERN = {"pragmatisch": 50, "prinzipientreu": 35, "kompromisslos": 25}
def zu_fern(p, q, art, klein=None):
    """224 (Pascal) Wer in einer anderen Partei aufgeht, will sie inhaltlich nahe haben, Kompromisslose am nächsten. Geprüft auf seinen wichtigen
    Feldern, beim Anschluss nur für den, der aufgeht, bei der Fusion für beide."""
    for x in ((p, q) if art == "fusion" else (klein or p,)):
        g = FERN.get((B.CH.get(x) or {}).get("anteil"), 35)
        if any(abs(B.POS[p][a] - B.POS[q][a]) > g for a in "WRSFN" if B.w(x, a) >= (3 if g == 50 else 2)): return True
    return False

EIGEN_TYP = {"Egoist": 1.5, "Volkstribun": 1.5, "Überzeugter": 1.5, "Karrierist": 0.5}   # übrige Typen 1,0 (S)
WAHLKAMPF_KOSTEN = 15   # Kosten, allein klar unter der Hürde anzutreten, in Punkten der Summe (S), doppelt, wenn die Kasse im Minus ist
CHEFSACHE = float(os.environ.get("KT_CHEFSACHE", "25"))
EIGENE_WAEHLER = "eigene_waehler" not in (os.environ.get("KT_AUS") or "").split(",")   # 312, Messschalter
def bindung_waehler(p):
    """312 (Eichrunde 1.2, Ziel a, Berichtigung) Wie fest die eigenen Wähler einer Partei an ihr hängen, 0 bis 1. Vorher zählte der Schnitt des ganzen
    Milieus. Otzma, deren Wähler zu den treuesten gehören, aber nur wenige sind, galt damit als Partei ohne Anhang und löste sich in über der
    Hälfte der Läufe auf. Echt trat sie seit 2013 immer wieder an, auch ohne Aussicht."""
    R = W.M.R
    if R is None or p not in W.PARTEIEN or R.get("share_PF") is None or R["share_PF"].shape[2] != len(W.PARTEIEN): return 0.0
    j = W.PARTEIEN.index(p); gl = W._WN.gewicht_land(); t = x = 0.0
    for m in W.MIL:
        fl = W.fl_werte(m, p); ge = W.fl_gewicht(m)
        for i, a in enumerate(W._mm.ANT):
            v = gl[m] * ge[i] * np.asarray(R["share_PF"][W.GRUPPEN.index((m, a)), :ge.shape[1], j], float)
            t += float(v.sum()); x += float((v * fl[i]).sum())
    return x / t if t > 1e-9 else 0.0
def eigenstaendigkeit(s, p):
    """Wert der Eigenständigkeit (von Pascal entschieden, 5. Dezember 2026). Wer sich anschließt, fusioniert oder auflöst, gibt Name,
    Bindung der Wähler, Mitglieder und spätere Chancen auf. 10 plus 40 mal die stärkste Bindung eines Milieus an die Partei, mal dem
    Typ des Chefs (Egoist, Volkstribun und Überzeugter 1,5, Karrierist 0,5, sonst 1, S). Gemeinsame Liste und Verzicht für eine
    Wahl kosten ihn nicht."""
    from . import politiker as PO
    b = max([float(W.VG[i]) for i, (m, x) in enumerate(W.PAARE) if x == p] or [0.0])
    if EIGENE_WAEHLER and W._WN.AN: b = max(b, bindung_waehler(p))
    ch = PO.chef(s, p)
    if A.TYP.get(p) == "Personen": b = 0.0   # 209 bei einer Personenpartei zählt, was der Chef davon hat, die Partei ist Verhandlungsmasse
    # 222 (Pascal) jede Wahl ohne eigene Kandidatur halbiert den Wert, eine eigene Kandidatur stellt ihn wieder her
    # 273 (Pascal, 31. Dezember 2026, wer Geltung braucht und durch den Anschluss nicht viel gewinnt, bleibt lieber Chef seiner eigenen Truppe) Mit den
    # Wahlen auf fremden Listen verblasst nur die Marke. Selbst Chef zu sein zählt weiter voll, 10, beim Egoisten und Volkstribun 25 (S)
    tf = EIGEN_TYP.get(ch["typ"], 1.0) if ch else 1.0; chefsache = CHEFSACHE if ch and ch["typ"] in ("Egoist", "Volkstribun") else 10.0
    return tf * (chefsache + (40 * b + beste_wahl(s, p)) * 0.5 ** (getattr(s, "ohne_antritt", None) or {}).get(p, 0))

EIGEN_BESTE = "eigen_beste" not in (os.environ.get("KT_AUS") or "").split(",")
def beste_wahl(s, p):
    """347 (FBP, von Pascal entschieden am 16. Dezember 2026, nur als Absicherung). Der Wert der Eigenständigkeit zählt zusätzlich
    die Sitze der Partei bei ihrer besten Knessetwahl der letzten 10 Jahre, je Sitz 1 (S). Bezug sind die Wahlen im Spiel ab der
    Startwahl 2015. Messschalter KT_AUS=eigen_beste."""
    if not EIGEN_BESTE: return 0.0
    h = getattr(s, "sitze_hist", None) or []; d = getattr(s, "sitze_hist_datum", None) or []
    import datetime as _dt
    grenze = s.datum - _dt.timedelta(days=3652)
    if len(d) == len(h): werte = [x.get(p, 0) for x, t in zip(h, d) if t >= grenze]
    else: werte = [x.get(p, 0) for x in h]
    return float(max(werte or [0]))

def _liste_wert(q, p):
    """Summe von q für eine gemeinsame Liste mit p (Block 3), ohne die doppelten Inhalte von Anschluss und Fusion."""
    alt = sys.argv; sys.argv = ["block3.py", "1"] + LI.REGELN
    try:
        L = (q, p) if B.V[q] >= B.V[p] else (p, q)
        return B.summe(q, L, True, None)
    finally: sys.argv = alt

def statt_liste(s, p, q):
    """273 (Pascal, 31. Dezember 2026) Solange eine gemeinsame Liste mit Fraktion auch geht, behält jeder seine Extrawurst. Ein Anschluss oder eine
    Fusion muss dann mehr bringen als diese Liste. Sie geht, wenn beide schon zusammen auf einer stehen oder beide sie wollen. Eine große
    Partei, die keine Liste braucht (der Likud mit Kulanu), bietet sie auch nicht an, dann bleibt nur der Anschluss."""
    zus = any(p in ps and q in ps for ps in (getattr(s, "listen", None) or {}).values())
    alt = sys.argv; sys.argv = ["block3.py", "1"] + LI.REGELN
    try: will = zus or (B.ausloeser(p, [q]) is not None and B.ausloeser(q, [p]) is not None)
    finally: sys.argv = alt
    if not will: return 0.0
    x, y = _liste_wert(p, q), _liste_wert(q, p)
    return max(0.0, x) if zus or (x >= 0 and y >= 0) else 0.0

# FAT (Folgeauftrag zu v40, Punkt 4 c, erster Weg, von Pascal entschieden am 15. Dezember 2026, Standard, 320). Bedeutungsverlust wie der Auslöser
# Hürde beim Ereignis Listen erst ab 20 % Chance zu scheitern. Befund 115 meinte mit 10 % etwa 4,3 % Umfrage (damals SD 0,8), mit der
# Unsicherheit aus zwei Teilen (5. Dezember 2026) liegt dieselbe Umfrage bei etwa 20 %
NOT_20 = "not_20" not in (__import__("os").environ.get("KT_AUS") or "").split(",")   # FAT ja (Pascal 15. Dezember 2026, 320), Messschalter KT_AUS=not_20
# Frage FAU (zweiter Weg, Vorschlag, von Pascal abgelehnt am 15. Dezember 2026, Schalter bleibt aus, KT_AN=not_bindung). Die Bewegung bis zur Wahl schrumpft mit der stärksten Bindung
# eines Milieus an die Partei (mal 1 minus Bindung), eine Stammwählerschaft schwankt weniger. Der Messfehler der eigenen Umfrage bleibt
NOT_BINDUNG = "not_bindung" in (__import__("os").environ.get("KT_AN") or "").split(",")
def _gefahr(x, V): return 0.20 if NOT_20 else GEFAHR
def _bindung(x): return max([float(W.VG[i]) for i, (m, y) in enumerate(W.PAARE) if y == x] or [0.0])
def _pf(x, v):
    """Chance zu scheitern für Anschluss und Fusion, mit FAU die Bewegung nach der Bindung."""
    if not NOT_BINDUNG: return B.pfall(v, x)
    import math
    a = min(0.99, max(0.0005, v / 100)); bew = B.BEWEG_P.get(x, B.BEWEGUNG) * max(0.0, 1.0 - _bindung(x))
    sd = math.hypot(140 * math.sqrt(a * (1 - a) / B.BEFRAGTE), bew)
    return 0.5 * (1 + math.erf((B.HUERDE - v) / (sd * math.sqrt(2))))

_DBG_B = bool(__import__("os").environ.get("KT_DBG_BUEND"))
_DBG_A = bool(__import__("os").environ.get("KT_DBG_ANSCHL"))
_DBG_NOT = __import__("os").environ.get("KT_DBG_NOT")
_VORPRUEF = "buendnis_vorpruefung" not in (__import__("os").environ.get("KT_AUS") or "").split(",")
VORPRUEF_MARGE = 30.0
SPITZE_PREIS = "spitze_preis" not in (__import__("os").environ.get("KT_AUS") or "").split(",")   # FAS ja (322), Messschalter KT_AUS=spitze_preis
EIGENKERN = "anschluss_eigenkern" not in (__import__("os").environ.get("KT_AUS") or "").split(",")   # FAR ja (321), Messschalter KT_AUS=anschluss_eigenkern
GESPRAECH_NOT = "anschluss_gespraech" not in (__import__("os").environ.get("KT_AUS") or "").split(",")   # 309
def pruefen(s):
    """Alle 4 Wochen. Wer an Bedeutung verloren hat, sucht den Anschluss an eine größere Partei, verlieren beide, fusionieren sie.
    Die angefragte Partei braucht keinen Auslöser, nur einen Vorteil. Ein verdeckter Wert je Paar wie beim Ereignis Listen."""
    from . import listenereignis as LE
    if getattr(s, "wk", None): return     # (Ü) im Wahlkampf läuft das über das Ereignis Listen
    V = {p: v for p, v in LE.partei_anteile(s).items() if p not in RUHEND}
    vl = verlust(s, V)
    if not vl: return
    LE.einstellen(s, {p: v for p, v in V.items() if v >= 0.3})
    um = _sitze_umfrage(s, V); gr = lambda x: (um.get(x, 0.0), V.get(x, 0.0))   # Größe nach den öffentlichen Umfragen
    from . import politiker as _POr
    _rat = set(_POr.rat(s))
    for p in sorted(vl, key=lambda x: V[x]):
        if p in RUHEND or p not in B.V or SP.ist(p): continue   # der Spieler bietet Anschluss und Fusion selbst an
        # v338 (Befund 115) Anschluss und Fusion nur, wenn die Partei an der Hürde zu scheitern droht (Chance ab 10 %, S). Vorbilder
        # im Doc sind Kulanu 2019 und Awoda mit Meretz 2024, beide an der Hürde. Eine große Partei mit Bindung, Mitgliedern und
        # Gebäuden gibt sich nach einem Einbruch nicht auf
        if _DBG_NOT and p == _DBG_NOT:   # nur Ausgabe (Folgeauftrag zu v40, Punkt 4)
            print("DBG-NOT", s.datum, p, "Umfrage", round(V[p], 2), "BEWEG_P", round(B.BEWEG_P.get(p, -1), 2), "sd", round(B.sd(V[p], p), 2), "pfall", round(B.pfall(V[p], p), 3), "pf", round(_pf(p, V[p]), 3), "Bindung", round(_bindung(p), 2), flush=True)
        if _pf(p, V[p]) < _gefahr(p, V): continue
        best = None
        for q in B.P:
            if q == p or q in RUHEND: continue
            art = "fusion" if (q in vl and _pf(q, V.get(q, 0.0)) >= _gefahr(q, V)) else "anschluss"
            if art == "anschluss" and gr(q) <= gr(p): continue
            # v338 (Entscheidung vom 4. Dezember 2026) Klientelparteien gehen nur mit Klientelparteien desselben Milieus zusammen,
            # Parteien mit einem Rat gar nicht, sie halten ihre Wähler über Rat und Milieu
            if p in _rat or q in _rat: continue
            kp, kq = A.TYP.get(p) == "Klientel", A.TYP.get(q) == "Klientel"
            if (kp or kq) and not (kp and kq and set(A.ZIEL.get(p) or []) & set(A.ZIEL.get(q) or [])): continue
            # v338 (Abweichung 9) keine Beschränkung auf das eigene Lager (steht nicht im Doc), das Lager zählt in der Summe
            # 309 (Folgeauftrag zu v38, Punkt 2 c, Berichtigung nach dem Doc). Bedeutungsverlust verlangt die Not an der Hürde, und in der
            # Not gilt für das Gespräch das doppelte Fenster je Kernachse (Doc Auslöser, Zeile Hürde, 200) und auf einer Achse, die für
            # beide Kernachse ist, höchstens 50 Abstand ohne Bindeglied (Zeile Nähe, 60). Beides galt nur beim Ereignis Listen. Ohne
            # Gespräch kein Angebot und kein verdeckter Wert. Schalter KT_AUS=anschluss_gespraech
            if GESPRAECH_NOT and (B.konflikt([p, q]) or B.rand([p, q]) or not B.redet(p, q, B.NOT_FENSTER)): continue
            # FAR (Folgeauftrag zu v40, Punkt 1 d, von Pascal entschieden am 15. Dezember 2026, Standard, 321). Wer sich anschließt, gibt sein
            # Profil auf, bei der Fusion beide. Für das Gespräch zählt deshalb seine eigene Kernachse (Gewicht 3) mit dem Fenster der Not
            # (50), auch wenn sie dem anderen weniger wichtig ist (Doc Nähe, „zusammen mindestens 5“ gilt dort für Listen)
            if EIGENKERN:
                _art0 = "fusion" if (q in vl and _pf(q, V.get(q, 0.0)) >= _gefahr(q, V)) else "anschluss"
                if zu_fern(p, q, _art0): continue
            s.verdeckt_paar = getattr(s, "verdeckt_paar", {}); k = tuple(sorted((p, q)))
            if k not in s.verdeckt_paar: s.verdeckt_paar[k] = 0.5 * (s.zufall.uniform(-10, 10) + s.zufall.uniform(-10, 10))
            hv = s.verdeckt_paar[k]   # verdeckter Wert je Paar, einmal gezogen (Doc Wissen und Zufall)
            # Wert der Eigenständigkeit. Beim Anschluss zahlt ihn, wer sich anschließt, bei der Fusion die kleinere Partei ganz
            # und die größere, die ihren Namen behält, zur Hälfte (S)
            if art == "anschluss": ea, eb = eigenstaendigkeit(s, p), 0.0
            elif gr(q) >= gr(p): ea, eb = eigenstaendigkeit(s, p), 0.5 * eigenstaendigkeit(s, q)
            else: ea, eb = 0.5 * eigenstaendigkeit(s, p), eigenstaendigkeit(s, q)
            if _DBG_B or _VORPRUEF:
                # Laufzeit (Bericht v30, Schritt 3). Vorprüfung ohne Wählermodell der gemeinsamen Liste (Stimmen der Partner wie getrennt).
                # Liegt die Summe so mehr als 30 Punkte unter der Schwelle von −15, wird das Paar übersprungen. Gemessen an 1.234 Paaren
                # (Lauf 2 und 5) weicht die Summe mit Wählermodell um höchstens 20,4 Punkte ab, kein übersprungenes Paar hätte −15
                # erreicht. Schalter KT_AUS=buendnis_vorpruefung
                _lm = B._LISTE_MODELL; B._LISTE_MODELL = False; _bk = set(B._BC)
                try: a_ap = _wert(p, q, art) + hv - ea
                finally:
                    B._LISTE_MODELL = _lm
                    for _k in [k_ for k_ in B._BC if k_ not in _bk]: del B._BC[_k]   # Chancen aus der Näherung nicht behalten
                if _VORPRUEF and not _DBG_B and a_ap < -15 - VORPRUEF_MARGE: continue
            a = _wert(p, q, art) + hv - ea
            if a >= -15: a -= statt_liste(s, p, q)
            if _DBG_B: print("DBG-BUEND", s.datum, p, q, art, round(a_ap, 2), round(a, 2), flush=True)
            if a < -15: continue   # unter −15 gibt es weder Ja noch Gegenangebot, die Summe der anderen Seite ändert daran nichts
            if SP.ist(q):   # das Angebot geht an den Spieler
                if a >= 0 and (getattr(s, "buendnis_nein", {}) or {}).get((p, q), s.datum) <= s.datum:
                    SP.frage_spaeter(s, q, "buendnis", "Verhandlung", {"partei": p, "form": art, "name_bleibt": q if gr(q) >= gr(p) else p}, ["annehmen", "ablehnen"], standard="ablehnen",
                                     wochen=4, schluessel=p, intern={"partei": p, "form": art})
                continue
            b = _wert(q, p, art) + hv - eb - (statt_liste(s, q, p) if art == "fusion" else 0.0)
            if _DBG_A:   # nur Ausgabe (Folgeauftrag zu v38, Punkt 2 b), ändert keinen Weg
                print("DBG-ANSCHL", s.datum, p, q, art, "a", round(a, 2), "b", round(b, 2), "eigen", round(ea, 1), round(eb, 1), "verdeckt", round(hv, 1),
                      "pfall", round(B.pfall(V[p], p), 3), "V", round(V[p], 2), round(V.get(q, 0), 2), "lagerwert", round(float(B.lagerwert(p, q)), 3),
                      "pol", B.pol_lager(p), B.pol_lager(q), "redet50", B.redet(p, q, B.NOT_FENSTER), "konflikt", B.konflikt([p, q]),
                      "abstand", {x_: round(B.POS[p][x_] - B.POS[q][x_]) for x_ in "WRSFN"}, "kern", {x_: (B.w(p, x_), B.w(q, x_)) for x_ in "WRSFN"}, flush=True)
            # v338 (Abweichung 9) Antwort wie in Block 1, ja ab 0, Gegenangebot von −15 bis 0. Das Gegenangebot verlangt mehr Plätze,
            # den Chef, eine Zusage oder das Gesetz (Ü als Wert 10 mal Ämtergewicht, den die andere Seite gibt, solange sie über 0 bleibt)
            if a > 0 and -15 <= b <= 0 and a - 10 * B.tg(p, 1) > 0: b += 10 * B.tg(q, 1); a -= 10 * B.tg(p, 1); s.__dict__.setdefault("buendnis_zug", {})[k] = q
            elif b > 0 and -15 <= a <= 0 and b - 10 * B.tg(q, 1) > 0: a += 10 * B.tg(p, 1); b -= 10 * B.tg(q, 1); s.__dict__.setdefault("buendnis_zug", {})[k] = p
            if a > 0 and b > 0:
                v = _wert(p, q, art, voll=True) + hv
                if best is None or v > best[0]: best = (v, q, art)
        if best:
            _, q, art = best
            gross, klein = (q, p) if gr(q) >= gr(p) else (p, q)
            zusammenlegen(s, klein, gross, art)
            return    # höchstens ein Bündnis je Prüfung (S)

def _ruhen(p):
    RUHEND.add(p); W.PARTEI_ASC[p] = AUS; W.AUS_PARTEIEN.add(p)   # Folgeauftrag zu v60, Punkt 3

def _tauschen(x, a, b):
    """a in verschachtelten Angaben durch b ersetzen."""
    if isinstance(x, str): return b if x == a else x
    if isinstance(x, dict): return {_tauschen(k, a, b): _tauschen(v, a, b) for k, v in x.items()}
    if isinstance(x, (list, tuple, set)): return type(x)(_tauschen(y, a, b) for y in x)
    return x

def _zusagen_mitnehmen(s, alt, neu):
    """231 Rotation, Ressorts, Koalitionsgesetz und Zufriedenheit der Fraktion alt gehen auf die Fraktion neu über."""
    r = s.regierung or {}
    for k in ("ressorts", "kgesetz", "kgesetz_warten", "kopf"):
        if r.get(k): r[k] = _tauschen(r[k], alt, neu)
    if r.get("tolerierer"): r["tolerierer"] = tuple(dict.fromkeys(_tauschen(tuple(r["tolerierer"]), alt, neu)))
    rot = getattr(s, "rotation", None)
    if rot:
        s.rotation = _tauschen(rot, alt, neu)
        if s.rotation["erster"] == s.rotation["zweiter"]: s.rotation = None
    for n in ("zufrieden", "zufrieden_start", "runden"):
        d = getattr(s, n, None)
        if isinstance(d, dict) and alt in d: x = d.pop(alt); d.setdefault(neu, x)

def fraktion_erben(s, f, klein, gross):
    """231 Die Partei gross hat selbst keine Abgeordneten. Dann führt sie die Fraktion f der aufgegangenen Partei weiter, samt Platz in der
    Regierung und allen Zusagen. Der interne Name der Fraktion bleibt."""
    from .politiker import FRAKTION_DER_PARTEI as FP, chef
    if _V.HAUPT.get(f) == klein: _V.HAUPT[f] = gross
    if f in _V.MITGLIEDER: _V.MITGLIEDER[f] = list(dict.fromkeys(gross if x == klein else x for x in _V.MITGLIEDER[f]))
    FP[gross] = f; s.__dict__.setdefault("fraktion_erbe", {})[f] = (gross, s.datum.isoformat())
    if _V.HAUPT.get(f) == gross:
        from . import listenereignis as LE
        _V.CH[f] = dict(_V.CH.get(f) or {}, **LE._chef(s, gross))
    rp = (s.regierung or {}).get("ressort_partei")
    if rp: s.regierung["ressort_partei"] = _tauschen(rp, klein, gross)

def _sitze_mitnehmen(s, klein, gross):
    """1 (1.1.2) Die Abgeordneten der kleineren Partei gehen mit, samt Fraktion und Platz in der Regierung."""
    from . import finanzen as FI, listenereignis as LE
    from .regierung import setze_sitze
    from .politiker import FRAKTION_DER_PARTEI as FP, aktive
    ps = FI.partei_sitze(s); n = int(round(ps.get(klein, 0))); fk, fg = FP.get(klein), FP.get(gross)
    if not fk: return
    if not fg or not _V.SITZE.get(fg):
        ps[gross] = ps.get(gross, 0) + ps.pop(klein, 0); s.sitze_parteien = ps
        for q in aktive(s, gross): q["fraktion"] = fk
        fraktion_erben(s, fk, klein, gross); return
    sg = _V.SITZE.get(fg, 0); rp = (s.regierung or {}).get("ressort_partei")
    if rp: s.regierung["ressort_partei"] = _tauschen(rp, klein, gross)
    ps[gross] = ps.get(gross, 0) + ps.pop(klein, 0); s.sitze_parteien = ps
    allein = not [x for x in _V.MITGLIEDER.get(fk, []) if x != klein] and _V.HAUPT.get(fk) == klein
    if klein in _V.MITGLIEDER.get(fk, []): _V.MITGLIEDER[fk] = [x for x in _V.MITGLIEDER[fk] if x != klein]
    for q in aktive(s, gross):
        if q.get("fraktion") == fk: q["fraktion"] = fg
    FP[klein] = fg
    if fk == fg: return
    m = _V.SITZE.get(fk, 0) if allein else min(n, _V.SITZE.get(fk, 0))
    if s.sitze:
        lk = next((L for L in s.sitze if LE.FRAKTION_DER_LISTE.get(L) == fk), None)
        lg = next((L for L in s.sitze if LE.FRAKTION_DER_LISTE.get(L) == fg), None)
        if lk:
            m = s.sitze[lk] if allein else min(m, s.sitze[lk]); s.sitze[lk] -= m
            if not s.sitze[lk]: del s.sitze[lk]
        if not lg: lg = gross; LE.FRAKTION_DER_LISTE[lg] = fg
        s.sitze[lg] = s.sitze.get(lg, 0) + m; setze_sitze(s.sitze)
    else: _V.SITZE[fg] = _V.SITZE.get(fg, 0) + m
    _V.SITZE[fk] = 0 if allein else max(0, _V.SITZE.get(fk, 0) if s.sitze else _V.SITZE.get(fk, 0) - m)
    koal = list((s.regierung or {}).get("koalition") or ())
    if allein and fk in koal:
        # Sitzt die größere Fraktion in der Opposition, geht die kleine mit ihr dorthin, sonst bleibt der Platz in der Regierung (231)
        bleibt_ = koal[0] == fk or fg in koal or sg <= m
        koal = [fg if x == fk else x for x in koal] if bleibt_ else [x for x in koal if x != fk]
        if bleibt_: _zusagen_mitnehmen(s, fk, fg)
        s.regierung["koalition"] = tuple(dict.fromkeys(koal)) if isinstance(s.regierung["koalition"], tuple) else list(dict.fromkeys(koal))
        s.nachverhandeln = True

def _stimmen_jetzt(s):
    """135 Stimmenanteile nach dem Stand von jetzt, ohne den Stand der letzten echten Rechnung zu überschreiben."""
    listen = getattr(s, "listen", None)
    if not listen or not getattr(s, "umfrage_gemessen", None): return None
    r0, tf0 = getattr(W.M, "R", None), W.TEILUNG_F[0]
    try: return dict(W.anteile_land(asc=W.setze_listen(listen))[0])
    finally: W.setze_listen(listen); W.M.R = r0; W.TEILUNG_F[0] = tf0

def _umfragen_nachziehen(s, klein, vorher):
    """135 (1.1.3). Nach Fusion und Anschluss gilt das auch in den Umfragen sofort, nicht erst bei der nächsten öffentlichen. Die
    aufgegangene Partei steht nicht mehr darin, die übrigen Werte verschieben sich um das, was das Wählermodell jetzt anders rechnet."""
    nachher = _stimmen_jetzt(s)
    if vorher is None or nachher is None: return
    for name in ("umfrage_echt", "umfrage_gemessen", "umfrage_anteile"):
        d = getattr(s, name, None)
        if not d: continue
        setattr(s, name, {L: max(0.0, float(x) + float(nachher.get(L, 0.0)) - float(vorher.get(L, 0.0))) for L, x in d.items() if L != klein})

def zusammenlegen(s, klein, gross, art, chef_=None, zusage=True, bleibt=None):
    """chef_ (Name) und zusage kommen aus der Verhandlung mit einem Spieler, bleibt ist die Nummer des Spielers, der nach einer Fusion zweier
    Spielerparteien weiterspielt."""
    from . import politiker as PO, gedaechtnis
    vorher_stimmen = _stimmen_jetzt(s)   # 135
    # Bindung, je Gruppe b1 plus b2 minus b1 mal b2 (Doc Parteiidentifikation, Anteile an der Obergrenze)
    # je Flügel gerechnet (Bindung je Flügel, Folgeauftrag zu v7, Punkt 2), in einem Milieu mit einem Flügel wie vorher
    for (m, p) in list(W.PAARE):
        if p != klein: continue
        w1 = W.fl_werte(m, klein); w2 = W.fl_werte(m, gross)
        W.fl_setzen(m, gross, np.minimum(1.0, w2 + w1 - w2 * w1))
        W.fl_setzen(m, klein, np.zeros_like(w1))
    spannen_ = {a: sorted((round(A.POS[gross][a]), round(A.POS[klein][a]))) for a in W.ACH} if gross in A.POS and klein in A.POS else {}   # 216 zwischen beiden Parteien liegt die neue
    ziele_vorher = list(dict.fromkeys(list(A.ZIEL.get(gross) or []) + list(A.ZIEL.get(klein) or [])))
    if art == "fusion":
        # Profil als Mittelwert nach Stärke, Zielmilieus zusammen, Haltung nach der Regel für Fusionen
        va, vb = 1.0, 1.0
        try:
            from . import listenereignis as LE
            V = LE.partei_anteile(s); va, vb = max(0.1, V.get(gross, 1)), max(0.1, V.get(klein, 1))
        except Exception: pass
        for x in W.ACH:
            W.M.D["positionen"][gross][x] = (va * W.M.D["positionen"][gross][x] + vb * W.M.D["positionen"][klein][x]) / (va + vb)
            if gross in A.POS and klein in A.POS and x in A.POS[gross]:
                A.POS[gross][x] = (va * A.POS[gross][x] + vb * A.POS[klein][x]) / (va + vb)
        from . import modell as MM, parteien
        for m in MM.ZIELMILIEUS.get(klein, []):
            if m not in MM.ZIELMILIEUS.setdefault(gross, []): MM.ZIELMILIEUS[gross].append(m)
        if gross in A.ZIEL and klein in A.ZIEL:
            for m in A.ZIEL[klein]:
                if m not in A.ZIEL[gross]: A.ZIEL[gross].append(m)
        parteien.fusion_haltung(gross, gross, klein)
        # v338 (Lücke 102) Ausgangswert als Mittel nach Stimmen, Gedächtnis als Mittel nach Sitzen
        W.PARTEI_ASC[gross] = (va * W.PARTEI_ASC.get(gross, 0.0) + vb * W.PARTEI_ASC.get(klein, 0.0)) / (va + vb)
        from .politiker import FRAKTION_DER_PARTEI as _FP
        fg, fk = _FP.get(gross), _FP.get(klein)
        if fg and fk and fg != fk and fg in _V.F and fk in _V.F:
            sg, sk = max(1, _V.SITZE.get(fg, 0)), _V.SITZE.get(fk, 0)
            for x in _V.F:
                if x in (fg, fk): continue
                for a, b in (((fg, x), (fk, x)), ((x, fg), (x, fk))):
                    _V.BW[a] = (sg * _V.BW.get(a, 0.0) + sk * _V.BW.get(b, 0.0)) / (sg + sk)
        pass   # v338 (Lücke 42) der Typ wird unten nach jeder Fusion neu bestimmt (Lücke 147)
    _sitze_mitnehmen(s, klein, gross); _ruhen(klein); _umfragen_nachziehen(s, klein, vorher_stimmen)
    # Politiker gehen mit, beim Anschluss bleibt der Chef der größeren, bei der Fusion wählen die Gruppen unter beiden (Ü nach Politikerwert)
    ck, cg = PO.chef(s, klein), PO.chef(s, gross)
    for q in PO.aktive(s, klein): q["partei"] = gross; q["chef"] = False
    # v338 (Abweichung 9) bei der Fusion wählen die Gruppen wie bei der Nachfolge, bei Rat oder Personenpartei der höhere
    # Politikerwert (Ü, den Chef im Angebot zu vereinbaren bildet die Verhandlung nicht ab, Widerspruch im Doc vorgelegt)
    if art == "fusion" and ck and cg:
        if PO.SPERRE_CHEF_ALLE and PO._gesperrt(s, ck): wechsel = False   # 406, ein Gesperrter wird nicht Chef
        elif chef_ is not None: wechsel = chef_ == ck["name"]   # im Angebot vereinbart, gilt
        elif gross in PO.rat(s) or A.TYP.get(gross) == "Personen": wechsel = PO.pw(ck) > PO.pw(cg)
        else: wechsel = bool(PO.abstimmung(s, gross, cg, ck, s.zufall, abzug=False))
        if wechsel: cg["chef"] = False; ck["chef"] = True; PO.chef_wechsel(s, gross, cg, ck)
    if getattr(s, "partei_chef", None) is not None and PO.chef(s, gross): s.partei_chef[gross] = PO.chef(s, gross)["name"]   # 235 die Fusion hat ihre eigene Position, der Chef geht mit
    from . import listenereignis as _LEc
    for f_ in _V.HAUPT:
        if _V.HAUPT[f_] == gross: _V.CH[f_] = dict(_V.CH.get(f_) or {}, **_LEc._chef(s, gross))
    if art == "fusion":
        # 216 (Pascal) eine Fusion ergibt immer eine neue Partei mit neuem Namen, den Namen behält man nur beim Anschluss. Ein Spieler wird
        # gefragt, sonst kommt der Name wie bei jeder Neugründung (der interne Schlüssel bleibt, nur der angezeigte Name wechselt)
        s.zufall.random(); mensch_ = SP.MENSCHEN and (SP.ist(gross) or SP.ist(klein))
        c_ = PO.chef(s, gross)
        s.anzeigename = getattr(s, "anzeigename", None) or {}; s.anzeigename[gross] = f"Partei {c_['name'].split()[-1] if c_ else gross} {s.datum.isoformat()}"
    if art == "anschluss" and ck and zusage:
        s.zusagen = getattr(s, "zusagen", []) + [{"partei": klein, "partner": gross, "person": ck["name"], "art": "Ministeramt", "seit": s.datum}]
    if art == "fusion" and ck and cg and zusage:   # v338 (Abweichung 9) Zusage für den, der nicht Chef wird
        nicht = cg if ck.get("chef") else ck
        s.zusagen = getattr(s, "zusagen", []) + [{"partei": gross, "partner": gross, "person": nicht["name"], "art": "Ministeramt", "seit": s.datum}]
    # v338 (Abweichung 9) Plätze. Beim Anschluss sichere Plätze für die Gruppen der kleineren Partei als eigener Flügel, bei der Fusion ein
    # fester Schlüssel nach Stärke beim Abschluss, beides für die nächste Wahl (politiker.listenaufstellung)
    try:
        from . import listenereignis as _LE
        Vk = _LE.partei_anteile(s); vk, vg = Vk.get(klein, 0.0), Vk.get(gross, 0.0)
    except Exception: vk, vg = 1.0, 1.0
    anteil_k = vk / max(1e-6, vk + vg)
    fk_ = PO.FRAKTION_DER_PARTEI.get(klein)
    grs_k = [(m, a, w) for m, a, w in (PO.gruppen(fk_) if fk_ else [])]
    tk = sum(w for _, _, w in grs_k) or 1
    s.__dict__.setdefault("sichere_plaetze", {})[gross] = {(m, a): anteil_k * w / tk for m, a, w in grs_k}
    if art == "fusion": s.__dict__.setdefault("fester_schluessel", {})[gross] = {"klein": klein, "anteil": anteil_k}
    # Mitglieder und Gebäude, je Gebäude bleibt die beste Stufe (Doc Fusion und Anschluss)
    fin = getattr(s, "fin", {})
    if klein in fin and gross in fin:
        a, b = fin[gross], fin[klein]
        from .finanzen import anhang_zusammen; anhang_zusammen(s, klein, gross)
        from .finanzen import grund_merken; grund_merken(s, a, zusammenschluss=sum(b["mitglieder"].values()))
        for m, n in b["mitglieder"].items(): a["mitglieder"][m] = a["mitglieder"].get(m, 0) + n
        for k in ("zentrale", "buero", "center"): a[k] = max(a[k], b[k])
        a["konto"] += b["konto"]; a["schuld"] += b["schuld"]; a["ruecklage"] = a.get("ruecklage", 0.0) + b.get("ruecklage", 0.0); b["mitglieder"] = {}; b["konto"] = b["schuld"] = b["ruecklage"] = 0.0
    if getattr(s, "listen", None):
        neu = {}
        for L, ps in s.listen.items(): neu[L] = list(ps)
        W.setze_listen(neu)
    else: W.setze_listen({L: list(ps) for L, ps in W._START_LISTEN.items()})
    # 208 was ein Spieler festgelegt hat, gilt in der fusionierten Partei weiter. Haben beide Seiten etwas festgelegt, gilt die Seite, die bleibt.
    # Beim Anschluss bleibt das Programm der größeren Partei
    from . import parteien as _PAh; _PAh.festlegung_mitnehmen(s, klein, gross, art, vor=art == "fusion" and bleibt is not None and bleibt == (getattr(s, "menschen", None) or {}).get(klein))
    SP.partei_wechseln(s, klein, gross, bleibt)
    s.zusagen = [dict(z, partei=_tauschen(z.get("partei"), klein, gross), partner=_tauschen(z.get("partner"), klein, gross)) if z.get("seit") != s.datum else z for z in getattr(s, "zusagen", None) or []]   # 231
    from . import ansehen; ansehen.liste(s, [gross, klein])   # 69
    s.melde(f"{klein} {'schließt sich' if art == 'anschluss' else 'fusioniert mit'} {gross}{' an' if art == 'anschluss' else ''}")
    if art == "fusion" and not mensch_: s.melde(f"Die fusionierte Partei heißt nun {s.anzeigename[gross]}")
    if art != "anschluss":
        from . import parteien as _PA; _PA.programmwechsel(s, nur=gross)   # v338 (Lücke 147) gleich nach einer Fusion
        _PA.typ_neu(s, gross, "Fusion")   # Doc, der Typ wird nach jeder Fusion neu bestimmt
        if SP.MENSCHEN and SP.ist(gross):
            for m_ in ziele_vorher:   # 1 die Zielmilieus beider zählen
                if m_ not in A.ZIEL.setdefault(gross, []): A.ZIEL[gross].append(m_)
            from . import anzeige as AZ; AZ.namen_merken(s); ch_ = PO.chef(s, gross) or {}
            SP.frage_spaeter(s, gross, "fusionsname", "Parteizentrale", {"name": AZ.partei(gross), "typ": A.TYP.get(gross), "ziele": list(ziele_vorher), "gewaehlt": list(A.ZIEL.get(gross) or []), "haupt": W._WN.hauptmilieu(gross), "chef": ch_.get("name"),
                             "chef_milieu": ch_.get("milieu"), "spannen": spannen_, "position": {a: round(A.POS[gross][a]) for a in W.ACH}}, ["benennen"], standard="benennen", wochen=2, schluessel="fusionsname", intern={"parteien": [klein, gross]})

def verzicht_oder_aufloesung(s, Valle, listen):
    """Ereignis Listen. Wer allein und klar unter der Hürde steht (Chance zu scheitern ab 80 %, S), verzichtet gegen eine Zusage, wenn
    ihm ein Partner aus dem eigenen Lager ein Angebot macht, sonst löst er sich auf. Angebot macht der größte Partner im Lager,
    dem die Wähler der Partei Sitze bringen, mit Beziehungswert ab 0 (S)."""
    from . import politiker as PO, listenereignis as LE_
    raus = []; _zuw = {}
    for L in listen:
        if len(L) != 1: continue
        p = L[0]
        if p in RUHEND or Valle.get(p, 0) < 0.3 or p not in B.V: continue
        if B.pfall(Valle[p], p) < 0.8: continue
        # 47 (1.1.2) Partner nach inhaltlicher Nähe, nicht nach den Lagern um die Kandidaten
        kand = [q for q in B.P if q != p and q not in RUHEND and q in B.V and B.BW.get((q, p), 0) >= 0
                and B.pfall(B.V[q], q) < 0.2 and not B.konflikt([p, q])]
        ch = PO.chef(s, p)
        # v338 (Abweichung 9) Verzicht als Angebot mit Antwort und verdecktem Wert wie in Block 1. Angebot ist die Zusage (Ministeramt
        # +20 mal Chance zu regieren) und sichere Plätze (+10), die Partei nimmt an ab 0, Gegenangebot von −15 bis 0 verlangt dazu
        # das Gesetz (+10, Ü). Der Partner gibt, solange er selbst über 0 bleibt
        kand2 = []
        for q in sorted(kand, key=lambda x: (sum(B.w(p, a) * abs(B.POS[p][a] - B.POS[x][a]) for a in "WRSFN"), -B.V[x])):
            s.verdeckt_paar = getattr(s, "verdeckt_paar", {}); k_ = tuple(sorted((p, q)))
            if k_ not in s.verdeckt_paar: s.verdeckt_paar[k_] = 0.5 * (s.zufall.uniform(-10, 10) + s.zufall.uniform(-10, 10))
            v_p = 20 * (B.chance_reg((q, p)) if B.BLOCKCHANCE else B.pregier((q, p))) + 10 + s.verdeckt_paar[k_] - 20 * (1 - B.pfall(Valle[p], p))
            if v_p < 0 and v_p >= -15: v_p += 10; s.__dict__.setdefault("verzicht_gesetz", {})[p] = q
            if v_p < 0 and not SP.ist(p): continue
            # Der Gebende rechnet mit (Vorschlag, Entscheidung offen, 5. Dezember 2026). Vorher gab jeder Partner im Lager, ohne
            # Rechnung. Er gibt nur, wenn er über 0 bleibt
            # Was der Verzicht dem Gebenden bringt, misst er mit dem Wählermodell, den Zuwachs seiner Partei, wenn die andere fehlt
            # (gemessen Ende 2018 geht etwa die Hälfte der Wähler zum größten Nachbarn, Hatnua zu Awoda 58 %, Tkuma zum Jüdischen
            # Heim 49 %). Dagegen stehen die sicheren Plätze nach der Stärke der verzichtenden Partei und das zugesagte Amt
            if p not in _zuw:
                alt_asc = W.PARTEI_ASC.get(p, 0.0); W.PARTEI_ASC[p] = AUS; _na_ = p not in W.AUS_PARTEIEN; W.AUS_PARTEIEN.add(p)   # aus_ueberall, Folgeauftrag zu v60
                try: V1_ = LE_.partei_anteile(s)
                finally:
                    W.PARTEI_ASC[p] = alt_asc
                    if _na_: W.AUS_PARTEIEN.discard(p)
                _zuw[p] = {x: V1_.get(x, 0.0) - Valle.get(x, 0.0) for x in Valle}
            v_q = (_zuw[p].get(q, 0.0) - Valle.get(p, 0.0)) * 1.2 * 5 * B.tg(q, 2) \
                - 20 * (B.chance_reg((q, p)) if B.BLOCKCHANCE else B.pregier((q, p))) * B.tg(q, 1) + s.verdeckt_paar[k_]
            if SP.ist(q):
                if SP.frage_jetzt(q, "verzicht_zusage", "Listen", {"partei": p, "zusage": "Ministeramt"}, ["zusagen", "ablehnen"])[0] == "zusagen": kand2.append(q); break
                continue
            if v_q >= 0: kand2.append(q); break
        if SP.ist(p) and (not kand2 or SP.frage_jetzt(p, "verzicht_angebot", "Listen", {"partner": kand2[0], "zusage": "Ministeramt"}, ["annehmen", "ablehnen"])[0] == "ablehnen"):
            s.melde(f"{p} tritt klar unter der Hürde allein an"); continue
        if kand2:
            q = kand2[0]
            s.zusagen = getattr(s, "zusagen", []) + [{"partei": p, "partner": q, "person": ch["name"] if ch else p, "art": "Ministeramt", "seit": s.datum}]
            # sichere Plätze für die Gruppen der verzichtenden Partei bei der nächsten Wahl (Ü wie beim Anschluss)
            fk_ = PO.FRAKTION_DER_PARTEI.get(p); grs_k = PO.gruppen(fk_) if fk_ else []; tk = sum(w for _, _, w in grs_k) or 1
            an_ = Valle.get(p, 0) / max(1e-6, Valle.get(p, 0) + Valle.get(q, 0))
            s.__dict__.setdefault("sichere_plaetze", {})[q] = {(m, a): an_ * w / tk for m, a, w in grs_k}
            s.verzicht = getattr(s, "verzicht", set()) | {p}
            s.verzicht_asc = getattr(s, "verzicht_asc", {}); s.verzicht_asc[p] = W.PARTEI_ASC[p]
            s.melde(f"{p} verzichtet auf die Wahl gegen eine Zusage von {q}")
        else:
            # Statt der festen Auflösung wägt die Partei ab (von Pascal entschieden, 5. Dezember 2026). Antreten bringt die Chance
            # über die Hürde (20 mal Chance mal Ämtergewicht) plus den Wert der Eigenständigkeit, dagegen stehen die Kosten des
            # Wahlkampfs. Vorbilder Otzma im September 2019 und das Jüdische Heim 2022, beide klar unter der Hürde angetreten
            f_ = (getattr(s, "fin", None) or {}).get(p) or {}
            kosten = WAHLKAMPF_KOSTEN * (2 if f_.get("konto", 0.0) - f_.get("schuld", 0.0) < 0 else 1)
            # Frage FDX (Folgeauftrag zu v63, Punkt 1 c, Messschalter KT_AN=huerde_aufloesen, Standard aus). Alter Doc-Text vor 47, wer nach
            # den Runden klar unter der Hürde allein dasteht, löst sich auf, ohne Abwägung
            if "huerde_aufloesen" in (os.environ.get("KT_AN") or "").split(","): pass
            # Folgeauftrag zu v64, Punkt 4 (Vorschlag zu FDX, Messschalter KT_AN=huerde_aufloesen_ohne_sitz, Standard aus). Der alte Satz nur für
            # eine Partei ohne Sitz in der laufenden Knesset (Yachad, Zehut, Otzma, neue Parteien). Wer Abgeordnete hat, wägt nach 47 ab
            elif "huerde_aufloesen_ohne_sitz" in (os.environ.get("KT_AN") or "").split(",") and not (getattr(s, "sitze_parteien", None) or {}).get(p, 0): pass
            elif 20 * (1 - B.pfall(Valle[p], p)) * B.tg(p, 1) + eigenstaendigkeit(s, p) - kosten > 0:
                s.melde(f"{p} tritt klar unter der Hürde allein an"); continue
            for x in PO.aktive(s, p): x["ex_partei"] = x["partei"]; x["partei"] = None; x["fraktion"] = None; x["chef"] = False; x["ex"] = True   # v338 (Lücke 231)
            _ruhen(p)
            # Bindung fällt weg (Doc Parteiidentifikation)
            vg = np.array(W.VG, float)
            for i, (m, x) in enumerate(W.PAARE):
                if x == p: vg[i] = 0.0
            W.VG = vg
            s.melde(f"{p} löst sich auf")
        raus.append(L)
    for p in getattr(s, "verzicht", set()): W.PARTEI_ASC[p] = AUS; W.AUS_PARTEIEN.add(p)   # verzichtet nur für diese Wahl
    return raus

def nach_wahl(s):
    """Verzicht gilt nur für die eine Wahl, danach bekommt die Partei ihren Ausgangswert zurück. Zusagen werden geprüft."""
    alt = getattr(s, "verzicht_asc", {})
    for p in getattr(s, "verzicht", set()):
        if p in alt and p not in RUHEND: W.PARTEI_ASC[p] = alt[p] * 0.5   # die Wahl hat den Ausgangswert halbiert
    for p in getattr(s, "verzicht", set()):
        if p not in RUHEND: W.AUS_PARTEIEN.discard(p)   # Folgeauftrag zu v60, Punkt 3
    # 222 wie oft hintereinander eine Partei nicht angetreten ist
    oa = s.__dict__.setdefault("ohne_antritt", {})
    for p in list(oa):
        if p not in (getattr(s, "verzicht", None) or ()): del oa[p]
    for p in sorted(getattr(s, "verzicht", None) or ()): oa[p] = oa.get(p, 0) + 1   # feste Reihenfolge, sonst weicht ein geladener Spielstand ab
    s.verzicht = set(); s.verzicht_asc = {}

def zusagen_pruefen(s):
    """Nach der Regierungsbildung. Bildet der Partner die Regierung, gilt die Zusage als erfüllt (Ü, das Amt geht an die Person
    ohne Ressortverteilung). Ist der Partner in der Regierung und der Kopf, fehlt aber das Amt, merkt sich das das Gedächtnis."""
    from . import gedaechtnis, politiker as PO
    koal = s.regierung.get("koalition") or ()
    if not koal: return
    kopf = _V.HAUPT.get(koal[0])
    rest = []
    for z in getattr(s, "zusagen", []):
        if z["partner"] == kopf:
            q = PO.person(s, z["person"])
            if q and q["status"] == "aktiv":
                q["amt"] = "Minister"; q["zusage_bei"] = koal[0]   # v338 (Lücke 101) eigene Runden in der Fraktion des Partners
                s.melde(f"Zusage erfüllt, {z['person']} wird Minister")
        else: rest.append(z)
    # v338 (Lücke 251) kommt die Partei gar nicht in die Regierung, verfällt die Zusage ohne Groll
    in_reg = {p for f in koal for p in _V.MITGLIEDER.get(f, [_V.HAUPT.get(f)])}
    s.zusagen = [z for z in rest if z["partner"] in in_reg or z.get("art") not in ("Amt", "Ministeramt")]
