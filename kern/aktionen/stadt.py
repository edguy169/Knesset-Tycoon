"""Prüfung der Antworten zur Kommunalwahl. Gefragt wird in kern/kommunal.py, werben und Agentur stehen in wahlkampf.py."""
from . import PRUEFER, folge_von

@folge_von("bm_nachwahl")
def _bm_nachwahl(s, fr, a, par):
    """210 Neuwahl eines Bürgermeisters, wen der Spieler aufstellt oder stützt."""
    pl = {"nicht": True} if a == "nicht" else {"stuetzt": a.split(":", 1)[1]} if a.startswith("stuetzen:") else {"kandidat": a}
    s.__dict__.setdefault("nachwahl_plan", {})[(fr["partei"], fr["daten"]["stadt"])] = pl

def _p_listen(s, fr, a, par):
    """Je Ort eine Folge von Schritten, dieselben wie beim Ereignis Listen zur Knesset (484)."""
    from .listen import FORMEN
    orte = {o["stadt"]: o for o in fr["daten"]["orte"]}; w = par.get("orte") or {}
    if not isinstance(w, dict) or any(r not in orte or not isinstance(x, (list, tuple)) for r, x in w.items()): return "stadt_unbekannt"
    if a == "schicken" and not any(w.values()): return "kein_angebot"
    for r, schritte in w.items():
        ziel = {"+".join(x["liste"]) for x in orte[r]["moeglich"]}; ang = {x["id"] for x in orte[r]["angebote"]}
        for x in schritte:
            if not isinstance(x, dict) or x.get("tun") not in ("annehmen", "ablehnen", "gegenangebot", "anbieten"): return "parameter_ungueltig"
            zug = x.get("forderung") or {} if x["tun"] == "gegenangebot" else x
            if x["tun"] == "anbieten":
                if x.get("ziel") not in ziel: return "ziel_unbekannt"
                if x.get("form", FORMEN[0]) not in FORMEN: return "form_ungueltig"
            elif x.get("angebot") not in ang: return "angebot_unbekannt"
            if x["tun"] == "gegenangebot" and not any(zug.get(k) for k in ("platz", "spitze", "zusage", "form")): return "forderung_fehlt"
            try:
                if any(not 0 <= int(zug.get(k) or 0) <= 20 for k in ("platz", "spitze", "zusage")): return "zugestaendnis_ungueltig"
            except (TypeError, ValueError): return "zugestaendnis_ungueltig"
def _p_antreten(s, fr, a, par):
    orte = {o["stadt"]: o for o in fr["daten"]["orte"]}; w = par.get("orte") or {}
    if not isinstance(w, dict) or any(r not in orte or not isinstance(x, dict) for r, x in w.items()): return "stadt_unbekannt"
    for r, x in w.items():
        o = orte[r]
        if set(x) - {"antreten", "kandidat", "eigener", "stuetzt", "vize"}: return "parameter_ungueltig"
        if any(not isinstance(x.get(k, False), bool) for k in ("antreten", "eigener", "vize")): return "parameter_ungueltig"
        if x.get("kandidat") and x["kandidat"] not in o["leute"]: return "kandidat_ungueltig"
        if x.get("stuetzt") and x["stuetzt"] not in [y["partei"] for y in o["andere"]] or x.get("vize") and not x.get("stuetzt"): return "partner_ungueltig"
        if x.get("eigener") and not o["eigener"]: return "partner_ungueltig"
def _p_teilung(s, fr, a, par):
    orte = {o["stadt"]: o["partner"] for o in fr["daten"]["orte"]}; w = par.get("orte") or {}
    if not isinstance(w, dict) or any(r not in orte for r in w): return "stadt_unbekannt"
    return "partner_ungueltig" if any(x is not None and x not in orte[r] for r, x in w.items()) else None
def _p_rat(s, fr, a, par):
    if a == "verzichten": return None
    o = next((o for o in fr["daten"]["optionen"] if o["id"] == par.get("koalition")), None)
    if o is None: return "koalition_unbekannt"
    return "vize_ungueltig" if par.get("vize") is not None and par["vize"] not in o["id"].split("|") else None
def _p_nach(s, fr, a, par): return "partei_unbekannt" if a == "nachgeben" and par.get("partei") is not None and par["partei"] not in fr["daten"]["verlangen"] else None
PRUEFER.update(kommunal_listen=_p_listen, kommunal_antreten=_p_antreten, kommunal_stimmteilung=_p_teilung, rat_verhandeln=_p_rat, rat_nachgeben=_p_nach)
