"""Knesset. Vormerken, passen, abstimmen, Notfall, Auflösung, Misstrauensvotum und das Öffentlichmachen einer Blockade."""
import datetime
from .. import koalition as KO, gesetze as GZ, land as LD, spieler as SP, verhindern as VH
from ..regierung import _V
from . import aktion, folge_von, probe

HART = ("gesetz_unbekannt", "opposition", "ressort_unbesetzt", "nur_ministerpraesident", "stufe_nicht_moeglich")
def regierung_steht(s):
    r = s.regierung
    return bool(r.get("koalition")) and not r.get("uebergang") and not r.get("geschaeftsfuehrend") and s.datum >= r.get("ab", s.datum)
def wahlpause(s):
    from .. import politiker as PO
    t = s.termine.get("knesset"); return t is not None and s.datum >= t - datetime.timedelta(weeks=PO.STICHTAG_WOCHEN)
def _lage(s, p):
    f = SP.fraktion(p)
    if not regierung_steht(s): return "keine_regierung"
    if f not in s.regierung["koalition"]: return "opposition"
    return "wahlpause" if wahlpause(s) else None
def _farben(info): return {q: SP.farbe(c) for q, c in (info.get("farben") or {}).items()}
def _gesetze(s, p): return {"gesetz": {"art": "wahl", "werte": list(GZ.A.G)}, "richtung": {"art": "wahl", "werte": [-1, 1]}}

def _vorlage(s, p, gesetz, richtung):
    grund, info = KO.einbringbar(s, SP.fraktion(p), gesetz, richtung)
    fa = _farben(info); schlecht = [c for c in fa.values() if c in ("rot", "schwarz")]
    farbe = "schwarz" if grund in ("partner_schwarz",) else ("rot" if grund else ("orange" if "orange" in fa.values() or info.get("abzug") else ("gelb" if schlecht else "gruen")))
    return grund, farbe, {"stufe": KO.stufe_nach(gesetz, richtung) if gesetz in GZ.A.G else None, "farben": fa, "ja": info.get("ja"), "nein": info.get("nein"), "noetig": info.get("noetig"),
                          "zustimmung": info.get("zustimmung", []), "blockiert": info.get("blockiert"), "hindernis": grund}
def _vormerken(s, p, gesetz, richtung):
    grund, farbe, folgen = _vorlage(s, p, gesetz, richtung)
    # vormerken geht jederzeit, geprüft wird noch einmal in der eigenen Runde (Doc Vormerken beim Spieler)
    return {"grund": grund if grund in HART else None, "farbe": farbe, "folgen": folgen}
@aktion("gesetz_vormerken", "Politik", _vormerken, _gesetze, _lage)
def vormerken(s, p, gesetz, richtung):
    s.vorgemerkt = dict(getattr(s, "vorgemerkt", None) or {}, **{p: {"gesetz": gesetz, "richtung": richtung}})
@aktion("runde_auslassen", "Politik", None, None, _lage)
def auslassen(s, p): s.vorgemerkt = dict(getattr(s, "vorgemerkt", None) or {}, **{p: {"passen": True}})
@aktion("vormerkung_loeschen", "Politik", None, None, lambda s, p: None if (getattr(s, "vorgemerkt", None) or {}).get(p) else "nichts_vorgemerkt")
def loeschen(s, p): s.vorgemerkt.pop(p, None)

# ---- Abstimmen ----
STIMMEN = ("ja", "nein", "enthaltung")
def _laufende(s): return [x for x in (getattr(s, "laufend", None), getattr(s, "laufend_not", None)) if x]
def _stimme_lage(s, p):
    if not SP.fuehrt(SP.fraktion(p)) or not _V.SITZE.get(SP.fraktion(p)): return "keine_eigene_fraktion"
    return None if any(x[0] != SP.fraktion(p) for x in _laufende(s)) else "keine_abstimmung"
def _stimme(s, p, gesetz, stimme):
    if stimme not in STIMMEN: return "stimme_ungueltig"
    x = next((x for x in _laufende(s) if x[1] == gesetz), None)
    if x is None: return "keine_abstimmung"
    if x[0] == SP.fraktion(p): return "eigene_vorlage"
    return {"grund": None, "folgen": {"von": x[0], "richtung": x[2], "am": x[3], "koalitionsgesetz": len(x) > 4}}
@aktion("stimme_festlegen", "Abstimmung", _stimme, lambda s, p: {"gesetz": {"art": "wahl", "werte": [x[1] for x in _laufende(s) if x[0] != SP.fraktion(p)]}, "stimme": {"art": "wahl", "werte": list(STIMMEN)}}, _stimme_lage)
def stimme(s, p, gesetz, stimme):
    d = next(x[2] for x in _laufende(s) if x[1] == gesetz)
    s.stimmen = dict(getattr(s, "stimmen", None) or {}); s.stimmen[(p, gesetz, d)] = stimme; SP.frage_weg(s, "abstimmung", p, (gesetz, d))
@folge_von("abstimmung")
def _abstimmung(s, fr, a, par):
    i = fr["intern"]
    if any(x[1] == i["gesetz"] and x[2] == i["richtung"] for x in _laufende(s)):
        s.stimmen = dict(getattr(s, "stimmen", None) or {}); s.stimmen[(fr["partei"], i["gesetz"], i["richtung"])] = a

@folge_von("runde")
def _runde(s, fr, a, par): raise AssertionError("wird in der Woche beantwortet")
def _runde_pruefen(s, fr, a, par):
    if a == "passen": return None
    return _vorlage(s, fr["partei"], par.get("gesetz"), par.get("richtung"))[0]
from . import PRUEFER, FOLGEN
FOLGEN.pop("runde"); PRUEFER["runde"] = _runde_pruefen

@folge_von("oeffentlich")
def _oeffentlich(s, fr, a, par):
    i = fr["intern"]
    if a == "oeffentlich":
        from .. import ansehen
        if par.get("gesetz") and par.get("richtung"): ansehen.verhindert(s, i["f"], par["gesetz"], par["richtung"])   # 69
        VH._groll(s, i["f"], i["gegen"]); VH._gutschrift(s, i["f"], i["gewinn"], i["was"], True, i["gegen"])

# ---- Notfall, ein zweites Gesetz bei vollem Druck (Lücke 58) ----
def _notfaelle(s, p):
    f = SP.fraktion(p); halter = s.regierung.get("ressorts") or {}; kopf = s.regierung["koalition"][0]; out = {}
    for k, d in LD.druck(s).items():
        if d < 1.0: continue
        for g, r in LD.VERBESSERT.get(k, []):
            if g in GZ.A.G and (halter.get(GZ.A.G[g]["ressort"]) == f or f == kopf) and g not in out: out[g] = r
    return out
def _notfall_lage(s, p):
    g = _lage(s, p)
    if g: return g
    if getattr(s, "laufend_not", None): return "notfall_laeuft"
    return None if _notfaelle(s, p) else "kein_notfall"
def _notfall(s, p, gesetz):
    n = _notfaelle(s, p)
    if gesetz not in n: return "kein_notfall"
    if s.laufend and s.laufend[1] == gesetz: return "laeuft_schon"
    if s.datum < getattr(s, "druck_zuletzt", {}).get(gesetz, s.datum): return "sperre_ein_jahr"
    grund, farbe, folgen = _vorlage(s, p, gesetz, n[gesetz]); return {"grund": grund, "farbe": farbe, "folgen": folgen}
@aktion("notfall_einbringen", "Abstimmung", _notfall, lambda s, p: {"gesetz": {"art": "wahl", "werte": list(_notfaelle(s, p)) if _lage(s, p) is None else []}}, _notfall_lage)
def notfall(s, p, gesetz):
    f = SP.fraktion(p); r = _notfaelle(s, p)[gesetz]; grund, info = KO.einbringbar(s, f, gesetz, r, frage=True)
    if grund: return {"grund": grund}
    KO.vorlage_einbringen(s, f, gesetz, r, info["abzug"]); x = (f, gesetz, r, s.datum + datetime.timedelta(weeks=4))
    if s.laufend: s.laufend_not = x
    else: s.laufend = x
    s.runden[f] = s.runden.get(f, 0) + 1; KO._schwarz_eingebracht(s, f, gesetz, r); s.naechste_runde = s.datum + datetime.timedelta(weeks=8)
    s.__dict__.setdefault("druck_zuletzt", {})[gesetz] = s.datum + datetime.timedelta(days=365)
    s.melde(f"Notfall, {f} bringt {gesetz} ein"); KO._vorlage_melden(s)

# ---- Neuwahl und Vertrauen ----
def neuwahl_schon(s):
    t = s.termine.get("knesset"); return bool(t) and s.datum <= t <= s.datum + datetime.timedelta(weeks=18)
def _neuwahl_lage(s, p):
    if not regierung_steht(s): return "keine_regierung"
    return "neuwahl_steht_fest" if neuwahl_schon(s) else None
def _dafuer(s, f, sz): return [f] + [q for q in sz if q != f and sz[q] and not SP.fuehrt(q) and (getattr(s, "anreiz", None) or {}).get(q, 0) > 10]
def _aufl_lage(s, p):
    g = _neuwahl_lage(s, p)
    if g: return g
    return None if SP.fuehrt(SP.fraktion(p)) and KO.sitze_f(s).get(SP.fraktion(p)) else "keine_eigene_fraktion"
def _aufl(s, p):
    sz = KO.sitze_f(s); f = SP.fraktion(p); dafuer = _dafuer(s, f, sz); n = sum(sz[q] for q in dafuer)
    andere = [q for q in sz if sz[q] and q != f and SP.fuehrt(q) and (getattr(s, "aufloesung_nein", None) or {}).get(SP.fuehrt(q), s.datum) <= s.datum]
    geht = n >= 61 or n + sum(sz[q] for q in andere) >= 61
    return {"grund": None if geht else "keine_mehrheit", "farbe": "gruen" if n >= 61 else ("gelb" if geht else "rot"), "folgen": {"stimmen": n, "fehlen": max(0, 61 - n), "dafuer": dafuer, "fragt": andere if n < 61 else []}}
@aktion("aufloesungsgesetz", "Neuwahl", _aufl, None, _aufl_lage)
def aufloesungsgesetz(s, p):
    sz = KO.sitze_f(s); f = SP.fraktion(p); dafuer = _dafuer(s, f, sz)
    if sum(sz[q] for q in dafuer) < 61:
        s.__dict__.setdefault("aufloesung_nein", {}).pop(p, None); dazu = [q for q in KO.aufloesung_spieler(s, dafuer, sz) if q not in dafuer]
        if sum(sz[q] for q in dafuer + dazu) < 61: return {"grund": "keine_mehrheit"}
        dafuer = dafuer + dazu
    koal = s.regierung["koalition"]
    if f in koal[1:]:   # ein Partner, der die eigene Regierung auflöst, bricht sie wie bei einer gescheiterten Bestätigung
        treu = [x for x in koal if x != f and (getattr(s, "anreiz", None) or {}).get(x, 0) <= 10]
        if treu: KO._bruch_folgen(s, f, treu)
    KO.aufloesen(s, f, "gesetz", sz, dafuer)

def _amt_lage(s, p):
    g = _neuwahl_lage(s, p)
    if g: return g
    f = SP.fraktion(p); koal = s.regierung["koalition"]; rot = getattr(s, "rotation", None)
    if not SP.fuehrt(f) or not (f == koal[0] or (rot and f == rot.get("zweiter") and f in koal)): return "nur_ministerpraesident"
    return None if sum(KO.sitze_f(s).get(x, 0) for x in koal) < 61 else "mehrheit_steht"
def _amt(s, p):
    f = SP.fraktion(p); kopf = s.regierung["koalition"][0]; veto = f != kopf and not SP.fuehrt(kopf) and (getattr(s, "anreiz", None) or {}).get(kopf, 0) <= 10
    return {"grund": "veto" if veto else None, "folgen": {"wahl_in_wochen": 18}}
@aktion("knesset_aufloesen", "Neuwahl", _amt, None, _amt_lage)
def knesset_aufloesen(s, p):
    f = SP.fraktion(p); kopf = s.regierung["koalition"][0]
    if f != kopf and SP.fuehrt(kopf) and SP.frage_jetzt(SP.fuehrt(kopf), "veto", "Veto", {"was": "aufloesung", "von": f}, ["zulassen", "veto"])[0] == "veto": return {"grund": "veto"}
    KO.aufloesen(s, f, "amt")

def _misstrauen_lage(s, p):
    g = _neuwahl_lage(s, p)
    if g: return g
    if wahlpause(s): return "wahlpause"
    f = SP.fraktion(p)
    if not SP.fuehrt(f) or KO.oppositionsfuehrer(s) != f: return "nur_oppositionsfuehrer"
    if not KO.alternative_moeglich(s): return "mehrheit_steht"
    return "sperre_sechs_monate" if getattr(s, "misstrauen_pause", None) and s.datum < s.misstrauen_pause else None
def _moeglich(s, p):
    f = SP.fraktion(p); return [q for q, n in KO.sitze_f(s).items() if n and q != f and q in _V.F]
def _misstrauen(s, p, partner, angebot=None):
    from .bildung import angebot_grund, _aussen
    k = SP.fraktion(p)
    if not isinstance(partner, (list, tuple)) or not partner or len(set(partner)) != len(partner) or any(q not in _moeglich(s, p) for q in partner): return "partner_ungueltig"
    x = None
    with probe(s):
        x = KO.alternative_vorschau(s, k, partner); g = None if x[0] else angebot_grund(k, (k,) + tuple(partner), (), angebot)
    grund, n, su, a = x; fa = {q: ("schwarz" if y is None else (None if SP.fuehrt(q) else SP.farbe_summe(y))) for q, y in su.items()}
    rang = ["gruen", "gelb", "orange", "rot", "schwarz"]; w = [rang.index(c) for c in fa.values() if c]
    return {"grund": grund or g, "farbe": rang[max(w)] if w else None, "folgen": {"sitze": n, "noetig": 61, "farben": fa, "vorschlag": _aussen(a["anzahl"], a["benannt"], a["gesetz"], k) if a else None}}
@aktion("misstrauensvotum", "Neuwahl", _misstrauen, lambda s, p: {"partner": {"art": "mehrfach", "werte": _moeglich(s, p), "min": 1, "max": 8}, "angebot": {"art": "angebot"}}, _misstrauen_lage)
def misstrauensvotum(s, p, partner, angebot=None): return {"erfolg": True, "regierung": list(s.regierung["koalition"])} if KO.alternativregierung(s, SP.fraktion(p), partner, angebot) else {"erfolg": False}
