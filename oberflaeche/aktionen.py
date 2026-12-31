"""Übersetzt die Knöpfe der Seiten in Aktionen aus kern/api.py. Ändert Teil 1 einen Namen, wird nur diese Tabelle angepasst.
Jeder Eintrag bekommt die Felder der Seite p, die Partie und die Partei am Zug und gibt (Name im Kern, Parameter) zurück.
(None, Grund) sperrt den Knopf, etwa wenn das nur als Antwort auf eine Frage des Spiels geht."""
import json, os, sys

def _stufe(d):
    def f(p, partie, ich): return p.get("art"), partie.s.fin[ich][p["art"]] + d
    return f
def _bauen(p, x, ich): a, n = _stufe(1)(p, x, ich); return "gebaeude_bauen", {"art": a, "stufe": n}
def _abstufen(p, x, ich): a, n = _stufe(-1)(p, x, ich); return "gebaeude_abstufen", {"art": a, "stufe": n}
def _anwerben(p, x, ich):
    a = {"zusage": "amt_zusage", "amt": "amt_sofort", "kandidatur": "kandidatur"}.get(p.get("art"), "keins")
    return "anwerben", {"politiker": p.get("person"), "angebot": a, **({"ressort": p["ressort"]} if a == "amt_sofort" and p.get("ressort") else {})}
def _werbung(p, x, ich):
    a = p.get("art"); gross = a == "gross"
    return "werbung_buchen", {"art": a, "wahl": "knesset", "ziel": (p.get("milieu") if a == "internet" else p.get("region")) or None, "wochen": int(p.get("wochen") or 1), "anzahl": int(p.get("anzahl") or 1) if gross else 1}
def _werbung_k(p, x, ich): return "werbung_buchen", {"art": p.get("art"), "wahl": "kommunal", "ziel": p.get("region"), "wochen": int(p.get("wochen") or 1), "anzahl": int(p.get("anzahl") or 1) if p.get("art") == "gross" else 1}
def _agentur(p, x, ich): return "agentur_buchen", {"stufe": int(p["stufe"]), **({"wahl": "kommunal", "stadt": p["region"]} if p.get("region") else {})}
def _umfrage(p, x, ich):
    st = str(p.get("stufe")).lower(); q = {"stufe": st}
    if st in ("milieu", "detail"): q["milieu"] = p.get("milieu")
    if st == "gesetz": q["gesetz"] = p.get("gesetz")
    elif p.get("region"): q["region"] = p["region"]
    return "umfrage_bestellen", q
def _richtung(ich, g):
    from . import betraege as B
    A = sys.modules["abgeleitet"]; h = A.haltung(ich, g)
    return (h > 0) - (h < 0)
def _vormerken(p, x, ich):
    r = p.get("richtung") or _richtung(ich, p["gesetz"])
    return ("gesetz_vormerken", {"gesetz": p["gesetz"], "richtung": int(r)}) if r else (None, "partei_will_nichts_aendern")
def _einbringen(p, x, ich):
    """In der eigenen Runde fragt das Spiel, vorher wird vorgemerkt. Bei vollem Druck geht es sofort."""
    r = x.pruefen("notfall_einbringen", gesetz=p["gesetz"])
    return ("notfall_einbringen", {"gesetz": p["gesetz"]}) if r.get("ok") else _vormerken(p, x, ich)
def _haltung(p, x, ich):
    w = p.get("haltung")
    if w != "auto":
        w = int(w)
        if p.get("art") == "ja_nein": w = 1 if w else -1
    return "haltung_aendern", {"gesetz": p["gesetz"], "haltung": w}
def _erweitern(p, x, ich):
    f = p.get("fraktion"); return "koalition_erweitern", {"parteien": [f], "ressorts": {p["ressort"]: f} if p.get("ressort") else {}, "gesetz": [f, p["gesetz"]] if p.get("gesetz") else None}
def _einsatz(p, x, ich): return "einsatz_beginnen", {"ziel": p.get("ziel"), "umfang": p.get("umfang"), "usa": bool(p.get("usa"))}
def _nur(grund): return lambda p, x, ich: (None, grund)
def _gleich(name, **felder): return lambda p, x, ich: (name, {felder.get(k, k): v for k, v in p.items() if felder.get(k, k)})

TABELLE = {
    "gebaeude_ausbauen": _bauen, "gebaeude_abstufen": _abstufen, "chef_wechseln": _gleich("chef_wechseln", person="politiker"), "entlassen": _gleich("politiker_entlassen", person="politiker"),
    "anwerben": _anwerben, "werbung_buchen": _werbung, "werbung_kommunal": _werbung_k, "agentur_buchen": _agentur, "umfrage_bestellen": _umfrage,
    "aufstellung": lambda p, x, ich: ("aufstellung_festlegen", {"plaetze": {k.replace("|", "+"): v for k, v in (p.get("plaetze") or {}).items()}}),
    "gesetz_vormerken": _vormerken, "gesetz_einbringen": _einbringen, "haltung_aendern": _haltung, "partner_entlassen": _gleich("partner_entlassen", fraktion="partner"),
    "koalition_erweitern": _erweitern, "einsatz_beginnen": _einsatz, "misstrauensvotum": lambda p, x, ich: ("misstrauensvotum", {}),
    "buendnis_anbieten": lambda p, x, ich: ("buendnis_anbieten", {"partei": p.get("partei"), "form": p.get("form") or "anschluss", "chef": p.get("chef") if p.get("form") == "fusion" else None, "zusage": p.get("zusage") != "nein",
                                                                  "gesetz": p.get("gesetz"), "plaetze": int(p.get("plaetze") or 0), "richtung": p.get("richtung") if (p.get("form") or "anschluss") == "anschluss" else None}),
    "gesetz_oeffentlich": _nur("nur_nach_blockade"), "stimme_bestaetigung": _nur("erst_am_termin"), "praesident_nominieren": _nur("erst_am_termin"),
    **{k: _nur("erst_am_termin") for k in ("liste_anbieten", "runde_beenden_listen", "stimmteilung_anbieten", "kombination_markieren", "empfehlung_geben", "koalition_anbieten", "regierung_bilden",
                                           "kommunal_festlegen", "stimmteilung_kommunal")}}

def kern(name, p, partie):
    from . import verbindung as VB
    if not VB.API_ECHT: return name, p
    ich = next((x["partei"] for x in partie.spieler if x["nr"] == partie.am_zug), None)
    if ich is None: return None, "zuschauer"
    f = TABELLE.get(name); return f(p, partie, ich) if f else (name, p)

def editor_sichern(editor, daten, ordner, name="", sprache="de"):
    """Legt die Änderungen des Editors als eigenes Szenario ab, text ist der fertige Satz zum Grund"""
    r = dict(editor.sichern_pfade(daten, ordner, str(name).strip()))
    if not r["ok"]: r["text"] = editor.grund_text(r["grund"], sprache)
    return r
