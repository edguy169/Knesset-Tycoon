"""Prüfung der Antworten zur Kommunalwahl. Gefragt wird in kern/kommunal.py, werben und Agentur stehen in wahlkampf.py."""
from . import PRUEFER

def _p_listen(s, fr, a, par):
    orte = {o["stadt"]: o for o in fr["daten"]["orte"]}; w = par.get("orte") or {}
    if not isinstance(w, dict) or any(r not in orte or not isinstance(x, dict) for r, x in w.items()): return "stadt_unbekannt"
    for r, x in w.items():
        if set(x) - {"antreten", "liste_mit", "kandidat"}: return "parameter_ungueltig"
        if not isinstance(x.get("antreten", True), bool): return "parameter_ungueltig"
        m = x.get("liste_mit") or []
        if not isinstance(m, (list, tuple)) or len(m) > 2 or len(set(m)) != len(m) or any(q not in orte[r]["partner"] for q in m) or len(m) == 2 and m[1] not in (orte[r].get("dazu") or {m[0]: m}).get(m[0], ()): return "partner_ungueltig"
        if x.get("kandidat") is not None and x["kandidat"] not in orte[r]["kandidaten"]: return "kandidat_ungueltig"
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
PRUEFER.update(kommunal_listen=_p_listen, kommunal_stimmteilung=_p_teilung, rat_verhandeln=_p_rat, rat_nachgeben=_p_nach)
