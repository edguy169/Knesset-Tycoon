"""Regierung. Koalition verlassen, Partner entlassen, nachverhandeln und erweitern, Einsätze, Name des gemeinsamen Staats."""
import datetime, itertools, sys
from .. import koalition as KO, gesetze as GZ, land as LD, milieus as MI, spieler as SP, buendnis as BU
from ..regierung import _V as V
from . import aktion, PRUEFER
from .knesset import regierung_steht, wahlpause
A = sys.modules["abgeleitet"]

# ---- Austritt und Entlassen ----
def _austritt_lage(s, p):
    f = SP.fraktion(p)
    if not regierung_steht(s): return "keine_regierung"
    if f not in s.regierung["koalition"]: return "opposition"
    if f == s.regierung["koalition"][0]: return "ist_ministerpraesident"
    return None if SP.fuehrt(f) else "keine_eigene_fraktion"
def _austritt(s, p):
    f = SP.fraktion(p); koal = s.regierung["koalition"]; sz = KO.sitze_f(s); rest = sum(sz[x] for x in koal if x != f); gut = _grund_gilt(s, f)
    return {"grund": None, "farbe": "gruen" if gut else "orange", "folgen": {"bruch": not gut, "sitze_danach": rest, "mehrheit_danach": rest >= 61, "es_bleiben": KO.wer_bleibt(s, f, fragen=False), "ressorts": sorted(r for r, h in (s.regierung.get("ressorts") or {}).items() if h == f)}}
def _grund_gilt(s, f):
    """Nach einer gebrochenen Zusage oder einem schwarzen Gesetz geht er ohne den Ruf eines Brechers (Vorschlag)."""
    return (getattr(s, "austritt_grund", None) or {}).get(f, s.datum) > s.datum
@aktion("koalition_verlassen", "Kabinett", _austritt, None, _austritt_lage)
def koalition_verlassen(s, p):
    f = SP.fraktion(p); sz = KO.sitze_f(s); koal = s.regierung["koalition"]
    treu = None if _grund_gilt(s, f) else [x for x in koal if x != f and (getattr(s, "anreiz", None) or {}).get(x, 0) <= 10]
    KO.austreten(s, f, sz, f"{f} verlässt die Koalition", treu); KO.ohne_mehrheit_pruefen(s, sz, wahlpause(s))
    return {"regierung": list(s.regierung["koalition"])}

def _entlassbar(s):
    rot = getattr(s, "rotation", None); koal = s.regierung["koalition"]
    return [q for q in koal[1:] if q in s.zufrieden and (KO.stufe(s.zufrieden[q], V.CH[q]["typ"]) >= 3 or LD.streit_zahl(s, koal[0], q, "veto") >= 2) and not (rot and q == rot.get("zweiter"))]
def _kopf_lage(s, p):
    if not regierung_steht(s): return "keine_regierung"
    f = SP.fraktion(p); return None if f == s.regierung["koalition"][0] and SP.fuehrt(f) else "nur_ministerpraesident"
def _entlassen(s, p, partner):
    koal = s.regierung["koalition"]; rot = getattr(s, "rotation", None)
    if partner not in koal[1:]: return "kein_partner"
    if rot and partner == rot.get("zweiter"): return "wechsel_ministerpraesident"
    if partner not in _entlassbar(s): return "nur_bei_stufe_drei"
    sz = KO.sitze_f(s); rest = sum(sz[x] for x in koal if x != partner)
    return {"grund": None, "farbe": "gelb" if rest >= 61 else "rot", "folgen": {"sitze_danach": rest, "mehrheit_danach": rest >= 61}}
@aktion("partner_entlassen", "Kabinett", _entlassen, lambda s, p: {"partner": {"art": "wahl", "werte": _entlassbar(s) if regierung_steht(s) else []}},
        lambda s, p: _kopf_lage(s, p) or (None if _entlassbar(s) else "nur_bei_stufe_drei"))
def partner_entlassen(s, p, partner):
    sz = KO.sitze_f(s); KO.rauswerfen(s, partner, sz); KO.ohne_mehrheit_pruefen(s, sz, wahlpause(s))
    return {"regierung": list(s.regierung["koalition"])}

# ---- Nachverhandlung und Erweiterung durch den Spieler als Ministerpräsident (Doc Nachverhandlung) ----
def _halter0(s):
    k = s.regierung["koalition"][0]; h = {r: x for r, x in (s.regierung.get("ressorts") or {}).items()}
    for r in A.RESSORTS: h.setdefault(r, k)
    return h
def _aussen(s):
    koal = s.regierung["koalition"]; sz = KO.sitze_f(s); tol = set(s.regierung.get("tolerierer") or ())
    return [f for f in V.F if f not in koal and sz.get(f, 0) and f not in tol]
def _nv_lage(s, p):
    g = _kopf_lage(s, p)
    if g: return g
    if wahlpause(s): return "wahlpause"
    sz = KO.sitze_f(s); koal = s.regierung["koalition"]; ks = sum(sz.get(x, 0) for x in koal)
    if ks >= 61:
        wackelt = any(ks - sz.get(x, 0) < 61 and x in s.zufrieden and KO.stufe(s.zufrieden[x], V.CH[x]["typ"]) >= 3 for x in koal[1:])
        if ks > 62 and not wackelt: return "mehrheit_steht"
    if s.datum < getattr(s, "nv_spieler_ab", s.datum): return "sperre_zwei_wochen"
    return None if _aussen(s) else "niemand_da"
def _bauen(s, parteien, ressorts, gesetz):
    """Angebot in Köpfe und Ressorts umrechnen. Gibt (c, neu, halter, gesetz, verlierer) oder ein Kürzel."""
    koal = tuple(s.regierung["koalition"]); neu = tuple(parteien) if isinstance(parteien, (list, tuple)) else ()
    if not 1 <= len(neu) <= 2 or len(set(neu)) != len(neu) or any(f not in _aussen(s) for f in neu): return "partei_ungueltig"
    h0 = _halter0(s); halter = dict(h0); verl = set(); ressorts = ressorts or {}
    if not isinstance(ressorts, dict): return "ressort_ungueltig"
    for r, f in ressorts.items():
        if r not in A.RESSORTS or f not in neu: return "ressort_ungueltig"
        if h0.get(r) in koal[1:]: verl.add(h0[r])
        halter[r] = f
    if sum(1 for h in halter.values() if h == koal[0]) < 1: return "letztes_ressort"
    if gesetz is not None:
        if len(gesetz) != 2 or gesetz[0] not in neu or gesetz[1] not in A.G or A.haltung(V.HAUPT[gesetz[0]], gesetz[1]) == 0: return "gesetz_ungueltig"
        gesetz = tuple(gesetz)
    return koal + neu, neu, halter, gesetz, verl
def _summe_neu(s, f, c, halter, gesetz):
    V.HALTER_OHNE[0] = _halter0(s); V.HALTER_OHNE[1] = tuple(s.regierung["koalition"])
    try: x = V.summe(f, c[0], c, halter, gesetz)[0]
    finally: V.HALTER_OHNE[0] = None
    if KO.NV_MITGLIEDER and not V.MITGLIED_PREIS:   # jedes Mitglied einer gemeinsamen Fraktion muss selbst ja sagen (312)
        for _, y in KO._mitgl_summen(V, f, c[0], c, halter, gesetz): x = min(x, y)
    return x - (5 if V.CH[f]["typ"] == "Strippenzieher" else 0)
def _alt_ok(s, c, halter, gesetz):
    """Alte Partner stimmen nicht ab, unter −15 machen sie aber nicht mit."""
    return {q: V.summe(q, c[0], c, halter, gesetz)[0] for q in s.regierung["koalition"][1:] if not SP.fuehrt(q)}
def _erweitern(s, p, parteien, ressorts=None, gesetz=None):
    x = _bauen(s, parteien, ressorts, gesetz)
    if isinstance(x, str): return x
    c, neu, halter, gesetz, verl = x; sz = KO.sitze_f(s); ges = sum(sz.get(f, 0) for f in c); fa = {}
    if ges < 61: return "keine_mehrheit"
    alt = _alt_ok(s, c, halter, gesetz); schlecht = [q for q, y in alt.items() if y < -15]
    for f in neu: fa[f] = None if SP.fuehrt(f) else SP.farbe_summe(_summe_neu(s, f, c, halter, gesetz))
    rang = ["gruen", "gelb", "orange", "rot", "schwarz"]; w = [rang.index(y) for y in fa.values() if y]
    from .bildung import aerger_farbe
    return {"grund": "partner_blockiert" if schlecht else None, "farbe": rang[max(w)] if w else None,
            "folgen": {"sitze": ges, "farben": fa, "verlieren_ressort": sorted(verl), "blockiert": schlecht, "aerger": aerger_farbe(c[0], c), "partner": {q: SP.farbe_summe(y) for q, y in alt.items()}}}
@aktion("koalition_erweitern", "Erweiterung", _erweitern, lambda s, p: {"parteien": {"art": "mehrfach", "werte": _aussen(s) if regierung_steht(s) else [], "min": 1, "max": 2},
        "ressorts": {"art": "zuordnung", "werte": list(A.RESSORTS)}, "gesetz": {"art": "paar", "werte": list(A.G)}}, _nv_lage)
def koalition_erweitern(s, p, parteien, ressorts=None, gesetz=None):
    """Angebot an ein oder zwei Parteien, bis zu zwei Runden Gegenangebote. Nach einem Fehlschlag zwei Wochen Pause wie beim Computer."""
    c, neu, halter, gesetz, verl = _bauen(s, parteien, ressorts, gesetz); erweitern = sum(KO.sitze_f(s).get(x, 0) for x in s.regierung["koalition"]) >= 61
    s.nv_spieler_ab = s.datum + datetime.timedelta(weeks=2); hv = KO.nv_verdeckt(s, c[0]); koal = c[:len(c) - len(neu)]; ja = set(); ernst = set(); tot = False
    for runde in range(3):
        ford = {}
        for f in neu:
            if f in ja: continue
            if SP.fuehrt(f):
                a, par = SP.frage_jetzt(SP.fuehrt(f), "eintritt", "Erweiterung", {"kopf": c[0], "koalition": c, "ressorts": [r for r, h in halter.items() if h == f], "gesetz": gesetz,
                                        "runde": runde + 1, "verteilung": halter, "erweiterung": erweitern}, ["annehmen", "ablehnen"] + (["gegenangebot"] if runde < 2 else []))
                if a == "annehmen": ja.add(f)
                elif a == "ablehnen": tot = True
                else: ford[f] = {k: par[k] for k in ("ressort", "gesetz", "gewicht") if par.get(k)}; ernst.add(f)
                continue
            x = _summe_neu(s, f, c, halter, gesetz) + hv(f)
            if x >= 0: ja.add(f); ernst.add(f)
            elif x >= -15: ernst.add(f); ford[f] = _verlangt(s, f, c, halter, gesetz, hv)
            else: tot = True
        if tot or len(ja) == len(neu) or runde == 2: break
        a, par = SP.frage_jetzt(p, "erweiterung_antwort", "Erweiterung", {"koalition": c, "runde": runde + 1, "ja": sorted(ja), "forderungen": ford, "verteilung": halter, "gesetz": gesetz}, ["nachgeben", "ablehnen"])
        if a == "ablehnen": break
        h2, g2, v2 = dict(halter), gesetz, set(verl)
        for f, d in ford.items():
            r = d.get("ressort") or (_naechstes(s, f, h2, koal, neu) if d.get("gewicht") else None)
            if r and h2.get(r) not in neu:
                if h2.get(r) in koal[1:]: v2.add(h2[r])
                h2[r] = f
            if d.get("gesetz"): g2 = (f, d["gesetz"])
        if any(y < -15 for y in _alt_ok(s, c, h2, g2).values()): s.melde("Ein Partner lehnt die Zugeständnisse ab"); break
        if g2 != gesetz: ja -= {f for f in ja if gesetz and gesetz[0] == f}
        halter, gesetz, verl = h2, g2, v2
    if not tot and len(ja) == len(neu) and KO.NV_MITGLIEDER and V.MITGLIED_PREIS:   # 488 die kleineren Parteien gemeinsamer Fraktionen
        pool = [r for r, h in halter.items() if h is None or h not in c] + [r for r, h in halter.items() if h == c[0] and r != V.wichtig(c[0])[0]]
        frage = lambda q, f, ford, reicht, n: SP.frage_jetzt(p, "mitglied_preis", "Erweiterung", {"partei_m": q, "fraktion_m": f, "koalition": c, "forderung": ford, "reicht_ohne": reicht, "sitze": n}, ["zahlen", "ablehnen"])[0] == "zahlen"
        boden = lambda h, g: all(SP.fuehrt(f) or _summe_neu(s, f, c, h, g) + hv(f) >= 0 for f in neu)
        halter, gesetz, v2, bez, weg, an = KO.eintritt_mitglieder(s, c, neu, halter, gesetz, pool, boden, hv, frage); verl |= v2
        if an: tot = True; ernst.update(neu); s.melde(f"{an} lehnt den Eintritt in die Regierung ab")
        else: KO.eintritt_folgen(s, bez, weg)
    if not tot and len(ja) == len(neu):
        KO.nv_vollziehen(s, c, neu, halter, gesetz, {f: (0.0 if SP.fuehrt(f) else _summe_neu(s, f, c, halter, gesetz)) for f in neu}, verl, erweitern)
        return {"erfolg": True, "regierung": list(c)}
    KO.nv_gescheitert(s, c, neu, sorted(ernst), erweitern); return {"erfolg": False}
def _naechstes(s, f, halter, koal, neu):
    """Nächstes Ressort in der Reihenfolge der Abgabe, freie, dann die des Ministerpräsidenten ohne sein wichtigstes, dann der Partner."""
    k = koal[0]; schutz = V.wichtig(k)[0]
    frei = [r for r, h in halter.items() if h is None or (h not in koal and h not in neu)]; eig = [r for r, h in halter.items() if h == k and r != schutz]
    rest = [r for r, h in halter.items() if h in koal[1:] and r not in (V.BEDS.get(h) or [])]; pool = frei + eig + rest
    return next((r for r in V.wichtig(f) if r in pool), pool[0] if pool else None)
def _verlangt(s, f, c, halter, gesetz, hv):
    """Was ein Computer im Gegenangebot verlangt, zuerst ein Wunschressort, dann das Koalitionsgesetz, dann mehr Gewicht (Doc Block 1)."""
    koal = s.regierung["koalition"]; neu = c[len(koal):]; r = _naechstes(s, f, halter, koal, neu); pr = (V.PRIO.get(f) or [None])[0]; wahl = []
    if r: wahl.append({"ressort": r})
    if pr and (gesetz is None or gesetz[0] != f): wahl.append({"gesetz": pr})
    if r and pr: wahl.append({"ressort": r, "gesetz": pr})
    for d in wahl:
        h2 = dict(halter, **({d["ressort"]: f} if d.get("ressort") else {})); g2 = (f, d["gesetz"]) if d.get("gesetz") else gesetz
        if _summe_neu(s, f, c, h2, g2) + hv(f) >= 0: return d
    return wahl[-1] if wahl else {}

# ---- Verteidigung ----
def _verteidigung_lage(s, p):
    f = SP.fraktion(p); koal = s.regierung.get("koalition") or ()
    return None if SP.fuehrt(f) and (f == LD._verteidiger(s) or (koal and f == koal[0])) else "nur_verteidigung"
def _ziele(s): return ["Hamas", "Hisbollah", "Judäa und Samaria", "Iran"] + (["Ägypten und Jordanien"] if s.status.get("krieg_aj") else [])
def _usa(s): return s.status.get("washington") == "Republikaner" and LD.beziehung(s, "USA") > 70
def _einsatz(s, p, ziel, umfang, usa=False):
    if ziel not in _ziele(s): return "ziel_ungueltig"
    if umfang == "verdeckt":
        if ziel == "Judäa und Samaria" or ziel == "Ägypten und Jordanien": return "umfang_ungueltig"
        if s.land["aufklaerung"] <= 60: return "aufklaerung_zu_niedrig"
        k = s.sperre.get(("verdeckt", ziel, 80))
        return {"grund": "sperre_ein_jahr" if k and s.datum < k else None, "farbe": SP.farbe_chance(s.land["aufklaerung"] / 100)}
    if umfang == "Zurückhaltung" or umfang not in LD.einsatz_optionen(ziel): return "umfang_ungueltig"
    if (e_ := LD.gegen(s, ziel)) and e_["umfang"] == umfang: return "einsatz_laeuft"   # 57 je Gegner einer, der Umfang lässt sich ändern
    if usa and not (ziel == "Iran" and _usa(s)): return "usa_machen_nicht_mit"
    a = LD.anlass(s, ziel); return {"grund": None, "folgen": {"anlass": LD.schwere_wort(a) if a >= 20 else "keiner"}}
@aktion("einsatz_beginnen", "Verteidigung", _einsatz, lambda s, p: {"ziel": {"art": "wahl", "werte": _ziele(s)}, "umfang": {"art": "wahl", "werte": [o for o in LD.WERTE if o != "Zurückhaltung"] + ["verdeckt"]},
        "usa": {"art": "ja_nein", "werte": [False, True] if _usa(s) else [False]}}, _verteidigung_lage)
def einsatz_beginnen(s, p, ziel, umfang, usa=False):
    f = SP.fraktion(p); v = LD._verteidiger(s)
    if umfang == "verdeckt":
        s.sperre[("verdeckt", ziel, 80)] = s.datum + datetime.timedelta(days=365); LD.verdeckt(s, ziel, 80, 10, s.zufall); return
    a = LD.anlass(s, ziel)
    if f != v and not LD.einsatz_zustimmung(s, v, f, ziel, umfang, a): s.melde(f"{v} blockiert {umfang}, den der Ministerpräsident will"); return {"grund": "veto"}
    LD.einsatz_groll(s, umfang, a, ziel, LD.einsatz_optionen(ziel)); LD.bewerten(s, a, umfang)
    s.sperre[("entscheidung", ziel)] = s.datum + datetime.timedelta(weeks=4); LD.einsatz_beginnen(s, f, ziel, umfang, a, usa=usa)
@aktion("einsatz_beenden", "Verteidigung", lambda s, p, ziel=None: None if ziel is None or LD.gegen(s, ziel) else "kein_einsatz", None, lambda s, p: _verteidigung_lage(s, p) or (None if s.einsatz else "kein_einsatz"))
def einsatz_beenden(s, p, ziel=None): LD.einsatz_beenden(s, ziel)
@aktion("dauerbefehl_setzen", "Verteidigung", lambda s, p, an: None if isinstance(an, bool) else "parameter_ungueltig", {"an": {"art": "ja_nein", "werte": [False, True]}},
        lambda s, p: None if SP.fuehrt(LD._verteidiger(s) or "") == p else "nur_verteidigung")
def dauerbefehl(s, p, an): s.dauerbefehle = dict(getattr(s, "dauerbefehle", None) or {}, **{p: an})

# ---- Gemeinsamer Staat (Doc Bilder und Sonderfälle) ----
FLAGGEN = ("bisher", "entwurf_1", "entwurf_2", "entwurf_3")
def _staat(s, p, staatsname, flagge="bisher"):   # nicht „name“, so heißt schon die Aktion in api.pruefen
    name = staatsname
    if not isinstance(name, str) or not 2 <= len(name.strip()) <= 40 or set(name) & set("<>\"\n\t"): return "name_ungueltig"
    return None if flagge in FLAGGEN else "flagge_unbekannt"
@aktion("staat_benennen", "GemeinsamerStaat", _staat, {"staatsname": {"art": "text", "min": 2, "max": 40}, "flagge": {"art": "wahl", "werte": list(FLAGGEN)}},
        lambda s, p: _kopf_lage(s, p) or (None if s.__dict__.get("gemeinsamer_staat_da") else "kein_gemeinsamer_staat"))
def staat_benennen(s, p, staatsname, flagge="bisher"): s.staat = {"name": staatsname.strip(), "flagge": flagge}; s.melde(f"Der gemeinsame Staat heißt {staatsname.strip()}")
