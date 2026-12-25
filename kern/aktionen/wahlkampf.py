"""Wahlkampf. Werbung und Agentur für die Knesset (auf gemeinsamen Listen plant ein Spieler für alle) und für die Städte."""
from .. import wahlkampf as WK, finanzen as FI, waehler as W, spieler as SP, umfragen as UM
from . import aktion

ARTEN = ("flyer", "plakat", "internet", "gross")
def _stadt(s, p, ort): return (getattr(s, "wk_kommunal", None) or {}).get((ort, p))
def _knesset(s, p): return WK.liste_von(s, p)
def _rest(s, tag): return max(1, (tag - s.datum).days // 7 + 1)
def _geld(s, ps): return sum(max(0.0, s.fin[q]["konto"]) + max(0.0, FI.kreditrahmen(s, q) - s.fin[q]["schuld"]) for q in ps if q in s.fin)

def _frist(s, p, wahl, ort=None):
    """(Eintrag, Wahltag, Parteien) des laufenden Wahlkampfs oder ein Kürzel, warum es keinen gibt."""
    if wahl == "knesset":
        if not getattr(s, "wk", None): return "vor_stichtag"
        d = _knesset(s, p)
        if d is None: return "keine_liste"
        if d.get("spieler") != p: return "partner_plant"
        return d, s.wk["wahltag"], d["ps"]
    d = _stadt(s, p, ort)
    if d is None: return "tritt_nicht_an" if any(r == ort for r, _ in (getattr(s, "wk_kommunal", None) or {})) else "vor_stichtag"
    return d, d["wahltag"], [p]

def _teile(s, p, wahl, art, ziel, d, ps):
    """Auf welche Ausgabengrenzen eine Buchung zählt. Laufen in einer Region beide Wahlkämpfe, zählt sie zu 1/3 bei der Knesset und zu
    2/3 in der Stadt (Lücke 241)."""
    if wahl == "knesset":
        if art == "internet" or ziel is None: return [(d, 1.0)]
        k = [x for x in (_stadt(s, q, ziel) for q in ps) if x]
        return [(d, 1 / 3)] + [(x, 2 / 3 / len(k)) for x in k] if k else [(d, 1.0)]
    n = _knesset(s, p) if getattr(s, "wk", None) else None
    return [(d, 2 / 3), (n, 1 / 3)] if n else [(d, 1.0)]

def _buchen(s, p, art, wahl="knesset", ziel=None, wochen=1, anzahl=1):
    if wahl not in ("knesset", "kommunal"): return "wahl_unbekannt"
    if art not in ARTEN: return "werbeart_unbekannt"
    if wahl == "kommunal" and art == "internet": return "kein_internet_kommunal"
    if ziel is not None and ziel not in (W.MIL if art == "internet" else W.M.D["regionen"]): return "ziel_ungueltig"
    if wahl == "kommunal" and ziel is None: return "ziel_ungueltig"
    x = _frist(s, p, wahl, ziel)
    if isinstance(x, str): return x
    d, tag, ps = x; rest = _rest(s, tag)
    if not isinstance(wochen, int) or not 1 <= wochen <= rest: return "dauer_ungueltig"
    if not isinstance(anzahl, int) or not 1 <= anzahl <= 20: return "anzahl_ungueltig"
    if any(s.fin[q].get("gesperrt") for q in ps): return "konto_gesperrt"
    b = WK.buchung_bauen(s, p, wahl, art, ziel, wochen, anzahl); frei = [(e["budget"], t) for e, t in _teile(s, p, wahl, art, ziel, d, ps)]
    erst = b["je_woche"] or (b["termine"][0][2] if b["termine"] else 0.0); geld = _geld(s, ps); g = None
    if any(b["preis"] * t > f + 1e-6 for f, t in frei): g = "ausgabengrenze"
    elif erst > geld: g = "kein_geld"
    u = getattr(s, "umfrage_partei_sitze", None) or {}; sz = FI.partei_sitze(s); gw = {q: u.get(q, sz.get(q, 0)) for q in ps}; t = sum(gw.values())
    return {"grund": g, "preis": b["preis"], "farbe": None if g else ("gelb" if b["preis"] > geld else "gruen"),
            "folgen": {"je_woche": b["je_woche"], "frei": max(0.0, min(f / t_ for f, t_ in frei)), "termine": [[x[0], x[1]] for x in b["termine"]],
                       "zahlen": {q: b["preis"] * (gw[q] / t if t > 0 else 1 / len(ps)) for q in ps}}}
def _felder(s, p):
    tage = []
    if getattr(s, "wk", None): tage.append(s.wk["wahltag"])
    st = [r for (r, q), d in (getattr(s, "wk_kommunal", None) or {}).items() if q == p]
    tage += [d["wahltag"] for (r, q), d in (getattr(s, "wk_kommunal", None) or {}).items() if q == p]
    return {"art": {"art": "wahl", "werte": list(ARTEN)}, "wahl": {"art": "wahl", "werte": ["knesset", "kommunal"]},
            "ziel": {"art": "wahl", "werte": {"region": [None] + list(W.M.D["regionen"]), "milieu": [None] + list(W.MIL), "stadt": st}},
            "wochen": {"art": "zahl", "min": 1, "max": max([_rest(s, t) for t in tage] or [0])}, "anzahl": {"art": "zahl", "min": 1, "max": 20}}
def _moeglich(s, p):
    x = _frist(s, p, "knesset")
    if not isinstance(x, str) or any(q == p for _, q in (getattr(s, "wk_kommunal", None) or {})): return None
    return x
@aktion("werbung_buchen", "Wahlkampf", _buchen, _felder, _moeglich)
def buchen(s, p, art, wahl="knesset", ziel=None, wochen=1, anzahl=1):
    d, tag, ps = _frist(s, p, wahl, ziel); b = WK.buchung_bauen(s, p, wahl, art, ziel, wochen, anzahl)
    for e, t in _teile(s, p, wahl, art, ziel, d, ps): e["budget"] -= b["preis"] * t
    s.__dict__.setdefault("buchungen", []).append(b); return {"bis": b["bis"], "termine": [[x[0], x[1]] for x in b["termine"]]}

def _agentur(s, p, stufe, wahl="knesset", stadt=None):
    if wahl not in ("knesset", "kommunal"): return "wahl_unbekannt"
    if not isinstance(stufe, int) or not 1 <= stufe < len(WK.AGENTUR): return "stufe_ungueltig"
    x = _frist(s, p, wahl, stadt)
    if isinstance(x, str): return x
    d, tag, ps = x; kost = WK.AGENTUR[stufe][1] * (d["anteil"] if wahl == "kommunal" else 1.0); ges = kost * _rest(s, tag); g = None
    if d["agentur"] != WK.AGENTUR[0][0]: g = "schon_gebucht"
    elif any(s.fin[q].get("gesperrt") for q in ps): g = "konto_gesperrt"
    elif ges > d["budget"]: g = "ausgabengrenze"
    elif kost > _geld(s, ps): g = "kein_geld"
    return {"grund": g, "preis": ges, "folgen": {"je_woche": kost, "faktor": WK.AGENTUR[stufe][0], "frei": max(0.0, d["budget"])}}
@aktion("agentur_buchen", "Wahlkampf", _agentur, lambda s, p: {"stufe": {"art": "zahl", "min": 1, "max": len(WK.AGENTUR) - 1}, "wahl": {"art": "wahl", "werte": ["knesset", "kommunal"]},
        "stadt": {"art": "wahl", "werte": [r for (r, q) in (getattr(s, "wk_kommunal", None) or {}) if q == p]}}, _moeglich)
def agentur(s, p, stufe, wahl="knesset", stadt=None):
    d, tag, ps = _frist(s, p, wahl, stadt); kost = WK.AGENTUR[stufe][1] * (d["anteil"] if wahl == "kommunal" else 1.0)
    d["agentur"] = WK.AGENTUR[stufe][0]; d["agentur_kosten"] = kost; d["agentur_ab"] = s.datum; d["budget"] -= kost * _rest(s, tag)
