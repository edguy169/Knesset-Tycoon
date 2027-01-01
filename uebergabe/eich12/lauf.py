"""Eichrunde 1.2, ein Lauf. Spielt eine Partie ohne Spieler bis Ende 2027 und schreibt eine Zeile JSON mit allem, was die Eichung braucht.
python lauf.py <Variante> <Startwert> <Zieldatei>. Die Varianten stehen in varianten.json, sie setzen Werte des Wahlmodells (KT_WAHLNEU)."""
import json, os, sys, time, datetime, collections, warnings
warnings.filterwarnings("ignore")
HIER = os.path.dirname(os.path.abspath(__file__)); WURZEL = os.path.dirname(os.path.dirname(HIER))
var, saat, ziel = sys.argv[1], int(sys.argv[2]), sys.argv[3]; ende = datetime.date(*(int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else "2027-12-31").split("-")))
v = json.load(open(os.path.join(HIER, "varianten.json"), encoding="utf-8"))[var]
if v.get("wahl"): os.environ["KT_WAHLNEU"] = json.dumps(v["wahl"])
for k, x in (v.get("umwelt") or {}).items(): os.environ[k] = x
sys.path.insert(0, WURZEL); os.chdir(WURZEL)
from kern import spiel, waehler as W, politiker as PO, parteien as PA, land as LD, themen as TH
import kern.modell as MM
A = sys.modules["abgeleitet"]; t0 = time.time(); s = spiel.neues_spiel(saat)
E = {"var": var, "saat": saat, "wahlen": [], "umfragen": [], "regierungen": [], "ereignisse": [], "jahre": [], "raete": [], "ohne_gb": 0, "fronten": 0}
def milieus():
    d = getattr(s, "wahl_milieu_partei", None) or {}; out = {}
    for m in W.MIL:
        t = sum(d[p].get(m, 0.0) for p in d) or 1.0; out[m] = {p: round(100 * d[p].get(m, 0.0) / t, 1) for p in d if d[p].get(m, 0.0) / t >= 0.01}
    return out
WICHTIG = ("Die Wähler geben", " gründet ", "spaltet sich ab", "löst sich auf", "fusioniert", "schließt sich", "platzen", "Neuwahlen zu erzwingen", "Misstrauen", "löst die Knesset auf", "Regierung ", "Erweiterung", "Nachverhandlung", "keine Neuwahl",
           "Haltung", "beginnt einen", "Unruhen", "als Zielmilieu", "getrennt an", "wechselt zu", "Ministerpräsident")
nw = 0; c = len(s.chronik); jahr = s.datum.year; alt_reg = None; woche = 0; fehler = None
try:
    while s.datum < ende:
        spiel.woche(s); woche += 1
        for d, x in s.chronik[c:]:
            if x.startswith("Rat "): E["raete"].append([str(d), x[:160]])
            elif any(k in x for k in WICHTIG): E["ereignisse"].append([str(d), x[:200]])
        c = len(s.chronik)
        E["fronten"] = max(E["fronten"], len(LD.einsaetze(s)))
        if s.umfragen and (not E["umfragen"] or E["umfragen"][-1][0] != str(s.umfragen[-1][0])): E["umfragen"].append([str(s.umfragen[-1][0]), {L: n for L, n in s.umfragen[-1][1].items() if n}])
        if getattr(s, "wahlen_gezaehlt", 0) != nw:
            nw = s.wahlen_gezaehlt
            E["wahlen"].append({"datum": str(s.datum), "sitze": {L: n for L, n in s.sitze.items() if n}, "parteien": {p: n for p, n in (getattr(s, "sitze_parteien", None) or {}).items() if n}, "anteile": {L: round(100 * float(x), 2) for L, x in (s.wahl_anteile or {}).items()},
                                "listen": {L: list(ps) for L, ps in (getattr(s, "listen", None) or {}).items() if len(ps) > 1}, "milieus": milieus()})
        r = s.regierung; k = (r.get("kopf"), tuple(r.get("koalition") or ()), str(r.get("ab")))
        if k != alt_reg:
            alt_reg = k; E["regierungen"].append([str(s.datum), k[0], list(k[1]), list(r.get("tolerierer") or ()), dict(collections.Counter((r.get("ressorts") or {}).values())), bool(r.get("minderheit")), list(r.get("ohne_gb") or ())])
            if r.get("ohne_gb"): E["ohne_gb"] += 1
        if s.datum.year != jahr:
            jahr = s.datum.year; L = s.land
            E["jahre"].append({"jahr": jahr, "parteien": sum(p not in W.AUS_PARTEIEN for p in W.PARTEIEN), "milieus": milieus(), "land": {x: round(float(L[x]), 2) for x in ("wachstum", "arbeitslos", "schuld", "inflation") if x in L},
                "wohnen": {x: round(float(y), 1) for x, y in (getattr(s, "wohnpreis", None) or {}).items()}, "themen": [t[0] for t in getattr(s, "themen", [])], "bedrohung": {e: round(float(LD.bedrohung(s, e))) for e in s.bedrohung},
                "mitglieder": {p: round(sum(f["mitglieder"].values())) for p, f in s.fin.items() if p in W.PARTEIEN}, "konto": {p: round(f["konto"] / 1e6, 1) for p, f in s.fin.items() if p in W.PARTEIEN},
                "typen": {p: A.TYP.get(p) for p in W.PARTEIEN if p not in W.AUS_PARTEIEN}, "position": {p: {a: round(float(y)) for a, y in A.POS[p].items() if a in "WRSFN"} for p in W.PARTEIEN if p in A.POS and p not in W.AUS_PARTEIEN},
                "chefs": {p: [q["name"], round(q["bek"]), round(q["bel"])] for p in W.PARTEIEN for q in [PO.chef(s, p)] if q}, "luecke": round(sum(PO.luecke(s).values()), 1), "verdruss": {m: round(float(x)) for m, x in (getattr(s, "verdruss", {}) or {}).items()}, "beteiligung": {m: round(100 * float(sum(W.M.D["anteile"][m].get(a, 0) * b for a, b in W.M.D["beteiligung"][m].items()) / max(1e-9, sum(W.M.D["anteile"][m].get(a, 0) for a in W.M.D["beteiligung"][m]))), 1) for m in W.MIL}, "empoerung": {m: round(float(x)) for m, x in (getattr(s, "empoerung", {}) or {}).items()},
                "anteile": {m: {k: round(100 * float(x), 1) for k, x in W.M.D["anteile"][m].items()} for m in W.MIL}, "bindung": {p: {m: round(100 * float(W.np.mean(W.fl_werte(m, p))), 1) for m in W.MIL} for p in W.PARTEIEN if p not in W.AUS_PARTEIEN},
                "laune": {p: {m: round(float(W.ZUSATZ[[g for g, x in enumerate(W.GRUPPEN) if x[0] == m], W.PARTEIEN.index(p)].mean()), 2) for m in W.MIL} for p in W.PARTEIEN if p not in W.AUS_PARTEIEN} if W.ZUSATZ is not None and W.ZUSATZ.shape[1] == len(W.PARTEIEN) else {},
                "fluegel": {m: {f["name"]: round(100 * f["anteil"], 1) for f in W.M.D["fluegel"][m]} for m in W.MIL}, "stimmung_s": round(float(getattr(s, "delta_gerechnet", 0.0) or 0.0), 1), "kasse": round(float(L.get("defizit", 0.0)), 1),
                "koalition": list(s.regierung.get("koalition") or ()),
                "gesetze": {g: x for g, x in getattr(s, "erledigt", {}).items() if isinstance(x, (int, float, str))}})
except Exception:
    import traceback; fehler = traceback.format_exc()[-1500:]
E.update(wochen=woche, dauer=round(time.time() - t0, 1), fehler=fehler)
tmp = ziel + ".tmp"; json.dump(E, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, default=str); os.replace(tmp, ziel)
