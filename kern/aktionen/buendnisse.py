"""Anschluss und Fusion ohne Stichtag (Doc Verhandlungen zwischen Parteien) und der Austritt aus einer gemeinsamen Fraktion."""
import datetime, sys
from .. import buendnis as BU, listenereignis as LE, politiker as PO, spieler as SP, waehler as W, parteien as PA, listen as LI
from ..regierung import _V as V
from . import aktion, folge_von, probe
A = sys.modules["abgeleitet"]; B = LI._B
FORMEN = ("anschluss", "fusion")

_ANT = [None, None]   # Stimmen je Partei für den Stand dieser Woche, reiner Zwischenspeicher
def _anteile(s):
    k = (id(s), s.datum, tuple(W.PARTEIEN), tuple(sorted(BU.RUHEND)), len(s.chronik))
    if _ANT[0] != k:
        x = {}
        with probe(s): x = LE.partei_anteile(s)
        _ANT[:] = [k, x]
    return dict(_ANT[1])
def _lage(s, p):
    if getattr(s, "wk", None) or PO.listen_fest(s): return "im_wahlkampf"
    return "partei_hat_rat" if p in PO.rat(s) else None
def _groesse(s, x, va, um): return (um.get(x, 0.0), va.get(x, 0.0))
def _paar(s, p, q):
    """(klein, gross) nach den öffentlichen Umfragen."""
    va = _anteile(s); um = BU._sitze_umfrage(s, va)
    return (p, q) if _groesse(s, q, va, um) >= _groesse(s, p, va, um) else (q, p)
def _grund(s, p, q):
    if q not in W.PARTEIEN or q in BU.RUHEND or q == p or _anteile(s).get(q, 0) < 0.3: return "partei_unbekannt"
    if q in PO.rat(s): return "partei_hat_rat"
    kp, kq = A.TYP.get(p) == "Klientel", A.TYP.get(q) == "Klientel"
    if (kp or kq) and not (kp and kq and set(A.ZIEL.get(p) or []) & set(A.ZIEL.get(q) or [])): return "klientelpartei_eigen" if kp else "klientelpartei"   # 21 die Meldung nennt die richtige Seite
    return None
def partner(s, p): return [q for q in W.PARTEIEN if _grund(s, p, q) is None]

_GRUND_WERT = {}
def aussicht(s, p, q, form, richtung=None):
    """133 Farbe der echten Aussicht für ein einfaches Angebot in dieser Form, None heißt, auch das beste denkbare Angebot reicht nicht und
    die Partei redet darüber gar nicht (der verdeckte Wert liegt zwischen -10 und +10)."""
    d = _angebot(s, p, q, form, None, True, None, 0, richtung)
    if isinstance(d, str): return None
    x = _rechnen(s, p, q, d)
    if x is None: return None
    ge = next((g for g in A.G if A.haltung(q, g)), None) if d["klein"] == q else None
    b = _rechnen(s, p, q, dict(d, plaetze=5 if d["klein"] == q else -5, gesetz=ge, chef=(PO.chef(s, q) or {}).get("name") if form == "fusion" else None))
    return None if b is None or b + 10 < 0 else SP.farbe_summe(x)
def _rechnen(s, p, q, d):
    """Summe des Computers q für das Angebot d ohne verdeckten Wert, None heißt, er redet nicht. Dieselbe Rechnung wie buendnis.pruefen,
    dazu die Punkte des Angebots, je Platz 5, Spitze 20, Zusage 20 mal Chance zu regieren, Gesetz 10 (S, Werte aus Block 1 und 3)."""
    va = {x: v for x, v in _anteile(s).items() if x not in BU.RUHEND}
    LE.einstellen(s, {x: v for x, v in va.items() if v >= 0.3 or x in (p, q)})
    if B.konflikt([p, q]) or B.rand([p, q]) or not B.redet(p, q, B.NOT_FENSTER): return None
    if BU.zu_fern(q, p, d["form"], d["klein"]): return None   # 224
    klein, gross = d["klein"], d["gross"]; k = (_ANT[0], p, q, d["form"], klein)
    if _GRUND_WERT.get("stand") != _ANT[0]: _GRUND_WERT.clear(); _GRUND_WERT["stand"] = _ANT[0]
    if k not in _GRUND_WERT: _GRUND_WERT[k] = BU._wert(q, p, d["form"], klein=klein if d["form"] == "anschluss" else None) - (BU.statt_liste(s, q, p) if d["form"] == "fusion" or q == klein else 0.0)
    x = _GRUND_WERT[k]
    if x <= -900: return None
    ch = PO._chance_reg(s, gross); eig = BU.eigenstaendigkeit(s, q); ego = 3 if (B.CH.get(q) or {}).get("typ") == "Egoist" else 1
    if d["form"] == "fusion" or q == klein: x -= eig * (1.0 if q == klein else 0.5)
    vor = 1 if q == klein else -1; x += vor * 5 * B.tg(q, 1) * d["plaetze"]
    if d["form"] == "fusion" and d["chef"] is not None:
        cq = PO.chef(s, q); x += (20 if cq and d["chef"] == cq["name"] else -20) * B.tg(q, 1) * ego * 0.5
    if d["form"] == "anschluss" and q == klein and not d["zusage"]: x -= 20 * ch * B.tg(q, 1)   # sie steckt sonst in der Summe
    if d["form"] == "fusion" and d["zusage"] and d["chef"] is not None and d["chef"] != (PO.chef(s, q) or {}).get("name"): x += 20 * ch * B.tg(q, 1)
    if d["gesetz"] and q == klein: x += 10 * B.tg(q, 0)
    return x - (5 if (B.CH.get(q) or {}).get("typ") == "Strippenzieher" else 0)

def _angebot(s, p, partei, form, chef, zusage, gesetz, plaetze, richtung=None):
    klein, gross = _paar(s, p, partei)
    if form not in FORMEN: return "form_ungueltig"
    if richtung not in (None, "ich_gehe", "sie_kommen"): return "form_ungueltig"
    if richtung and form == "anschluss": klein, gross = (p, partei) if richtung == "ich_gehe" else (partei, p)   # 134
    if chef is not None and (form != "fusion" or chef not in [c["name"] for c in (PO.chef(s, p), PO.chef(s, partei)) if c]): return "chef_ungueltig"
    if gesetz is not None and (gesetz not in A.G or A.haltung(klein, gesetz) == 0): return "gesetz_ungueltig"
    if not isinstance(plaetze, int) or not -5 <= plaetze <= 5: return "plaetze_ungueltig"
    if chef is not None and PO._gesperrt(s, PO.person(s, chef)): return "gesperrt"
    return {"partei": partei, "form": form, "chef": chef, "zusage": bool(zusage), "gesetz": gesetz, "plaetze": plaetze, "klein": klein, "gross": gross}
def _anbieten(s, p, partei, form="anschluss", chef=None, zusage=True, gesetz=None, plaetze=0, bleibt=None, richtung=None):
    g = _grund(s, p, partei)
    if g: return g
    d = _angebot(s, p, partei, form, chef, zusage, gesetz, plaetze, richtung)
    if isinstance(d, str): return d
    if (getattr(s, "buendnis_nein", None) or {}).get((p, partei), s.datum) > s.datum: return "sperre_nach_absage"
    fo = {"name_bleibt": d["gross"], "wer_geht_auf": d["klein"], "groll_eigener_gruppen": bool(d["klein"] == p or form == "fusion")}
    if SP.ist(partei): return {"grund": None if bleibt in (None, SP.nummer(p), SP.nummer(partei)) else "spieler_ungueltig", "folgen": fo}
    x = None
    with probe(s): x = _rechnen(s, p, partei, d)
    return {"grund": None, "farbe": SP.farbe_summe(x), "folgen": fo}
def _felder(s, p):
    return {"partei": {"art": "wahl", "werte": partner(s, p)}, "form": {"art": "wahl", "werte": list(FORMEN)}, "chef": {"art": "wahl", "werte": [None, (PO.chef(s, p) or {}).get("name"), "chef_der_anderen"]},
            "zusage": {"art": "ja_nein", "werte": [True, False]}, "gesetz": {"art": "wahl", "werte": [None] + list(A.G)}, "plaetze": {"art": "zahl", "min": -5, "max": 5}, "richtung": {"art": "wahl", "werte": [None, "ich_gehe", "sie_kommen"]}}
def _abschliessen(s, p, d, bleibt=None):
    q = d["partei"]; k, g = d["klein"], d["gross"]; alt = None
    if k not in W.PARTEIEN or g not in W.PARTEIEN or k in BU.RUHEND or g in BU.RUHEND: return False
    if d["gesetz"]: alt = (A.haltung(k, d["gesetz"]), A.SPIELER_ZIEL.get(d["gesetz"], {}).get(k, PA.ziel_auto(k, d["gesetz"])))
    BU.zusammenlegen(s, k, g, d["form"], chef_=d["chef"], zusage=d["zusage"], bleibt=bleibt)
    sp = getattr(s, "sichere_plaetze", {}).get(g)
    if sp and d["plaetze"]:   # erwartete Plätze der kleineren Partei plus oder minus, gegen 120 Sitze
        ges = max(4.0, 1.2 * sum(_anteile(s).get(x, 0) for x in (g, k))); t = sum(sp.values()) or 1; f = max(0.0, min(1.0, t + d["plaetze"] / ges)) / t
        s.sichere_plaetze[g] = {x: y * f for x, y in sp.items()}
    if alt and A.haltung(g, d["gesetz"]) != alt[0]: PA.haltung_festlegen(s, g, d["gesetz"], alt[1] if A.G[d["gesetz"]]["achsen"] and not next(iter(A.G[d["gesetz"]]["achsen"].values()))["betrag"] else alt[0])
    return True
def _hv(s, p, q):
    vd = s.__dict__.setdefault("verdeckt_paar", {}); k = tuple(sorted((p, q)))
    if k not in vd: vd[k] = 0.5 * (s.zufall.uniform(-10, 10) + s.zufall.uniform(-10, 10))
    return vd[k]
def _nein(s, p, q): s.__dict__.setdefault("buendnis_nein", {})[(p, q)] = s.datum + datetime.timedelta(weeks=26)
@aktion("buendnis_anbieten", "Anbieten", _anbieten, _felder, _lage)
def anbieten(s, p, partei, form="anschluss", chef=None, zusage=True, gesetz=None, plaetze=0, bleibt=None, richtung=None):
    d = _angebot(s, p, partei, form, chef, zusage, gesetz, plaetze, richtung)
    aussen = {k: d[k] for k in ("form", "chef", "zusage", "gesetz", "plaetze", "klein", "gross")}
    if SP.ist(partei):   # ohne Rechnung, der andere Spieler sieht es in seinem Zug
        bl = bleibt if bleibt is not None else SP.nummer(d["gross"])
        SP.frage_weg(s, "buendnis_spieler", partei, p)
        SP.frage_spaeter(s, partei, "buendnis_spieler", "Verhandlung", dict(aussen, partei=p, spieler_bleibt=bl), ["annehmen", "ablehnen", "gegenangebot"], standard="ablehnen", wochen=4, schluessel=p, intern={"von": p, "d": d, "bleibt": bl})
        return {"antwort": "wartet"}
    x = None
    with probe(s): x = _rechnen(s, p, partei, d)
    if x is not None: x += _hv(s, p, partei)
    if x is not None and x >= 0: _abschliessen(s, p, d); return {"antwort": "ja"}
    if x is not None and x >= -15:
        aend = [dict(d, plaetze=min(5, d["plaetze"] + 2) if d["klein"] == partei else max(-5, d["plaetze"] - 2))]
        if form == "fusion": aend.append(dict(d, chef=(PO.chef(s, partei) or {}).get("name")))
        aend.append(dict(d, zusage=True))
        if d["klein"] == partei and V.PRIO.get(SP.fraktion(partei)): aend.append(dict(d, gesetz=V.PRIO[SP.fraktion(partei)][0]))
        aend.append(dict(aend[-1], plaetze=aend[0]["plaetze"], chef=aend[1]["chef"] if form == "fusion" else None, zusage=True))
        hv = _hv(s, p, partei)
        for e in aend:
            if e == d or (e["gesetz"] and A.haltung(e["klein"], e["gesetz"]) == 0): continue
            y = None
            with probe(s): y = _rechnen(s, p, partei, e)
            if y is not None and y + hv >= 0:
                SP.frage_weg(s, "buendnis_gegenangebot", p, partei); fort = {k: e[k] for k in ("chef", "zusage", "gesetz", "plaetze") if e[k] != d[k]}
                SP.frage_spaeter(s, p, "buendnis_gegenangebot", "Verhandlung", dict(aussen, partei=partei, verlangt=fort), ["annehmen", "ablehnen"], standard="ablehnen", wochen=2, schluessel=partei, intern={"d": e})
                return {"antwort": "gegenangebot", "verlangt": fort}
    _nein(s, p, partei); return {"antwort": "nein"}
def _noch(s, p, q): return _grund(s, p, q) is None and _lage(s, p) is None and _lage(s, q) is None
@folge_von("buendnis_gegenangebot")
def _gegen(s, fr, a, par):
    d = fr["intern"]["d"]; p = fr["partei"]
    if a != "annehmen": _nein(s, p, d["partei"]); return
    return {"antwort": "ja"} if _noch(s, p, d["partei"]) and _abschliessen(s, p, d) else {"antwort": "hinfaellig"}
@folge_von("buendnis_spieler")
def _spieler(s, fr, a, par):
    i = fr["intern"]; p = fr["partei"]
    if a == "ablehnen": _nein(s, i["von"], p); s.melde(f"{p} lehnt das Angebot von {i['von']} ab"); return
    if not _noch(s, p, i["von"]): return {"antwort": "hinfaellig"}
    if a == "gegenangebot": return anbieten(s, p, i["von"], **{k: par.get(k, i["d"][k]) for k in ("form", "chef", "zusage", "gesetz", "plaetze")}, bleibt=par.get("bleibt", i["bleibt"]))
    _abschliessen(s, p, i["d"], i["bleibt"]); return {"antwort": "ja"}
def _spieler_pruefen(s, fr, a, par):
    if a != "gegenangebot": return None
    i = fr["intern"]; x = _anbieten(s, fr["partei"], i["von"], **{k: par.get(k, i["d"][k]) for k in ("form", "chef", "zusage", "gesetz", "plaetze")}, bleibt=par.get("bleibt", i["bleibt"]))
    return x if isinstance(x, str) else x["grund"]
from . import PRUEFER
PRUEFER["buendnis_spieler"] = _spieler_pruefen
@folge_von("buendnis")
def _computer(s, fr, a, par):
    """Angebot eines Computers an den Spieler, zu den Bedingungen wie unter Computern."""
    i = fr["intern"]; p = fr["partei"]; q = i["partei"]
    if a != "annehmen": _nein(s, q, p); return
    if not _noch(s, p, q): return {"antwort": "hinfaellig"}
    klein, gross = _paar(s, p, q); BU.zusammenlegen(s, klein, gross, i["form"]); return {"antwort": "ja"}

# ---- Gemeinsame Fraktion verlassen (Doc Trennung) ----
def _fr_lage(s, p):
    f = SP.fraktion(p); ps = V.MITGLIEDER.get(f) or []; sp = getattr(s, "sitze_parteien", None) or {}
    if len(ps) < 2 or p not in ps: return "keine_gemeinsame_fraktion"
    if p == V.HAUPT.get(f): return "fuehrt_die_fraktion"
    if LE._auf_liste(s, p) and LE.liste_fest_zur_wahl(s): return "liste_fest"
    return None if sp.get(p) and _liste(s, f) else "keine_sitze"
def _liste(s, f): return next((L for L, x in LE.FRAKTION_DER_LISTE.items() if x == f and s.sitze.get(L)), None)
@aktion("fraktion_verlassen", "Parteizentrale", lambda s, p: {"grund": None, "folgen": {"sitze": int(round(s.sitze_parteien[p]))}}, None, _fr_lage)
def fraktion_verlassen(s, p):
    f = SP.fraktion(p); return None if LE.fraktion_verlassen(s, p, _liste(s, f), f, s.sitze_parteien) else {"grund": "keine_sitze"}

def _auf_lage(s, p):
    f = SP.fraktion(p); ps = V.MITGLIEDER.get(f) or []
    if len(ps) < 2 or p not in ps: return "keine_gemeinsame_fraktion"
    if p != V.HAUPT.get(f): return "fuehrt_nicht_die_fraktion"
    if LE._auf_liste(s, p) and LE.liste_fest_zur_wahl(s): return "liste_fest"
    return None
@aktion("fraktion_aufloesen", "Parteizentrale", lambda s, p: {"grund": None}, None, _auf_lage)
def fraktion_aufloesen(s, p): LE.fraktion_aufloesen(s, SP.fraktion(p))
