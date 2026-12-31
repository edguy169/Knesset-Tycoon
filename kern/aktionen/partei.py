"""Eigene Partei. Gebäude, Finanzen, Umfragen, Haltungen, Thema, Zielmilieu, Rat."""
import datetime, sys
from .. import finanzen as FI, umfragen as UM, waehler as W, politiker as PO, parteien as PA, spieler as SP, modell as MM, themen as TH, buendnis as BU
from ..regierung import _V
from . import aktion, folge_von
A = sys.modules["abgeleitet"]

# ---- Gebäude ----
ARTEN = {"zentrale": 6, "buero": 3, "center": 2}
def _stufen(s, p): return {"art": {"art": "wahl", "werte": list(ARTEN)}, "stufe": {"art": "zahl", "min": 0, "max": 6, "werte": {a: s.fin[p][a] for a in ARTEN}}}
def _bauen(s, p, art, stufe):
    g = FI.bau_grund(s, p, art, stufe)
    if g in ("gebaeude_unbekannt", "stufe_ungueltig"): return g
    (k1, u1), (k0, u0) = FI.stufen_daten(art, stufe), FI.stufen_daten(art, s.fin[p][art])
    # Doc Gebäude, das Konto muss den Bau tragen, Kredit nimmt der Spieler selbst auf
    if g is None and s.fin[p]["konto"] < k1 - k0: g = "kein_geld"
    return {"grund": g, "preis": k1 - k0, "folgen": {"unterhalt_je_woche": u1 - u0, "wochen": FI.BAUZEIT[art].get(stufe, 0)}}
@aktion("gebaeude_bauen", "Gebaeude", _bauen, _stufen)
def bauen(s, p, art, stufe): FI.bauen(s, p, art, stufe); return {"fertig": s.fin[p]["bau"][-1][2]}

def _abstufen(s, p, art, stufe):
    f = s.fin[p]
    if art not in ARTEN: return "gebaeude_unbekannt"
    if not isinstance(stufe, int) or not (1 if art == "zentrale" else 0) <= stufe < f[art]: return "stufe_ungueltig"
    neu = 0 if stufe == 0 else FI.stufen_daten(art, stufe)[1]
    return {"grund": None, "preis": 0, "folgen": {"unterhalt_je_woche": neu - FI.stufen_daten(art, f[art])[1], "nachlauf_wochen": 26 if art == "zentrale" else 0}}
@aktion("gebaeude_abstufen", "Gebaeude", _abstufen, _stufen)
def abstufen(s, p, art, stufe): FI.abstufen(s, p, art, stufe)

# ---- Finanzen ----
def _betrag(x): return isinstance(x, (int, float)) and not isinstance(x, bool) and x > 0 and x == x and x != float("inf")
def kreditfaehig(s, p):
    """Kredit bekommen Parteien mit Sitzen und neue Listen, die in der letzten Umfrage über der Hürde liegen (Doc Finanzfenster)."""
    return FI.partei_sitze(s).get(p, 0) > 0 or (getattr(s, "umfrage_partei_sitze", {}) or {}).get(p, 0) >= 1
def frei(s, p): return max(0.0, FI.kreditrahmen(s, p) - s.fin[p]["schuld"]) if kreditfaehig(s, p) else 0.0
def _kredit(s, p, betrag):
    if not _betrag(betrag): return "betrag_ungueltig"
    if not kreditfaehig(s, p): return "nicht_kreditfaehig"
    return {"grund": "kreditrahmen" if betrag > frei(s, p) else None, "preis": 0, "folgen": {"frei": frei(s, p), "zins": FI.zins(s)}}
@aktion("kredit_aufnehmen", "Finanzen", _kredit, lambda s, p: {"betrag": {"art": "geld", "min": 1, "max": frei(s, p)}})
def kredit(s, p, betrag): return {"aufgenommen": FI.kredit(s, p, float(betrag))}
def _zurueck(s, p, betrag):
    f = s.fin[p]
    if not _betrag(betrag): return "betrag_ungueltig"
    if f["schuld"] <= 0: return "keine_schuld"
    return {"grund": "kein_geld" if min(betrag, f["schuld"]) > f["konto"] else None, "preis": min(betrag, f["schuld"])}
@aktion("kredit_zurueckzahlen", "Finanzen", _zurueck, lambda s, p: {"betrag": {"art": "geld", "min": 1, "max": max(0.0, min(s.fin[p]["schuld"], s.fin[p]["konto"]))}})
def zurueck(s, p, betrag): f = s.fin[p]; x = min(float(betrag), f["schuld"]); f["schuld"] -= x; f["konto"] -= x; return {"gezahlt": x}
def _ein(s, p, betrag):
    if not _betrag(betrag): return "betrag_ungueltig"
    return "kein_geld" if betrag > s.fin[p]["konto"] else None
@aktion("ruecklage_einzahlen", "Finanzen", _ein, lambda s, p: {"betrag": {"art": "geld", "min": 1, "max": max(0.0, s.fin[p]["konto"])}})
def ein(s, p, betrag): f = s.fin[p]; f["konto"] -= betrag; f["ruecklage"] = f.get("ruecklage", 0.0) + betrag
def _aus(s, p, betrag):
    if not _betrag(betrag): return "betrag_ungueltig"
    return "ruecklage_zu_klein" if betrag > s.fin[p].get("ruecklage", 0.0) else None
@aktion("ruecklage_auszahlen", "Finanzen", _aus, lambda s, p: {"betrag": {"art": "geld", "min": 1, "max": s.fin[p].get("ruecklage", 0.0)}})
def aus(s, p, betrag): f = s.fin[p]; f["ruecklage"] -= betrag; f["konto"] += betrag
@folge_von("unrede")
def _unrede(s, fr, a, par):
    from .. import rotelinien
    if a in ("scharf", "gemaessigt"): rotelinien.un_rede_halten(s, a == "scharf")
    elif a == "nicht":
        from .. import ansehen; ansehen.un(s, "nicht")   # 69

@folge_von("ressort_genommen")
def _ressort_weg(s, fr, a, par):
    from .. import koalition as KO
    q = fr["intern"]["f"]
    if a == "ausgleich" and q in (s.regierung.get("koalition") or ()):
        from .. import koalition as KO
        KO.ausgleich(s, q, s.regierung["koalition"][0])
    if a == "gehen" and q in (s.regierung.get("koalition") or ())[1:]:
        KO.austreten(s, q, KO.sitze_f(s), f"{q} verlässt die Koalition, ein Ressort wurde der Partei genommen")

@folge_von("abspaltung")
def _abspaltung(s, fr, a, par):
    """239 Der Spieler führt die abgespaltene Partei weiter, seine alte übernimmt der Computer."""
    p, neu = fr["partei"], fr["intern"]["neu"]
    if a != "wechseln" or neu not in W.PARTEIEN or p not in s.menschen or neu in s.menschen: return
    s.menschen[neu] = s.menschen.pop(p); s.fragen = [x for x in s.fragen if x["partei"] != p]
    f = PO.FRAKTION_DER_PARTEI.get(p); koal = s.regierung.get("koalition") or ()
    if f in koal[1:] and _V.HAUPT.get(f) == p: s.zufrieden.setdefault(f, 60.0)   # beim Spieler gibt es keinen Wert
    fn = PO.FRAKTION_DER_PARTEI.get(neu)
    if fn: getattr(s, "zufrieden", {}).pop(fn, None)
    SP.setzen(s); s.melde(f"{p} wird jetzt vom Computer geführt")

@folge_von("vizeamt")
def _vizeamt(s, fr, a, par):
    ort, amt = fr["daten"]["ort"], fr["daten"]["amt"]
    neu = next((p for p in s.politiker if p["name"] == a and p.get("status") == "aktiv" and not p.get("amt")), None)
    if not neu: return
    for p in s.politiker:
        if p.get("amt") == amt and p.get("heimat") == ort: p["amt"] = None
    neu["amt"] = amt

@folge_von("gesetzinfo")
def _gesetzinfo(s, fr, a, par): pass

@folge_von("vizeinfo")
def _vizeinfo(s, fr, a, par):
    if a == "verlassen":
        from .. import kommunal as KOM; KOM.rat_verlassen(s, fr["daten"]["ort"], fr["partei"])   # 174

@folge_von("grossspende")
def _spende(s, fr, a, par):
    from .. import personen
    if a == "annehmen": personen.spende_annehmen(s, fr["partei"], fr["intern"]["betrag"])

# ---- Umfragen (Doc Umfragen, Stufen mit festen Befragten) ----
UMFRAGEN = {"wahlabsicht": (1000, 500), "milieu": (1000, 500), "detail": (2000, 1000), "gesetz": (1000, None)}   # landesweit, Region
GROESSEN = (1000, 2000, 5000, 10000)   # 75 landesweite Wahlabsicht
AUFSTELLUNG = ("listen", "einzeln", "kommunal")   # 110
def _befragte(stufe, region, befragte):
    n = UMFRAGEN[stufe][0 if region is None else 1]; return befragte if befragte and stufe == "wahlabsicht" and region is None else n
def _umfrage(s, p, stufe, milieu=None, region=None, gesetz=None, befragte=None, aufstellung="listen"):
    if stufe not in UMFRAGEN: return "umfrage_unbekannt"
    if stufe in ("milieu", "detail") and milieu not in W.MIL: return "milieu_unbekannt"
    if region is not None and (region not in W.M.D["regionen"] or stufe == "gesetz"): return "region_ungueltig"
    if stufe == "gesetz" and gesetz not in A.G: return "gesetz_unbekannt"
    if not getattr(s, "umfrage_anteile", None): return "noch_keine_umfrage"
    if befragte is not None and befragte not in GROESSEN: return "umfrage_unbekannt"
    if aufstellung not in AUFSTELLUNG or aufstellung == "kommunal" and region is None: return "umfrage_unbekannt"
    n = _befragte(stufe, region, befragte); preis = UM.PREIS[n] * s.preis; f = s.fin[p]
    return {"grund": "konto_gesperrt" if f.get("gesperrt") else ("kein_geld" if f["konto"] < preis else None), "preis": preis, "folgen": {"befragte": n}}
@aktion("umfrage_bestellen", "Umfragen", _umfrage, lambda s, p: {"stufe": {"art": "wahl", "werte": list(UMFRAGEN)}, "milieu": {"art": "wahl", "werte": W.MIL},
        "befragte": {"art": "wahl", "werte": [None] + list(GROESSEN)}, "aufstellung": {"art": "wahl", "werte": list(AUFSTELLUNG)},
        "region": {"art": "wahl", "werte": [None] + list(W.M.D["regionen"])}, "gesetz": {"art": "wahl", "werte": list(A.G)}})
def umfrage(s, p, stufe, milieu=None, region=None, gesetz=None, befragte=None, aufstellung="listen"):
    n = _befragte(stufe, region, befragte); s.fin[p]["konto"] -= UM.PREIS[n] * s.preis; FI.buchen(s, s.fin[p], "umfragen", -UM.PREIS[n] * s.preis); erg = UM.bestellen(s, p, stufe, n, milieu, region, gesetz, aufstellung)
    return {"titel": erg[1], "werte": erg[2]}

# ---- Haltungen, Thema, Zielmilieu ----
AUTO = "auto"
def haltung_werte(g):
    """Mögliche Haltungen, bei Stufen ihr Index, sonst −1, 0 und +1."""
    ax = A.G[g]["achsen"]
    if not ax or next(iter(ax.values()))["betrag"]: return [-1, 0, 1]
    return list(range(len(next(iter(ax.values()))["opts"])))
def _haltung(s, p, gesetz, haltung):
    if gesetz not in A.G: return "gesetz_unbekannt"
    if haltung != AUTO and haltung not in haltung_werte(gesetz): return "haltung_ungueltig"
    ki = A.ki_eigen(p, gesetz); f = SP.fraktion(p); koal = s.regierung.get("koalition") or ()
    return {"grund": None, "farbe": "rot" if ki else None, "folgen": {"kerninteresse": ki, "partner": [q for q in koal if f in koal and q != f and A.ki_eigen(_V.HAUPT[q], gesetz)], "wirkt": "wochenwechsel"}}
@aktion("haltung_aendern", "Politik", _haltung, lambda s, p: {"gesetz": {"art": "wahl", "werte": {g: haltung_werte(g) for g in A.G}}, "haltung": {"art": "wahl", "werte": [AUTO]}})
def haltung(s, p, gesetz, haltung):
    jetzt = s.haltung_ziel.get((p, gesetz)); z = None if haltung == AUTO else haltung
    if z == jetzt: s.haltung_neu.pop((p, gesetz), None)
    else: s.haltung_neu[(p, gesetz)] = z

def _thema(s, p, gesetz):
    if gesetz is None: return None
    if gesetz not in A.G: return "gesetz_unbekannt"
    return None if A.haltung(p, gesetz) else "thema_neutral"   # 453 ohne Haltung bringt ein Thema keine Wähler
@aktion("thema_setzen", "Parteizentrale", _thema, lambda s, p: {"gesetz": {"art": "wahl", "werte": [None] + list(A.G)}})
def thema(s, p, gesetz): s.partei_thema = dict(getattr(s, "partei_thema", None) or {}, **{p: gesetz})

def _ziele(s, p, ziele):
    alt = list(MM.ZIELMILIEUS.get(p) or [])
    if not isinstance(ziele, (list, tuple)): return "ziele_ungueltig"
    neu = [m for m in ziele if m not in alt]; weg = [m for m in alt if m not in ziele]; ch = PO.chef(s, p)
    if not neu and not weg: return "ziele_gleich"
    g = PA.ziele_grund(p, list(ziele), neu, ch["milieu"] if ch and ch["milieu"] in alt else None)
    if g is None and PA.haupt_fest(p) in weg: g = "haupt_fest"
    if g is None and any(PA._gesperrt(s, p, m) for m in neu + weg): g = "ziele_gesperrt"
    return g or {"grund": None, "folgen": {"neu": neu, "weg": weg, "groll": 15}}
@aktion("zielmilieus_setzen", "Parteizentrale", _ziele, lambda s, p: {"ziele": {"art": "mehrfach", "werte": list(W.MIL), "min": 1, "max": PA.PLATZ.get(A.TYP.get(p), 2)}})
def ziele(s, p, ziele): PA.ziele_setzen(s, p, list(ziele))

@folge_von("zielmilieu")
def _ziel(s, fr, a, par):
    p = fr["partei"]; m, weg = fr["intern"]["neu"], fr["intern"]["weg"]; ziel = list(MM.ZIELMILIEUS.get(p) or [])
    for x in list(getattr(s, "ziel_konto", {})):
        if x[0] == p: s.ziel_konto[x] = 0.0
    if m in ziel or (weg and weg not in ziel): return
    if a == "aufnehmen": PA.ziel_wechseln(s, p, m, weg); s.melde(f"{p} nimmt {m} als Zielmilieu auf" + (f" und gibt {weg} auf" if weg else ""))
    else:   # wer verliert, bekommt Groll (Doc Parteitypen, Zeile Wachsen)
        for k in ("prag", "prinz", "kompr"): PO.gruppen_groll_plus(s, SP.fraktion(p), m, k, 15)

# ---- Rat ----
def _rat(s, p):
    if p not in PO.rat(s): return "kein_rat"
    if "Ultraorthodoxe" in (A.ZIEL.get(p) or []) and _V.HAUPT.get(SP.fraktion(p)) != p: return "gemeinsame_fraktion"
    return {"grund": None, "farbe": "schwarz" if "Ultraorthodoxe" in (A.ZIEL.get(p) or []) else "rot", "folgen": {"neue_partei_des_rats": "Ultraorthodoxe" in (A.ZIEL.get(p) or [])}}
@aktion("rat_ablegen", "Parteizentrale", _rat, grundsatz=lambda s, p: None if p in PO.rat(s) else "kein_rat")
def rat_ablegen(s, p):
    if "Ultraorthodoxe" not in (A.ZIEL.get(p) or []): PO.rat_weg(s, p); return
    return {"neue_partei": PO.rat_gruendet(s, p)}
