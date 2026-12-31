"""Politiker. Anwerben, entlassen, Chef wechseln, Listenaufstellung, dazu Bewerbung, Herausforderung und Nominierung."""
import datetime, sys
from .. import politiker as PO, spieler as SP, kommunal as KO
from . import aktion, folge_von

def _leute(s, p): return [q["name"] for q in PO.aktive(s, p)]
# ---- Anwerben (Doc Personal, Anwerben und Austritt) ----
def _verdeckt(s, q, p):
    vd = s.__dict__.setdefault("verdeckt_beitritt", {}); k = (q["name"], p)
    if k not in vd: vd[k] = 0.5 * (s.zufall.uniform(-10, 10) + s.zufall.uniform(-10, 10))
    return vd[k]
def _angebot_grund(s, p, q, angebot, ressort):
    if angebot not in PO.KEIN_ANGEBOT: return "angebot_unbekannt"
    if angebot == "amt_zusage" and q["bek"] < PO.AMT_BEKANNT: return "zu_unbekannt"   # 137
    if angebot == "amt_sofort":
        fr = PO.freie_ressorts(s, p)
        if not fr: return "kein_freies_ressort"
        if ressort is not None and ressort not in fr: return "ressort_vergeben"
    if angebot == "kandidatur" and (not KO.waehlt(q.get("heimat")) or q["bek"] > 50): return "kann_dort_nicht_kandidieren"
    return None
def farbe(s, p, q, wert):
    """Grün, beste Wahl für ihn, gelb, er käme, ginge aber lieber woandershin, orange, er verlangt mehr, rot, er kommt nicht."""
    if wert is None or wert < -15: return "rot"
    if wert < 0: return "orange"
    return "gelb" if PO.bestes_angebot(s, q) > wert + (5 if q["typ"] == "Strippenzieher" else 0) else "gruen"
def _werben(s, p, politiker, angebot="keins", ressort=None):
    q = PO.person(s, politiker); g = PO.werbe_grund(s, q, p) or _angebot_grund(s, p, q, angebot, ressort)
    return g or {"grund": None, "preis": 0, "farbe": farbe(s, p, q, PO.werbe_wert(s, q, p, angebot)), "folgen": {"angebot": angebot}}
def _werbbar(s, p): return {"politiker": {"art": "wahl", "werte": [q["name"] for q in PO.aktive(s) if q["partei"] != p and not q.get("amt") and not q.get("chef")]},
                            "angebot": {"art": "wahl", "werte": list(PO.KEIN_ANGEBOT)}, "ressort": {"art": "wahl", "werte": PO.freie_ressorts(s, p)}}
def _kommt(s, p, q, angebot, ressort):
    PO.geworben(s, q, p, {"keins": None, "amt_zusage": "Amt", "kandidatur": "Kandidatur"}.get(angebot, ressort)); SP.frage_weg(s, "bewerbung", p, q["name"])
@aktion("anwerben", "Anwerben", _werben, _werbbar)
def anwerben(s, p, politiker, angebot="keins", ressort=None):
    q = PO.person(s, politiker); s.__dict__.setdefault("angebot_am", {})[(p, politiker)] = s.datum
    if angebot == "amt_sofort": ressort = ressort or PO.freie_ressorts(s, p)[0]
    vd = _verdeckt(s, q, p); w = PO.werbe_wert(s, q, p, angebot)
    if w is not None and w + vd >= 0: _kommt(s, p, q, angebot, ressort); return {"antwort": "ja"}
    if w is not None and w + vd >= -15:
        # Gegenangebot, das Kleinste, womit er käme (Doc, ein besseres Amt, eine Kandidatur oder das Amt sofort statt als Zusage)
        rang = ["keins", "kandidatur", "amt_zusage", "amt_sofort"]
        for a in rang[1:]:
            if a == angebot or _angebot_grund(s, p, q, a, None): continue
            x = PO.werbe_wert(s, q, p, a)
            if x is not None and x > w and x + vd >= 0:
                SP.frage_weg(s, "anwerben_gegenangebot", p, politiker)
                SP.frage_spaeter(s, p, "anwerben_gegenangebot", "Anwerben", {"politiker": politiker, "verlangt": a, "angebot": angebot}, ["annehmen", "ablehnen"], standard="ablehnen", wochen=1,
                                 schluessel=politiker, intern={"politiker": politiker, "angebot": a, "von": q["partei"]})
                return {"antwort": "gegenangebot", "verlangt": a}
    return {"antwort": "nein"}
@folge_von("anwerben_gegenangebot")
def _gegen(s, fr, a, par):
    i = fr["intern"]; q = PO.person(s, i["politiker"]); p = fr["partei"]
    if a != "annehmen" or q is None or q["status"] != "aktiv" or q["partei"] != i["von"] or q.get("amt") or q.get("chef"): return
    if _angebot_grund(s, p, q, i["angebot"], None): return {"antwort": "hinfaellig"}
    _kommt(s, p, q, i["angebot"], PO.freie_ressorts(s, p)[0] if i["angebot"] == "amt_sofort" else None); return {"antwort": "ja"}

@folge_von("bewerbung")
def _bewerbung(s, fr, a, par):
    i = fr["intern"]; q = PO.person(s, i["politiker"]); p = fr["partei"]
    if q is None or q["status"] != "aktiv" or q["partei"] != i["von"] or q.get("chef"): return {"antwort": "hinfaellig"}
    if a != "aufnehmen":
        s.__dict__.setdefault("bewerbung_nein", {})[(q["name"], p)] = s.datum + datetime.timedelta(days=182); return
    if q["partei"]:
        from .. import ansehen; ansehen.wechselt_partei(q)   # 69
        q["ex_partei"] = q["partei"]; q["ex"] = True; s.melde(f"{q['name']} wechselt von {q['partei']} zu {p}")
    else: s.melde(f"{q['name']} tritt {p} bei")
    if q.get("amt") not in ("Bürgermeister", "Vize-Bürgermeister", "Vorsitz Regionalrat"): q["amt"] = None
    q["partei"] = p; q["fraktion"] = SP.fraktion(p)

# ---- Entlassen und Chef ----
def _entlassen(s, p, politiker):
    q = PO.person(s, politiker)
    if q is None or q["partei"] != p or q["status"] != "aktiv": return "nicht_in_der_partei"
    if q["chef"]: return "ist_chef"
    if q.get("amt"): return "hat_ein_amt"
    return {"grund": None, "folgen": {"groll": "chef", "gruppe": [q["milieu"], q["anteil"]]}}
@aktion("politiker_entlassen", "Politiker", _entlassen, lambda s, p: {"politiker": {"art": "wahl", "werte": [q["name"] for q in PO.aktive(s, p) if not q["chef"] and not q.get("amt")]}})
def entlassen(s, p, politiker): PO.entlassen(s, p, PO.person(s, politiker))

def _chef(s, p, politiker):
    q = PO.person(s, politiker); ch = PO.chef(s, p)
    if q is None or q["partei"] != p or q["status"] != "aktiv": return "nicht_in_der_partei"
    if q is ch: return "ist_chef"
    if p in PO.rat(s): return "rat_bestimmt"
    if s.ruhe_bis.get(p, s.datum) > s.datum: return "sperre_ein_jahr"
    if PO._gesperrt(s, q): return "gesperrt"
    if q.get("amt") == "Staatspräsident": return "hat_ein_amt"
    t = s.termine.get("knesset")
    if t and s.datum <= t and PO.listen_fest(s): return "listen_stehen_fest"
    f = SP.fraktion(p); koal = s.regierung.get("koalition") or ()
    return {"grund": None, "folgen": {"nachverhandlung": bool(koal and koal[0] == f), "groll": ch["name"] if ch else None}}
@aktion("chef_wechseln", "Politiker", _chef, lambda s, p: {"politiker": {"art": "wahl", "werte": [q["name"] for q in PO.aktive(s, p) if not q["chef"]]}},
        lambda s, p: "rat_bestimmt" if p in PO.rat(s) else ("sperre_ein_jahr" if s.ruhe_bis.get(p, s.datum) > s.datum else None))
def chef_wechseln(s, p, politiker): PO.chef_absetzen(s, p, PO.person(s, politiker))

@folge_von("herausforderung")
def _herausforderung(s, fr, a, par):
    p = fr["partei"]; i = fr["intern"]; q = PO.person(s, i["herausforderer"]); ch = PO.chef(s, p)
    if q is None or q["status"] != "aktiv" or q["partei"] != p or ch is None or ch["name"] != i["chef"]: return {"antwort": "hinfaellig"}
    if a == "ablehnen": PO.herausforderung_ablehnen(s, p, ch, q); return
    feld = [ch, q] + [x for x in (PO.person(s, n) for n in i["feld"]) if x is not None and x["partei"] == p and x["status"] == "aktiv" and x is not ch and x is not q]
    sieger, ant = PO.vorsitzwahl(s, p, feld, s.zufall, amt=ch); PO.vorsitz_ergebnis(s, p, ch, q, feld, sieger, ant, i["schwach"])
    return {"sieger": sieger["name"]}

@folge_von("nominierung")
def _nominierung(s, fr, a, par):
    if a == "niemand" or getattr(s, "praes_kandidaten", None) is None: return
    q = PO.person(s, a)
    if q is None or q["status"] != "aktiv" or a not in (fr["daten"].get("kandidaten") or [a]): return {"antwort": "hinfaellig"}
    s.praes_kandidaten[SP.fraktion(fr["partei"])] = a; s.melde(f"{fr['partei']} nominiert {a} für das Amt des Staatspräsidenten")

# ---- Listenaufstellung nach Gruppen ----
def gruppen(s, p):
    grs = PO.gruppen(SP.fraktion(p), p); t = sum(w for _, _, w in grs) or 1
    return {f"{m}+{a}": w / t for m, a, w in grs}
def _aufstellung(s, p, plaetze):
    if plaetze is None: return None
    g = gruppen(s, p)
    if not isinstance(plaetze, dict) or any(k not in g for k in plaetze): return "gruppe_unbekannt"
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0 for v in plaetze.values()) or sum(plaetze.values()) <= 0: return "plaetze_ungueltig"
    t = s.termine.get("knesset")
    if t and s.datum <= t and PO.listen_fest(s): return "listen_stehen_fest"
    ges = sum(plaetze.values())
    return {"grund": None, "folgen": {k: ("wird_veraergert" if plaetze.get(k, 0) / ges < x - 0.005 else ("zufriedener" if plaetze.get(k, 0) / ges > x + 0.005 else "gleich")) for k, x in g.items()}}
@aktion("aufstellung_festlegen", "Politiker", _aufstellung, lambda s, p: {"plaetze": {"art": "gruppen", "werte": gruppen(s, p), "min": 0}})
def aufstellung(s, p, plaetze):
    a = s.__dict__.setdefault("aufstellung", {})
    if plaetze is None: a.pop(p, None)
    else: a[p] = {tuple(k.split("+")): float(v) for k, v in plaetze.items()}
