"""Liest den Spielstand und gibt je Bildschirm ein Dict für die Seite zurück, ansicht(partie, bildschirm, **parameter).
Schreibt nie in s und zieht keinen Zufall aus s.zufall (der Rahmen in ansicht() sichert beides zusätzlich ab).
Parteien, Politiker, Gesetze, Regionen und Milieus gehen mit internem Namen hinaus, die Seite holt den Anzeigenamen aus dem Katalog.
Texte sind Schlüssel in der Form §Text§, übersetzt wird erst in der Seite."""
import contextlib, datetime, hashlib, math, random, re, sys
from kern import spiel  # lädt alle Module des Kerns in der richtigen Reihenfolge
from kern import (waehler as W, land as LD, finanzen as FI, politiker as PO, koalition as KO, kommunal as KM, gesetze as GZ, umfragen as UM,
                  wahlkampf as WK, themen as TH, personen as PE, buendnis as BU, regierung as RG, rotelinien as RL, wahl as WA, modell as MM)
from . import namen as N, betraege as B, gesetz_text as GT
from kern import spieler as _SP
A = sys.modules["abgeleitet"]; V = RG._V
SEITEN = {}
def sicht(*namen):
    def d(fn):
        for n in namen: SEITEN[n] = fn
        return fn
    return d

class Blick:
    """Was jede Ansicht braucht, einmal ausgerechnet"""
    def __init__(b, partie, bildschirm, param):
        b.partie, b.name, b.p = partie, bildschirm, param; b.s = s = partie.s
        b.spr = (partie.optionen or {}).get("sprache", "de")
        sp = partie.spieler or []
        b.zuschauer = not sp
        b.ich = next((x["partei"] for x in sp if x["nr"] == partie.am_zug), sp[0]["partei"] if sp else None)
        if b.ich and b.ich not in A.POS: b.ich = N.FRAKTION.get(b.ich, b.ich)
        b.listen = getattr(s, "listen", None) or W._START_LISTEN
        b.f = PO.FRAKTION_DER_PARTEI.get(b.ich) if b.ich else None
        b.koal = tuple(s.regierung.get("koalition") or ()); b.kopf = b.koal[0] if b.koal else None
        b.tol = tuple(s.regierung.get("tolerierer") or ())
        b.uebergang = bool(s.regierung.get("uebergang") or s.regierung.get("geschaeftsfuehrend"))
        b.halter = dict(s.regierung.get("ressorts") or {})
        b.sz = sitze_fraktionen(s)
        rot = getattr(s, "rotation", None)
        b.rolle = ("kopf" if b.f and b.f == b.kopf else "wechsel" if rot and b.f and rot.get("zweiter") == b.f else "partner" if b.f in b.koal and b.f else "tolerierer" if b.f in b.tol and b.f else "opposition")
    def person(b, name): return PO.person(b.s, name)

def sitze_fraktionen(s):
    """Sitze je Fraktion heute, vor der ersten Wahl die der 19. Knesset"""
    if s.sitze: return {f: n for f, n in KO.sitze_f(s).items() if n}
    ps = FI.partei_sitze(s); d = {}
    for p, n in ps.items():
        f = PO.FRAKTION_DER_PARTEI.get(p, p); d[f] = d.get(f, 0) + n
    return {f: round(n) for f, n in d.items() if round(n)}
def parteien_aktiv(s): return [p for p in dict.fromkeys(list(W.PARTEIEN) + (["Zehut"] if "Zehut" in A.POS else [])) if p in A.POS and p not in BU.RUHEND]
def liste_von(b, p): return next((L for L, ps in b.listen.items() if p in ps), None)
def fl(x): return None if x is None else float(x)
def runde(x, n=0): return None if x is None else round(float(x), n)
def iso(d): return d.isoformat() if hasattr(d, "isoformat") else d
def c(f, k): return {"f": f, "k": k if k.startswith("§") or not k else f"§{k}§"}
def stufen(x, *paare):
    """paare (Grenze, Farbe, Text) aufsteigend, die erste Grenze über x gilt"""
    for g, f, k in paare:
        if g is None or x < g: return c(f, k)
def pos(p): return {a: round(A.POS[p][a]) for a in "WRSFN"} if p in A.POS else None
def pos_liste(b, L):
    ps = [p for p in b.listen.get(L, [L]) if p in A.POS]
    if not ps: return pos(V.HAUPT.get(L)) if V.HAUPT.get(L) in A.POS else None
    sz = FI.partei_sitze(b.s); g = {p: sz.get(p, 0) + .5 for p in ps}; t = sum(g.values())
    return {a: round(sum(g[p] * A.POS[p][a] for p in ps) / t) for a in "WRSFN"}
STUFE = {3: "§Kernachse§", 2: "§Nebenachse§", 1: "§Randachse§"}
def groll_farbe(g):   # Vorschlag, das Konzept nennt nur grün bis schwarz. 40 und 80 sind die Grenzen für Flügel und Abspaltung
    return stufen(g, (20, "gruen", "kein Groll"), (40, "gelb", "leicht"), (60, "orange", "spürbar"), (80, "rot", "stark"), (None, "schwarz", "kurz vor dem Bruch"))
TYP = {"Programm": "§Programmpartei§", "Personen": "§Personenpartei§", "Klientel": "§Klientelpartei§", "Brücke": "§Brückenpartei§", "Protest": "§Protestpartei§"}
AMT_TEXT = {"Ministerpräsident": "§Ministerpräsident§", "Wechsel-Ministerpräsident": "§Wechsel-Ministerpräsident§", "Bürgermeister": "§Bürgermeister§", "Vize-Bürgermeister": "§Vize-Bürgermeister§",
            "Vorsitz Regionalrat": "§Vorsitz im Regionalrat§", "Oppositionsführer": "§Oppositionsführer§", "Staatspräsident": "§Staatspräsident§", "Minister": "§Minister ohne Geschäftsbereich§"}
def amt(b, q):
    a = q.get("amt")
    if a in AMT_TEXT: return {"k": AMT_TEXT[a]}
    if a: return {"r": a}
    return {"k": "§Vorsitz§"} if q.get("chef") else None
ANTEIL = {"prag": "§pragmatisch§", "prinz": "§prinzipientreu§", "kompr": "§kompromisslos§", "boyk": "§Boykott§"}
def wuerfel(*x): return random.Random(int(hashlib.md5("|".join(map(str, x)).encode()).hexdigest(), 16))   # eigener Zufall, immer gleich

# ---------- Rahmen ----------
def listen_mitglieder(b, L):
    """Parteien hinter einem Namen, eine Liste von heute, eine Fraktion oder eine Liste von früher. Dazu, ob es sie noch gibt."""
    s = b.s
    if len(b.listen.get(L) or []) > 1: return list(b.listen[L]), True
    m = V.MITGLIEDER.get(L) or []
    if len(m) > 1: return list(m), bool(V.SITZE.get(L)) or any(set(x) == set(m) for x in b.listen.values())
    for w in reversed((getattr(b.partie, "optionen", None) or {}).get("wahlen") or []):
        if len((w.get("listen") or {}).get(L) or []) > 1: return list(w["listen"][L]), False
    x = W._START_LISTEN.get(L) or []; return (list(x), False) if len(x) > 1 else ([], False)
def katalog(b):
    s = b.s; pa = {}
    alle = set(A.POS) | set(b.listen) | set(s.sitze) | set(V.F) | {L for _, u in s.umfragen[-60:] for L in u} | {q["partei"] for q in s.politiker if q.get("partei")}
    alle |= {L for x in (getattr(b.partie, "optionen", None) or {}).get("wahlen", []) for L in x["sitze"]}
    alle |= {x for m in getattr(s, "raete", {}).values() for x in m} | {h for h in (s.regierung.get("koalition") or ())} | set(N.FARBE)
    alle |= {x for w in (getattr(b.partie, "optionen", None) or {}).get("wahlen", []) for x in w.get("listen", {})}
    aktiv = set(parteien_aktiv(s)); N.farben_verteilen(b.partie, [x for x in list(b.listen) + sorted(aktiv) + [f for f in V.F if V.SITZE.get(f)]])
    for p in alle:
        pa[p] = {"name": N.partei(p, b.partie), "farbe": N.farbe(p, b.partie), "logo": N.logo(p, b.partie)}
        ps = listen_mitglieder(b, p)[0]
        if len(ps) > 1 and not N._ui(b.partie, p).get("farbe"):   # eine Liste trägt die Farbe ihrer stärksten Partei, Jamia ihr eigenes Grün
            st = FI.partei_sitze(s); um = getattr(s, "umfrage_partei_sitze", None) or {}
            jamia = p == "Vereinte Liste" or set(ps) == {"Hadash", "Ra'am", "Balad", "Ta'al"}
            pa[p]["farbe"] = N.FARBE["Vereinte Liste"] if jamia else N.farbe(max(ps, key=lambda q: (st.get(q, 0), um.get(q, 0))), b.partie)
        if p not in aktiv and len(ps) > 1: pa[p]["liste"] = True   # 474 keine Partei, ein Klick öffnet das Fenster der Liste
    pol = {q["name"]: {"name": N.politiker(q["name"]), "bild": N.aussehen_aus(q["name"], q, b.partie, s.datum.year), "partei": q.get("partei")} for q in s.politiker}
    for r, x in getattr(s, "buergermeister", {}).items():
        if x and x["name"] not in pol: pol[x["name"]] = {"name": N.politiker(x["name"]), "bild": N.aussehen_aus(x["name"], x, b.partie, s.datum.year), "partei": x.get("partei")}
    if s.praesident not in pol: pol[s.praesident] = {"name": N.politiker(s.praesident), "bild": N.aussehen_aus(s.praesident, {"jahrgang": 1939}, b.partie, s.datum.year), "partei": None}
    return {"parteien": pa, "politiker": pol, "listen": {L: list(ps) for L, ps in b.listen.items() if len(ps) > 1}, "stufen": {g: [[N.option(g, i, b.spr) for i in range(len(e["opts"]))], e["start"], e["opts"][0][0] == "ja"] for g, x in A.G.items() for e in [next(iter(x["achsen"].values()), None)] if e and not e["betrag"]}, **katalog_fest(b.spr)}
def katalog_fest(spr):
    return {"milieus": {m: N.milieu(m, spr) for m in LD.MIL}, "regionen": {r: N.region(r, spr) for r in W.M.D["regionen"]},
            "ressorts": {r: N.ressort(r, spr) for r in N.RESSORT}, "gesetze": {g: N.gesetz(g, spr) for g in A.G}, "gesetztexte": {g: GT.text(g, spr) for g in A.G}}
def kopf(b):
    s = b.s; t = s.termine.get("knesset"); f = s.fin.get(b.ich) if b.ich else None; n = len(b.partie.spieler or [])
    return {"datum": iso(s.datum), "woche": s.datum.isocalendar()[1], "wahl": iso(t), "wahl_wochen": max(0, (t - s.datum).days // 7) if t else None, "vorgezogen": bool(t and (getattr(s, "neuwahl_ab", None) or (0, 0))[1] == t), "partei": b.ich,
            "konto": fl(f["konto"]) if f else None, "am_zug": b.partie.am_zug, "spieler_zahl": n, "letzter": n < 2 or not any(x["nr"] > b.partie.am_zug and x["nr"] not in (getattr(b.partie, "pause", None) or {}) for x in b.partie.spieler), "pausen": [{"nr": x["nr"], "partei": x["partei"], "bis": iso(b.partie.pause[x["nr"]])} for x in b.partie.spieler or [] if x["nr"] in (getattr(b.partie, "pause", None) or {})], "zuschauer": b.zuschauer,
            "tutorial": (b.partie.optionen or {}).get("tutorial")}

def themen_wahlkampf(s):
    """Themen, über die gerade geredet wird, und die eigenen der Parteien"""
    return list(dict.fromkeys([t[0] for t in getattr(s, "themen", None) or []] + [g for g in (getattr(s, "partei_thema", None) or {}).values() if g]))
def ansicht(partie, bildschirm, **param):
    if bildschirm not in SEITEN: raise KeyError(bildschirm)
    fn = SEITEN[bildschirm]
    if partie is None or getattr(partie, "s", None) is None: return fn(None, param) or {}
    s = partie.s; geteilt = []; fi0 = FI._S[0]; FI._S[0] = s; z = s.zufall.getstate(); rk = s.__dict__.get("_rot_kosten"); rk = dict(rk) if rk is not None else None
    try:
        from kern import einzeln   # 144 während einer Verhandlung zeigt die Seite jede Partei für sich
        teilen = einzeln.verhandlung(s) if any((q.get("daten") or {}).get("einzeln") for q in partie.fragen()) else contextlib.nullcontext()
        teilen.__enter__(); geteilt.append(teilen)
        b = Blick(partie, bildschirm, param); f = frage_zur_seite(b, bildschirm, param.get("frage"))
        if f and bildschirm in ("Abstimmung", "Gesetz") and f["daten"].get("gesetz") and not param.get("gesetz"): param["gesetz"], param["d"] = f["daten"]["gesetz"], f["daten"].get("richtung")
        d = fn(b, param) or {}
        if "umleiten" in d: return d
        d["kopf"] = kopf(b); d["katalog"] = katalog(b)
        if f and f["art"] == "runde":
            from . import sicht_knesset as SK; d["runde_hilfe"] = SK.runde_hilfe(b, f, param)
        if f: d["frage_"] = f; d["fraktion_ich"] = f["fraktion"]; d["frage_hilfe"] = {x: {"gesetze": list(A.prioritaeten(V.HAUPT[x]))[:4], "alle": [g for g in A.G if A.haltung(V.HAUPT[x], g)] if x == f["fraktion"] else [], "neutral": [g for g in A.G if not A.haltung(V.HAUPT[x], g)] if x == f["fraktion"] else [], "themen": themen_wahlkampf(s) if x == f["fraktion"] else [], "sitze": V.SITZE.get(x, 0), "teile": fraktion_teile(b, x), "liste": next((L for L, ps in b.listen.items() if len(ps) > 1 and x in ps and not mit_fraktion(s, ps)), None), "wunsch": list((V.WR.get(x) or ([],))[0])} for x in V.F if V.HAUPT.get(x) in A.POS}
        return d
    finally:
        if geteilt: geteilt[0].__exit__(None, None, None)
        s.zufall.setstate(z); FI._S[0] = fi0
        if rk is None: s.__dict__.pop("_rot_kosten", None)
        else: s._rot_kosten.clear(); s._rot_kosten.update(rk)

# ---------- Spielfenster ----------
def sitze_teilen(n, gewicht):
    """473 Sitze einer Liste auf ihre Parteien, größter Rest, die Summe stimmt immer"""
    t = sum(gewicht.values()); n = int(round(n))
    if not t or not n: return {p: 0 for p in gewicht}
    x = {p: n * g / t for p, g in gewicht.items()}; out = {p: int(v) for p, v in x.items()}
    for p in sorted(x, key=lambda p: (out[p] - x[p], -gewicht[p]))[:n - sum(out.values())]: out[p] += 1
    return out
def umfrage_prozent(b, L):
    """122 Anteil der Liste in der letzten Umfrage und wen ihre Wähler bei getrenntem Antritt wählen würden, None ohne Umfrage"""
    from kern import listenereignis as LE
    ro = getattr(b.s, "umfrage_anteile", None) or {}; x = ro.get(L)
    if x is None: return None
    x = 100 * x * (1 - W.ANDERE_ANTEIL); ps = b.listen.get(L) or []
    if len(ps) < 2: return [round(x, 1), None]
    va = UM.getrennt(b.s)[0]; t = sum(va.get(p, 0) for p in ps) or 1
    return [round(x, 1), sorted([[p, round(x * va.get(p, 0) / t, 1)] for p in ps], key=lambda y: -y[1])]
def umfrage_schluessel(b, L, n):
    """Sitze je Partei nur nach vereinbartem Schlüssel"""
    ps = b.listen.get(L) or []
    if len(ps) < 2 or n is None: return None
    from kern import listenereignis as LE
    x = LE.sitze_in_liste(b.s, ps, n, UM.getrennt(b.s)[0]); return [[p, k] for p, k in sorted(x.items(), key=lambda y: -y[1])] if x is not None else None
def umfrage_teile(b, L, n):
    """Sitze je Partei einer gemeinsamen Liste in einer Umfrage, dieselbe Aufteilung wie am Wahltag (480), sonst None"""
    ps = b.listen.get(L) or []
    if len(ps) < 2 or n is None: return None
    from kern import listenereignis as LE
    x = LE.sitze_in_liste(b.s, ps, n)
    if x is not None: return [[p, k] for p, k in sorted(x.items(), key=lambda y: -y[1])]
    va = UM.getrennt(b.s)[0]; return [[p, k] for p, k in sorted(sitze_teilen(n, {p: va.get(p, 0) + .01 for p in ps}).items(), key=lambda x: -x[1])]   # 54 nach den echten Stimmen
def fraktion_teile(b, f):
    """Parteien einer gemeinsamen Fraktion mit ihren Sitzen, die Summe ist die Fraktion"""
    ps = [p for p in V.MITGLIEDER.get(f) or []]; sz = FI.partei_sitze(b.s)
    if len(ps) < 2: return None
    return [[p, n] for p, n in sorted(sitze_teilen(V.SITZE.get(f, 0), {p: sz.get(p, 0) for p in ps}).items(), key=lambda x: -x[1]) if n]
def mit_fraktion(s, ps):
    """Bildet diese Liste eine gemeinsame Fraktion, None bei einer einzelnen Partei"""
    return bool((getattr(s, "listen_form", None) or {}).get("+".join(sorted(ps)), True)) if len(ps) > 1 else None
def umfrage_tabelle(b, eintrag=None):
    s = b.s; um = eintrag or (s.umfragen[-1] if s.umfragen else None); ps = FI.partei_sitze(s)
    jetzt = lambda L: s.sitze[L] if L in s.sitze else round(sum(ps.get(p, 0) for p in b.listen.get(L, [])))
    ls = [L for L in (um[1] if um else b.listen) if L in b.listen or (um and um[1][L])]
    z = [{"liste": L, "sitze": round(um[1][L]) if um else None, "jetzt": jetzt(L), "pos": pos_liste(b, L), "ich": bool(b.ich and (b.ich in b.listen.get(L, [L]))), "parteien": b.listen.get(L, [L]), "teile": umfrage_teile(b, L, round(um[1][L])) if um else None, "fraktion": mit_fraktion(s, b.listen.get(L, [L]))} for L in ls]
    z = [x for x in z if x["sitze"] or x["jetzt"]]
    z.sort(key=lambda x: (-(x["sitze"] or 0), -x["jetzt"])); return {"datum": um[0] if um else None, "zeilen": z}
def vergleich(b, *andere, selbst=None):
    """117 Zum Vergleich neben den Achsen: die Partei der angesehenen Person und die eigene."""
    z = []
    for q in andere:
        if q and q != selbst and q != b.ich and pos(q): z.append({"partei": q, "pos": pos(q), "ich": False})
    if b.ich and b.ich != selbst and pos(b.ich): z.append({"partei": b.ich, "pos": pos(b.ich), "ich": True})
    return z

def partei_karte(b, p):
    s = b.s; ch = PO.chef(s, p); L = liste_von(b, p); um = s.umfragen[-1][1] if s.umfragen else {}
    ups = getattr(s, "umfrage_partei_sitze", None) or {}
    f = PO.FRAKTION_DER_PARTEI.get(p); n = round(FI.partei_sitze(s).get(p, 0))
    return {"partei": p, "seite": c("blau", "Regierung") if f in b.koal else c("gelb", "toleriert") if f in b.tol else c("grau", "Opposition") if n else c("grau", "nicht in der Knesset"), "chef": ch["name"] if ch else None, "sitze": round(FI.partei_sitze(s).get(p, 0)), "umfrage": round(ups[p]) if p in ups else um.get(L), "typ": TYP.get(A.TYP.get(p), ""),
            "pos": pos(p), "vgl": vergleich(b, selbst=p), "mitglieder": round(sum(s.fin[p]["mitglieder"].values())) if p in s.fin else None, "liste": L, "liste_partner": len(b.listen.get(L, [])) > 1, "partner": [x for x in b.listen.get(L, []) if x != p], "umfrage_liste": len(b.listen.get(L, [])) > 1 and not any(x in ups for x in b.listen[L] if x != L),   # die Umfrage nennt dann nur die gemeinsame Liste
           
            "aemter": [[q["amt"], q["name"]] for q in PO.aktive(s, p) if q.get("amt") in A.RESSORTS or q.get("amt") in ("Ministerpräsident", "Wechsel-Ministerpräsident", "Oppositionsführer")]}
def wk_frei(b, p):
    d = WK.liste_von(b.s, p); return fl(d["budget"]) if d else None
BEREICHE = [("Protest", "orange", "§Protest§", "sicherheit"), ("Anschlag", "rot", "§Sicherheit§", "sicherheit"), ("Rakete", "rot", "§Sicherheit§", "sicherheit"), ("Einsatz", "rot", "§Sicherheit§", "sicherheit"),
            ("Angriff", "rot", "§Sicherheit§", "sicherheit"), ("Vergeltung", "rot", "§Sicherheit§", "sicherheit"), ("Welle von", "rot", "§Sicherheit§", "sicherheit"), ("Überfall", "rot", "§Sicherheit§", "sicherheit"), ("Unruhen", "orange", "§Protest§", "sicherheit"),
            ("Ermittlung", "grau", "§Skandal§", "parteien"), ("Anklage", "grau", "§Skandal§", "parteien"), ("gesperrt", "grau", "§Skandal§", "parteien"), ("Verurteil", "grau", "§Skandal§", "parteien"), ("Freispruch", "grau", "§Skandal§", "parteien"),
            ("Staatskontrolleur", "grau", "§Skandal§", "parteien"), ("begnadigt", "grau", "§Skandal§", "parteien"), ("PR-Aktion", "gruen", "§PR-Aktion§", "parteien"), ("Aktuelles Thema", "grau", "§Thema§", "gesetze"),
            ("bringt", "blau", "§Gesetz§", "gesetze"), ("angenommen", "blau", "§Gesetz§", "gesetze"), ("abgelehnt", "blau", "§Gesetz§", "gesetze"), ("ändert die Haltung", "grau", "§Haltung§", "gesetze"),
            ("Kommunalwahl", "gelb", "§Kommunal§", "wahlen"), ("Ergebnis ", "gelb", "§Kommunal§", "wahlen"), ("Rat ", "gelb", "§Kommunal§", "wahlen"), ("Stimmteilung", "blau", "§Wahl§", "wahlen"), ("Bürgermeister", "gelb", "§Kommunal§", "wahlen"),
            ("Knessetwahl", "blau", "§Wahl§", "wahlen"), ("Listen", "blau", "§Wahl§", "wahlen"), ("Liste ", "blau", "§Wahl§", "wahlen"), ("Regierung", "blau", "§Regierung§", "wahlen"), ("Bestätigung", "blau", "§Regierung§", "wahlen"),
            ("Neuwahl", "blau", "§Regierung§", "wahlen"), ("Knesset", "blau", "§Regierung§", "wahlen"), ("Koalition", "blau", "§Regierung§", "wahlen"), ("Haushalt", "grau", "§Haushalt§", "land"), ("Bevölkerung", "grau", "§Land§", "land"), ("Wirtschaft", "grau", "§Land§", "land"),
            ("USA", "grau", "§Ausland§", "ausland"), ("EU ", "grau", "§Ausland§", "ausland"), ("Russ", "grau", "§Ausland§", "ausland"), ("Rote Linie", "grau", "§Ausland§", "ausland"), ("Iran", "grau", "§Ausland§", "ausland"),
            ("Golfstaaten", "grau", "§Ausland§", "ausland"), ("Friedens", "grau", "§Ausland§", "ausland"), ("tritt aus", "blau", "§Austritt§", "parteien"), ("wechselt", "blau", "§Wechsel§", "parteien")]
def meldung(b, e):
    t = e[1]; f, k, g = next(((f, k, g) for w, f, k, g in BEREICHE if w in t), ("grau", "§Parteien§", "parteien"))
    return {"datum": e[0], "text": N.meldung(e, b.spr), "chip": c(f, k), "gruppe": g}
SCHWER = ("Anschlag", "Überfall", "stirbt")
def meldungen(b, n=None, ab=None):
    out = []
    for e in reversed(b.s.chronik):
        if ab and e[0] < ab: break
        m = meldung(b, e)
        if m["text"] and (not out or out[-1]["text"] != m["text"]): out.append(m)
        if n and len(out) >= n: break
    return out
def termine(b):
    """Feste Termine (Doc-Änderung 418 und 424), je [Datum, Schlüssel, Farbe, Art, Bildschirm]"""
    s = b.s; w = lambda n: datetime.timedelta(weeks=n); t = s.termine.get("knesset"); out = []
    if t:
        out += [(t - w(14), "§Wahlkampf beginnt§", "blau", "knesset", "Wahlkampf"), (t - w(PO.LISTEN_WOCHEN), "§Ereignis Listen§", "blau", "knesset", "Listen"),
                (t - w(2), "§Stimmteilungsabkommen§", "blau", "knesset", "Stimmteilung"), (t, "§Knessetwahl§", "blau", "knesset", "Wahlabend")]
        if not getattr(s, "wahlen_gezaehlt", 0): out = [x for x in out if x[1] != "§Ereignis Listen§"]   # vor der Startwahl stehen die Listen fest (240)
    for k, d in s.termine.items():
        if not k.startswith("kommunal ") or not d: continue
        wo_ = "" if len(KM.BEZIRK) == 1 else ", " + ", ".join(N.region(r, b.spr) for r in KM.BEZIRK.get(k[9:], ([],))[0])   # Arcade, jeder Bezirk wählt an einem eigenen Tag
        out += [(d - w(14), "§Wahlkampf in den Städten beginnt§" + wo_, "gelb", "kommunal", "WahlkampfKommunal"), (d - KM.LISTEN_FRIST_K, "§Listen zu den Kommunalwahlen§" + wo_, "gelb", "kommunal", "KommunalListen"),
                (d - w(2), "§Stimmteilung in den Städten§" + wo_, "gelb", "kommunal", "KommunalStimmteilung"), (d, "§Kommunalwahlen§" + wo_, "gelb", "kommunal", "Kommunalwahl")]
    if getattr(s, "bestaetigung", None) and not b.uebergang: out.append((s.bestaetigung, "§Bestätigung der Regierung§", "blau", "regierung", "Bestaetigung"))
    bi = getattr(s, "koalsuche", None)
    if bi and bi.get("weiter"): out.append((bi["weiter"], f"§Versuch {{n}} der Regierungsbildung|n={bi['nr']}§", "gelb", "regierung", "Regierungsbildung"))
    pb = getattr(s, "praesident_bis", None)
    if pb: out += [(pb - w(8), "§Nominierung zur Präsidentenwahl§", "grau", "praesident", "Praesident"), (pb - w(4), "§Präsidentenwahl§", "grau", "praesident", "PraesidentWahl")]
    j = s.datum.year + (-s.datum.year) % 4
    uw = datetime.date(j, 11, 1); uw += datetime.timedelta(days=(0 - uw.weekday()) % 7 + 1)
    out += [(uw, "§Wahl in den USA§", "grau", "ausland", "Ressorts"), (datetime.date(j + 1 if s.datum > datetime.date(j - 3, 1, 20) else j - 3, 1, 20), "§neue Regierung in den USA§", "grau", "ausland", "Ressorts")]
    rot = getattr(s, "rotation", None)
    if rot and rot.get("wechsel") and rot["wechsel"].year < 9000: out.append((rot["wechsel"], "§Wechsel im Amt des Ministerpräsidenten§", "blau", "regierung", "Kabinett"))
    return [{"datum": iso(d), "k": k, "f": f, "art": a, "ziel": z, "wochen": max(0, (d - s.datum).days // 7)} for d, k, f, a, z in sorted(out, key=lambda x: x[0]) if d >= s.datum]

@sicht("Main", "MainSpieler")
def main(b, p):
    s = b.s; t = s.termine.get("knesset"); wo = (t - s.datum).days // 7 if t else None; wk = getattr(s, "wk", None)
    mehr = len(b.partie.spieler or []) > 1
    if (b.name == "Main") == mehr: return {"umleiten": "MainSpieler" if mehr else "Main"}
    hin = c("gelb", "Wahlwoche, Entscheidungen dieser Woche zählen noch") if t and wo == 0 else {"f": "gelb", "k": f"§Wahlkampf läuft, noch {{n}} Wochen|n={wo}§"} if t and wo <= 14 else c("gelb", "Regierungsbildung läuft") if getattr(s, "koalsuche", None) else None
    kt = min((d for k, d in s.termine.items() if k.startswith("kommunal ") and d and d >= s.datum), default=None); kw = (kt - s.datum).days // 7 if kt else None
    if not hin and kt and kw < 14: hin = {"f": "gelb", "k": f"§Wahlkampf in den Städten läuft, noch {{n}} Wochen|n={kw}§"}
    eig = b.ich or (max(b.sz, key=b.sz.get) if b.sz else None); eig = V.HAUPT.get(eig, eig)
    return {"hinweis": hin, "umfrage": umfrage_tabelle(b), "eigen": {**partei_karte(b, eig), "wk_frei": wk_frei(b, eig)} if eig else None, "zuschauer": b.zuschauer,
            "meldungen": meldungen(b, 4), "termine": [x for x in termine(b) if x["wochen"] <= 60][:5], "fragen": len(b.partie.fragen())}

def lager_von(L):
    """51 und 182. Drei Lager, die Regierung samt Tolerierern (rechts), der Herausforderer mit allen, die mit ihm können (links), und wer
    zu keinem gehört (ohne). Die Schlüssel heißen noch wie früher. Herausforderer ist die stärkste Liste außerhalb der Regierung."""
    return _lager()[0].get(L, "ohne")
def _lager():
    from kern import anzeige as _AZl
    s = _AZl._spiel(); r = s.regierung or {}; an = getattr(s, "umfrage_echt", None) or getattr(s, "umfrage_anteile", None) or {}
    listen = getattr(s, "listen", None) or W._START_LISTEN; reg = set()
    for f in list(r.get("koalition") or ()) + list(r.get("tolerierer") or ()): reg |= set(V.MITGLIEDER.get(f, [V.HAUPT.get(f)]))
    aus = {}; rest = []
    for L, ps in listen.items():
        if all(p in BU.RUHEND for p in ps): continue
        if ps[0] in reg: aus[L] = "rechts"
        else: rest.append(L)
    rest.sort(key=lambda L: -float(an.get(L, 0.0)))
    def kann(a, b):
        try: return KM.bw(listen[a][0], listen[b][0]) > -60 and KM.bw(listen[b][0], listen[a][0]) > -60   # dieselbe Grenze wie bei den Koalitionen
        except Exception: return False
    # 341 (Pascal, 1. Januar 2027, Regel aus 51) Es gelten dieselben Lager wie für die Wähler im Wahlmodell. Zum Herausforderer gehört, wer ihm
    # politisch näher steht als dem Regierungschef. Haredim und arabische Listen stehen für sich, eine Klientelpartei zählt nur dazu, wenn
    # beide gut miteinander können. Vorher reichte es, sich nicht zu hassen, 2015 standen so Haredim und Araber beim Herausforderer
    lag = W.AMT_LAGER
    kopf = next((L for L in rest if L in lag), None) or next((L for L in rest if any(M != L and kann(L, M) for M in rest)), rest[0] if rest else None)
    def dazu(L):
        if L in lag and kopf in lag: return lag[L] == lag[kopf]
        if kopf not in lag: return kann(L, kopf)
        try: return listen[L][0] in W._mm.KLIENTEL and min(KM.bw(listen[L][0], listen[kopf][0]), KM.bw(listen[kopf][0], listen[L][0])) >= 50
        except Exception: return False
    for L in rest: aus[L] = "links" if L == kopf or kopf and dazu(L) else "ohne"
    return aus, kopf
def lager_kopf(): return _lager()[1]
def lager_sitze(sitze):
    lag = {"rechts": 0, "links": 0, "ohne": 0}
    for L, n in sitze.items(): lag[lager_von(L)] += n
    return lag
@sicht("Nachrichten")
def nachrichten(b, p):
    s = b.s; ab = iso(s.datum - datetime.timedelta(weeks=8)); ms = meldungen(b, ab=ab); r = p.get("reiter", "alle")
    um = s.umfragen[-1][1] if s.umfragen else {}; lag = lager_sitze(um)
    mb = getattr(s, "monatsbilanz", None) or {}
    return {"reiter": r, "meldungen": ms if r == "alle" else [m for m in ms if m["gruppe"] == r], "fragen": fragen(b), "lager": {k: round(v) for k, v in lag.items()} if um else None, "lager_kopf": lager_kopf(), "termine": termine(b)[:9],
            "monat": {"monat": iso(s.datum)[:7], "tote": round(mb.get("tote", 0)), "anschlaege": round(mb.get("anschlaege", 0)), "raketen": round(mb.get("raketen", 0))}}
GRUPPE = {"PolitikOpp": "Politik", "VerteidigungOpp": "Verteidigung", "NeuwahlOpp": "Neuwahl", "KabinettOpp": "Kabinett", "KabinettPartner": "Kabinett", "KabinettRotation": "Kabinett", "ParteizentraleRat": "Parteizentrale",
          "Profil": "Politiker", "KommunalArcade": "Kommunalwahl", "WahlkampfListe": "Wahlkampf"}
def frage_zur_seite(b, seite, nr=None):
    fs = fragen(b); x = next((f for f in fs if nr is not None and str(f["id"]) == str(nr)), None)
    if x and GRUPPE.get(x["bildschirm"], x["bildschirm"]) == GRUPPE.get(seite, seite): return x
    return next((f for f in fs if GRUPPE.get(f["bildschirm"], f["bildschirm"]) == GRUPPE.get(seite, seite)), None)
def fragen(b):
    out = []
    for f in b.partie.fragen():
        d = dict(f.get("daten") or {})
        if f.get("art") in ("abstimmung", "zustimmung") and d.get("gesetz") in A.G and f.get("partei"):   # 475 Haltung der eigenen Partei, erwartete Mehrheit
            from .sicht_knesset import schaetzung, grund_partei, st_partner
            g, r = d["gesetz"], d.get("richtung") or 1; fk = PO.FRAKTION_DER_PARTEI.get(f["partei"], f["partei"]); h = GZ.stimmrichtung(f["partei"], g, r, getattr(b.s, "erledigt", {}))
            d["haltung"] = {"f": "gruen", "k": "§dafür§"} if h == r else {"f": "rot", "k": "§dagegen§"} if h else {"f": "grau", "k": "§egal§"}
            try: d["haltung_grund"] = grund_partei(fk, g, r, 1 if h == r else -1) if h else ""
            except Exception: d["haltung_grund"] = ""
            if f["art"] == "abstimmung":
                hz, ja, nein = schaetzung(b, g, r, PO.FRAKTION_DER_PARTEI.get(d.get("von"), d.get("von"))); mein = next((x for x in hz if x["fraktion"] == fk), None)
                n = mein["sitze"] if mein else 0; ja -= n * (mein["chip"]["f"] in ("gruen", "orange") if mein else 0); nein -= n * (mein["chip"]["f"] in ("rot", "schwarz") if mein else 0)
                d["mehrheit"] = {"ja": ja, "nein": nein, "ich": n, "noetig": KO.mehrheit_noetig(g, r) or (61 if g in A.GRUND61 else 0)}
        if d.get("stufe") and d.get("gesetz") in A.G: d["stufe"] = N.option(d["gesetz"], d["stufe"], b.spr)
        out.append({**f, "daten": d, "bekannt": f.get("bildschirm") in SEITEN, "fraktion": PO.FRAKTION_DER_PARTEI.get(f.get("partei"), f.get("partei"))})
    return out

def regionswahl(b):
    """Ergebnis je Region am letzten Wahltag, von der Brücke nach der Wahl gemerkt (bruecke.mitschrift)"""
    return (b.partie.optionen or {}).get("wahlen") or []
def rats_parteien(s, r):
    """Parteien der Ratskoalition mit Sitzen, eine gemeinsame Fraktion zählt mit allen ihren Parteien (466)"""
    rat = s.raete.get(r) or {}; return [x for f in s.ratskoalition.get(r) or () for x in ([f] if f in rat else f.split("+")) if rat.get(x)]
@sicht("Karte")
def karte(b, p):
    s = b.s; art = p.get("art") or ("wahl" if regionswahl(b) else "rat"); reg = p.get("region") or "Haifa"; w = regionswahl(b); lw = w[-1] if w else None
    bm = getattr(s, "buergermeister", {}); z = []
    for r in W.M.D["regionen"]:
        rat = s.raete.get(r) or {}; rs = (lw or {}).get("regionen", {}).get(r); st_ = max(rs, key=rs.get) if rs else None; rp = max(rat, key=rat.get) if rat else None
        lg = lage_wert(s, r)
        z.append({"region": r, "stadt": r in KM.STAEDTE, "wahl": st_, "rat": rp, "bm": (bm.get(r) or {}).get("name"), "bm_partei": (bm.get(r) or {}).get("partei"), "lage": lage_farbe(lg), "anteil": round(100 * W.M.D["regionen"][r]["anteile"].get(art, 0))})
    d = next(iter([t for k, t in s.termine.items() if k.startswith("kommunal ") and reg in KM.BEZIRK.get(k[9:], ([],))[0]]), None)
    rs = (lw or {}).get("regionen", {}).get(reg)
    return {"art": art, "region": reg, "stadt": reg in KM.STAEDTE, "wahltag": lw["datum"] if lw else None, "ergebnis": sorted(([k, v] for k, v in rs.items() if v >= .01), key=lambda x: -x[1])[:8] if rs else None,
            "rat": sorted(([k, v] for k, v in (s.raete.get(reg) or {}).items() if v), key=lambda x: -x[1]), "koalition": rats_parteien(s, reg), "vorsitz": next(({"name": q["name"], "partei": q.get("partei")} for q in s.politiker if q.get("heimat") == reg and q.get("amt") in ("Vize-Bürgermeister", "Vorsitz Regionalrat") and q["status"] == "aktiv"), None), "bm": (bm.get(reg) or {}).get("name"), "bm_partei": (bm.get(reg) or {}).get("partei"), "kommunal": iso(d), "zeilen": z,
            "hat_wahl": bool(lw), "listen": {L: list(ps) for L, ps in ((lw or {}).get("listen") or {}).items() if len(ps) > 1}, "wb": round(W.M.D["regionen"][reg]["wb"]), "milieus": sorted(([m, round(100 * x)] for m, x in W.M.D["regionen"][reg]["anteile"].items() if x >= .02), key=lambda x: -x[1])}
def lage_wert(s, r): return s.lage[r] if hasattr(s, "lage") else LD._lage0(r)   # vor der ersten Woche stehen die Startwerte noch nicht im Stand
def wohnpreise(s): return getattr(s, "wohnpreis", None) or LD.WOHNPREIS0
def lage_farbe(x): return stufen(x, (30, "gruen", "ruhig"), (38, "gelb", "wachsam"), (70, "rot", "angespannt"), (None, "schwarz", "Krieg"))

@sicht("Liste")
def liste_fenster(b, p):
    """474 Fenster einer gemeinsamen Liste, ihre Parteien mit Sitzen, Umfrage und Vorsitz"""
    s = b.s; L = p.get("liste"); ps, heute = listen_mitglieder(b, L)
    if not ps: return {"liste": None}
    akt = next((k for k, x in b.listen.items() if set(x) == set(ps)), None); sz = FI.partei_sitze(s); um = s.umfragen[-1][1] if s.umfragen else {}
    n = round(um[akt]) if akt in um else None; t = dict(umfrage_teile(b, akt, n) or []) if akt else {}
    return {"liste": L, "heute": bool(akt), "fraktion": mit_fraktion(s, ps), "sitze": round(sum(sz.get(x, 0) for x in ps)), "umfrage": n, "datum": iso(s.umfragen[-1][0]) if s.umfragen else None,
            "parteien": [{"partei": x, "chef": (PO.chef(s, x) or {}).get("name"), "sitze": round(sz.get(x, 0)), "umfrage": t.get(x)} for x in sorted(ps, key=lambda x: (-sz.get(x, 0), -t.get(x, 0)))]}
@sicht("Kalender")
def kalender(b, p):
    s = b.s; art = p.get("art", "alle"); ts = termine(b); f = s.fin.get(b.ich) if b.ich else None
    eig = [{"art": a, "stufe": st, "datum": iso(d)} for a, st, d in (f or {}).get("bau", [])]
    for g in getattr(s, "auftraege", {}).get(b.ich, []) if isinstance(getattr(s, "auftraege", None), dict) else []: eig.append({"art": "umfrage", "datum": iso(g.get("fertig"))})
    return {"art": art, "termine": [x for x in ts if art in ("alle", x["art"])], "naechster": ts[0] if ts else None, "eigene": eig}

# ---------- Eigene Partei ----------
def bel_eigen(q): return round(W._WN.beliebtheit(q, q["milieu"]) if q.get("milieu") in W.MIL else q["bel"])   # 69
def person_kurz(b, n):
    q = b.person(n)
    if not q: return {"name": n}
    return {"name": n, "typ": f"§{q['typ']}§", "anteil": f"§{q['anteil']}§", "milieu": q["milieu"], "bek": round(q["bek"]), "bel": bel_eigen(q), "bel_je": [[m, round(W._WN.beliebtheit(q, m))] for m in W.MIL], "partei": q.get("partei"), "jahrgang": q["jahrgang"], "heimat": q.get("heimat"), "amt": amt(b, q)}
def bez_chip(q, zu):
    """Wie die Partei q zur Partei zu steht, dieselben Stufen wie bei der Stimmteilung"""
    from .sicht_ereignisse import bez_farbe
    try: w = KM.bw(q, zu)
    except Exception: return None, None
    return round(w), bez_farbe(w)
@sicht("Parteien")
def parteien(b, p):
    """Alle Parteien auf einen Blick, von hier geht es zur einzelnen Partei"""
    s = b.s; z = []
    for q in parteien_aktiv(s):
        k = partei_karte(b, q); f = PO.FRAKTION_DER_PARTEI.get(q); w, ch_ = bez_chip(q, b.ich) if b.ich and q != b.ich else (None, None)
        z.append({"partei": q, "chef": k["chef"], "pos": k["pos"], "typ": k["typ"], "sitze": k["sitze"], "umfrage": k["umfrage"], "liste": k["liste"] if k["liste_partner"] else None, "partner": k["partner"], "umfrage_liste": k["umfrage_liste"], "ziele": A.ZIEL.get(q) or [], "beziehung": ch_,
                  "liste_name": k["liste"], "seite": k["seite"]})
    z.sort(key=lambda x: (-x["sitze"], -(x["umfrage"] or 0))); return {"ich": b.ich, "zeilen": z, "listen": sorted(([L, list(ps), next((x["umfrage"] for x in z if x["umfrage_liste"] and x["partei"] in ps), None)] for L, ps in b.listen.items() if len(ps) > 1), key=lambda x: -(x[2] or 0))}
def fremde_partei(b, q):
    """Was an einer anderen Partei öffentlich ist, ihre wichtigsten Gesetze und ihr Verhältnis zu den übrigen Parteien"""
    from . import betraege as BT
    ge = [{"gesetz": g, "art": BT.art(g), "optionen": BT.optionen(g, b.spr), "haltung": BT.wunschstufe(q, g), "stand": BT.stand(b.s, g, b.spr)} for g in A.prioritaeten(q)[:6]] if q in A.POS else []
    bz = [(x, *bez_chip(q, x)) for x in parteien_aktiv(b.s) if x != q]; bz = sorted((x for x in bz if x[2]), key=lambda x: -x[1])
    return {"gesetze": ge, "beziehungen": [[x, k] for x, _, k in bz], "zu_uns": bez_chip(q, b.ich)[1] if b.ich and b.ich != q else None}
_VOR = {}
def vorsitz_mit_frueher(par, vl):
    """32 Vorsitzende seit Spielbeginn und davor, neueste zuerst"""
    import json, os
    if not _VOR: _VOR.update(json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "vorsitz_vor_2015.json"), encoding="utf-8"))["parteien"])
    from .sicht_archiv import chefs
    x = _VOR.get(par) or {}; echt = bool(vl) and vl[0][0] == chefs().get(par); r = [{"name": n, "von": v, "bis": bis} for n, v, bis in vl]
    if r and echt and r[0]["von"] is None: r[0]["von"] = x.get("seit")
    fr = [{"name": n.lstrip("@"), "echt": n.startswith("@"), "frueher": True, "bild": None if n.startswith("@") else N.aussehen_aus(n, {"jahrgang": 1945, "frau": n.split()[0] in N.FRAU or n.split()[0] in ("Gila", "Shoshana")}), "von": v, "bis": bis} for n, v, bis in x.get("vorher", [])]
    if vl and not echt and fr is not None and vl[0][1] is None and x: r[0]["von"] = "2014-12"
    return (fr + r)[::-1]
@sicht("Parteizentrale", "ParteizentraleRat")
def parteizentrale(b, p):
    if p.get("partei") in BU.RUHEND: return {"umleiten": "Archiv", "param": {"partei": p["partei"]}}   # 60 aufgelöste Parteien haben ihre Seite im Archiv
    if p.get("partei") and p["partei"] not in parteien_aktiv(b.s):   # gemeinsame Liste oder Fraktion, dann ihre größte Partei, sonst die Übersicht
        L = p["partei"]; ps = [x for x in (b.listen.get(L) or V.MITGLIEDER.get(L) or [V.HAUPT.get(L)]) if x in parteien_aktiv(b.s)]
        return {"umleiten": "Parteizentrale", "param": {**p, "partei": max(ps, key=lambda x: FI.partei_sitze(b.s).get(x, 0))}} if ps else {"umleiten": "Parteien"}
    s = b.s; par = p.get("partei") or b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); rat = par in getattr(s, "rat", set())
    if (b.name == "ParteizentraleRat") != rat: return {"umleiten": "ParteizentraleRat" if rat else "Parteizentrale", "param": p}
    eigen = par == b.ich or b.zuschauer; f = PO.FRAKTION_DER_PARTEI.get(par, par); ch = PO.chef(s, par); gr = []
    try: grs = PO.gruppen(f, par) if f in V.HAUPT else []   # 20 ohne die Mitglieder der Fraktionspartner
    except Exception: grs = []
    pz = aufteilen([w for *_, w in grs], 100); rows = {}
    for (m, a, w), pro in zip(grs, pz):
        g = s.gruppen_groll.get((f, m, a), 0.0)
        if not eigen: g = max(0, min(100, g + wuerfel(par, m, a, s.datum.year, s.datum.month).gauss(0, 12)))   # bei anderen Parteien geschätzt (Vorschlag, Fehler 12 Punkte)
        rows.setdefault(m, {})[a] = {"anteil": pro, "groll": groll_farbe(g)}
    fl_ = []
    for q in PO.aktive(s, par):   # 168 wer dazugehört, wie groß er ist und was er will
        if not q.get("fluegel_anfuehrer"): continue
        g_ = PO.gruppen(f); ges_ = sum(w for *_, w in g_) or 1; dr = [(m, a, w, s.gruppen_groll.get((f, m, a), 0.0)) for m, a, w in g_ if s.gruppen_groll.get((f, m, a), 0.0) >= 40]
        ku = {"pragmatisch": "prag", "prinzipientreu": "prinz", "kompromisslos": "kompr"}; ms = {m for m, *_ in dr}
        will = [[g, d_] for g, (mm, d_) in A.KI_MIL.items() if g in A.G and ms & set(mm) and A.haltung(par, g) != d_][:4]
        fl_.append({"name": q["name"], "gruppen": [[m, {"prag": "§pragmatisch§", "prinz": "§prinzipientreu§", "kompr": "§kompromisslos§"}[a]] for m, a, *_ in dr], "anteil": round(100 * sum(x[2] for x in dr) / ges_), "groll": groll_farbe(max([x[3] for x in dr] or [0])), "will": will,
                    "leute": [x["name"] for x in PO.aktive(s, par) if x is not q and (x["milieu"], ku.get(x["anteil"])) in {(m, a) for m, a, *_ in dr}][:5]})
    aus = {**partei_karte(b, par), "eigen": par == b.ich, "geschaetzt": not eigen, "chef_p": person_kurz(b, ch["name"]) if ch else None, "ziele": A.ZIEL.get(par) or [], "haupt": W._WN.hauptmilieu(par), "stufen": {a: STUFE[A.w(par, a)] for a in "WRSFN"},
           "gruppen": sorted(([m, sum(x["anteil"] for x in r.values()), {a: r.get(a) for a in ("prag", "prinz", "kompr")}] for m, r in rows.items() if sum(x["anteil"] for x in r.values())), key=lambda x: -x[1]),
           "fluegel": fl_, "wahl": [x for x in parteien_aktiv(s)], "gemeinsam": list(V.MITGLIEDER.get(f, [])) if len(V.MITGLIEDER.get(f, [])) > 1 else None, "fuehrt": V.HAUPT.get(f) == par, "thema": (getattr(s, "partei_thema", None) or {}).get(par), "vormonate": None, "fremd": None if par == b.ich else fremde_partei(b, par), "verhaeltnis": fremde_partei(b, par)["beziehungen"] if par == b.ich else None}
    vl = [list(x) for x in (getattr(s, "chefs_log", None) or {}).get(par, [])]
    if ch and (not vl or vl[-1][0] != ch["name"] or vl[-1][2]):
        if vl and not vl[-1][2]: vl[-1][2] = iso(s.datum)
        vl.append([ch["name"], iso(s.datum), None])
    if par == b.ich and len(V.MITGLIEDER.get(f, [])) > 1:
        from kern import listenereignis as LE_
        aus["bruch"] = LE_.trennung_folgen(s, par, list(V.MITGLIEDER[f]))
    aus["vorsitzende"] = vorsitz_mit_frueher(par, vl)
    if par == b.ich:
        from kern import parteien as PA_
        zm = A.ZIEL.get(par) or []; mc = ch["milieu"] if ch and A.TYP.get(par) == "Personen" and ch["milieu"] in zm else None
        aus["thema_wahl"] = thema_wahl(b, par)
        aus["ziel_wahl"] = {"max": PA_.PLATZ.get(A.TYP.get(par), 2), "zeilen": [[m, m in zm, "chef" if m == mc else "haupt" if m == PA_.haupt_fest(par) else "gesperrt" if PA_._gesperrt(s, par, m) else None] for m in LD.MIL], "rel": {m: [n for n in LD.MIL if n != m and (A.REL[m].get(n, 0) or 0) < 0] for m in LD.MIL}}
    return aus

def thema_wahl(b, par):
    """Alles, was der Spieler für die Wahl des Themas braucht. Je Gesetz die eigene Haltung, Milieus mit Kerninteresse und die letzte eigene Umfrage dazu"""
    from . import betraege as B
    from .sicht_knesset import RESSORTS
    s = b.s; t = s.termine.get("knesset"); umf = {a[7:]: (d, x) for d, a, x in eigene_umfragen(b, par) if a.startswith("Gesetz ") and isinstance(x, dict)}; g_ = {}
    for g in A.G:
        h = A.haltung(par, g); x = umf.get(g); w = B.wunschstufe(par, g)
        g_[g] = {"ressort": A.G[g]["ressort"], "haltung": h, "will": {"mehr": B.steigt(g, h)} if B.art(g) == "betrag" else {"option": B.optionen(g, b.spr)[w]}, "ki": [[m, A.KI_MIL[g][1] == h] for m in A.KI_MIL[g][0]] if g in A.KI_MIL else [],
                 "umfrage": {"datum": iso(x[0]), "zeilen": sorted(([m, round(100 * v)] for m, v in x[1].items()), key=lambda y: -y[1])} if x else None}
    ab = t - datetime.timedelta(weeks=8) if t else None
    return {"ressorts": RESSORTS, "gesetze": g_, "ab": iso(ab) if ab else None, "wahl": iso(t) if t else None, "laeuft": bool(ab and s.datum >= ab)}

def gesperrt_wochen(s, q):
    if q.get("sperre_bis") and s.datum.isoformat() < q["sperre_bis"]: return max(1, (datetime.date.fromisoformat(q["sperre_bis"][:10]) - s.datum).days // 7)
def ansprueche(b, f):
    """Wer ohne Amt ein Ressort erwartet, nach Politikerwert und Toleranz des Typs wie in politiker.aemter (nur Regierungsparteien)"""
    s = b.s
    if f not in b.koal or b.uebergang or f not in V.HAUPT: return {}
    ges = sum(b.sz.get(x, 0) for x in b.koal) or 1; n = round(b.sz.get(f, 0) / ges * len(A.RESSORTS)) - (0 if f == b.kopf else 1); rang = V.RANG.get(f) or A.RESSORTS
    ps = sorted((q for q in PO.aktive(s) if q.get("fraktion") == f and not q["chef"] and not gesperrt_wochen(s, q)), key=lambda q: -PO.pw(q))
    return {q["name"]: rang[max(0, i + PO.TOLR[q["typ"]])] for i, q in enumerate(ps) if not q.get("amt") and i + PO.TOLR[q["typ"]] < min(max(0, n), len(rang))}
def zeile_person(b, q, ans):
    s = b.s; ch = PO.chef(s, q["partei"]) if q.get("partei") else None; w = gesperrt_wochen(s, q); a = amt(b, q)
    gr = [q["groll_partei"].get(q["partei"], 0) if q.get("partei") else 0] + ([q["groll_person"].get(ch["name"], 0)] if ch and ch is not q else [])
    return {"name": q["name"], "partei": q.get("partei"), "milieu": q["milieu"], "heimat": q.get("heimat"), "groll": groll_farbe(max(gr)) if q.get("partei") else None, "typ": f"§{q['typ']}§", "amt": a, "vorsitz": bool(q.get("chef")), "anspruch": ans.get(q["name"]), "bek": round(q["bek"]), "bel": bel_eigen(q),
            "groll_partei": groll_farbe(q["groll_partei"].get(q["partei"], 0)) if q.get("partei") else None, "groll_chef": groll_farbe(q["groll_person"].get(ch["name"], 0)) if ch and ch is not q else None, "gesperrt": w}
@sicht("Politiker")
def politiker(b, p):
    s = b.s; par = p.get("partei", "alle"); sort = p.get("sort", "bek"); ans = {}
    for f in b.koal: ans.update(ansprueche(b, f))
    qs = [q for q in PO.aktive(s) if par in ("alle", q.get("partei") or "parteilos")]
    qs = [q for q in qs if q.get("amt") != "Staatspräsident" or par != "alle"]
    z = [zeile_person(b, q, ans) for q in qs]
    z.sort(key=lambda x: (x["partei"] != b.ich, -(x[sort] if sort in ("bek", "bel") else 0)))
    return {"partei": par, "sort": sort, "zeilen": z, "wahl": parteien_aktiv(s), "ich": b.ich}
LAUF_T = [(r"Fehltritt.*", "Fehltritt in der Öffentlichkeit", "Public blunder"), (r"gute Tat.*", "Gute Tat, die Eindruck macht", "Good deed that impresses the public"), (r"Ermittlung eingestellt", "Die Ermittlung wird eingestellt", "The investigation is dropped"),
          (r"Ankündigung der Anklage", "Anklage angekündigt", "Indictment announced"), (r"Freispruch", "Freispruch vor Gericht", "Acquitted in court"), (r"Ermittlung", "Die Polizei ermittelt", "Under police investigation"), (r"Anklage", "Anklage vor Gericht", "Indicted"),
          (r"Rücktritt als .*", "Rücktritt vom Amt", "Resigns from office"), (r"gesperrt bis (\d+).*", "Verurteilt, für Ämter gesperrt bis {}", "Convicted, barred from office until {}"), (r"begnadigt", "Begnadigung", "Pardoned"),
          (r"Ruhestand nach der Präsidentschaft", "Ruhestand nach der Amtszeit als Staatspräsident", "Retires after the presidency"), (r"Staatspräsident.*", "Wird Staatspräsident", "Becomes president")]
def lauf_text(x, spr):
    """498 Kurze Einträge des Kerns im Lebenslauf eines Politikers als Text"""
    for r, de, en in LAUF_T:
        m = re.fullmatch(r, x)
        if m: return (en if spr == "en" else de).format(*m.groups())
    return None
@sicht("Profil")
def profil(b, p):
    s = b.s; n = p.get("name") or (PO.chef(s, b.ich) or {}).get("name") if b.ich or p.get("name") else None
    n = n or max(PO.aktive(s), key=lambda q: q["bek"])["name"]; q = b.person(n)
    if not q: return {"person": {"name": n}, "lauf": [], "verlauf": None, "tot": True, "amt": None}
    k_ = re.compile(r"(?<![\w'-])" + re.escape(n) + r"(?![\w'-]| \d)")   # 498 Nachwuchs vom selben Tag heißt innen gleich bis auf eine Nummer am Ende
    ls = [{"datum": e[0], "text": N.meldung(e, b.spr)} for e in s.chronik if k_.search(e[1]) and not e[1].startswith(("PR-Aktion", "Ermittlung gegen", "Kommunalwahl"))]
    roh_ = [{"datum": d, "text": lauf_text(str(x), b.spr)} for d, x in q.get("lebenslauf", [])]
    ls = [x for x in roh_ if x["datum"] not in {iso(y["datum"]) if not isinstance(y["datum"], str) else y["datum"] for y in ls}] + ls   # die Meldung erzählt dieselbe Station ausführlicher
    from kern import statistik as ST_; from kern.anzeige import ERSATZ as AZ_ERSATZ; en = b.spr == "en"   # 498 Regierungsämter stehen nicht in den Meldungen, nur in der Statistik
    for x in ST_.lebenslauf(s, n, b.spr):
        if x["art"] == "buergermeister" and x["datum"]: ls.append({"datum": x["datum"], "text": ("Becomes mayor of " if en else "Bürgermeisteramt, ") + x["text"]})
        if x["art"] in ("ressort", "ministerpraesident"): ls.append({"datum": x["datum"], "text": ("Becomes prime minister" if en else "Wird Ministerpräsident") if x["art"] == "ministerpraesident" else ("Joins the cabinet, " if en else "Ministeramt, ") + x["text"]})
    ls = sorted({(iso(x["datum"]) if not isinstance(x["datum"], str) else x["datum"], x["text"]) for x in ls if x["text"] and x["text"] not in AZ_ERSATZ})
    ls = [x for i, x in enumerate(ls) if x[1] not in {y[1] for y in ls[max(0, i - 1):i]}]   # dieselbe Station zweimal hintereinander steht einmal da
    bel = ((b.partie.optionen or {}).get("mitschrift") or {}).get("bel", {}).get(n)
    st_ = (getattr(s, "stationen_log", None) or {}).get(n) or {"amt": [], "partei": []}   # 161, 230
    for x_ in st_["amt"]:
        if x_[0] == "Wechsel-Ministerpräsident" and x_[1]: ls.append((x_[1], "Becomes alternate prime minister" if en else "Wird Wechsel-Ministerpräsident"))
        if x_[0] in ("Vize-Bürgermeister", "Vorsitz Regionalrat") and x_[1]: ls.append((x_[1], ("Deputy mayor, " if en else "Vize-Bürgermeister, ") + N.region(x_[3]) if x_[0] == "Vize-Bürgermeister" else ("Chair of the regional council, " if en else "Vorsitz im Regionalrat, ") + N.region(x_[3])))
    ls.sort()
    k = person_kurz(b, n)
    k["aemter_liste"] = [{"amt": amt(b, {"amt": x_[0]}), "von": x_[1], "bis": x_[2], "ort": x_[3]} for x_ in st_["amt"]][::-1]; k["parteien_liste"] = [{"partei": x_[0], "von": x_[1], "bis": x_[2]} for x_ in st_["partei"]][::-1]
    k["rabbiner"] = bool(q.get("rabbiner")); k["bel_je"] = [[m, round(W._WN.beliebtheit(q, m))] for m in W.MIL]   # 69 acht Balken
    return {"person": k, "pos": {a: round(v) for a, v in q["pos"].items()} if q.get("pos") else None, "vorsitz": bool(q.get("chef")), "vgl": vergleich(b, q.get("partei")), "status": q["status"], "gesperrt": gesperrt_wochen(s, q), "lauf": [{"datum": d, "text": t} for d, t in ls][-14:], "verlauf": bel, "eigen": q.get("partei") == b.ich and bool(b.ich), "groll": groll_liste(q)}

def aussicht_beitritt(b, q):
    """Farbe wie im Konzept. grün beste Wahl für ihn, gelb er käme, ginge aber lieber woandershin, rot er kommt nicht"""
    s = b.s
    try:
        if b.ich in PO.rat(s) and q.get("partei"): return c("rot", "kommt nicht")
        if not PO._nimmt(s, b.ich, q): return c("rot", "kommt nicht")
        v = PO.summe_beitritt(s, q, b.ich)
        if v is None or v < (5 if q["typ"] == "Strippenzieher" else 0): return c("rot", "kommt nicht")
        andere = [PO.summe_beitritt(s, q, x) for x in parteien_aktiv(s) if x != b.ich and x not in s.rat and PO.FRAKTION_DER_PARTEI.get(x)]
        jetzt = PO.wert_jetzige(s, q) if q.get("partei") else None
        beste = max([x for x in andere + [jetzt] if x is not None] or [-999])
        return c("gruen", "kommt gern") if v >= beste else c("gelb", "lieber anderswo") if not (jetzt is not None and jetzt > v) else c("rot", "kommt nicht")
    except Exception: return c("grau", "unklar")
def abstand(par, q):
    """149 wie weit ein Politiker von der Partei weg steht, gewichtet nach ihren Kern-, Neben- und Randachsen, dieselbe Rechnung wie beim Beitritt"""
    g = {a: A.w(par, a) for a in "SNRWF"}; return sum(g[a] * abs(A.POS[par][a] - q["pos"][a]) for a in g) / max(1, sum(g.values()))
def naehe(par, q): x = abstand(par, q); return c("gruen", "nah") if x <= 20 else c("gelb", "etwas entfernt") if x <= 40 else c("rot", "weit weg")
@sicht("Anwerben")
def anwerben(b, p):
    s = b.s; z = []
    if not b.ich: return {"ich": None, "zeilen": [], "bewerbungen": [], "gewaehlt": None}
    for q in PO.aktive(s):
        if q.get("partei") == b.ich or q.get("chef") or q.get("amt") in ("Staatspräsident",) or PO.alter(s, q) < 21: continue
        z.append({"name": q["name"], "partei": q.get("partei"), "milieu": q["milieu"], "heimat": q.get("heimat"), "typ": f"§{q['typ']}§", "bek": round(q["bek"]), "aussicht": aussicht_beitritt(b, q), "naehe": naehe(b.ich, q), "_n": abstand(b.ich, q)})
    so = p.get("sort"); z.sort(key=lambda x: (x["_n"] if so == "naehe" else -x["bek"] if so == "bek" else 0, {"gruen": 0, "gelb": 1, "grau": 2, "rot": 3}[x["aussicht"]["f"]], -x["bek"]))
    g = p.get("name") or (z[0]["name"] if z else None); q = b.person(g) if g else None
    return {"ich": b.ich, "zeilen": z, "gewaehlt": {**person_kurz(b, g), "aussicht": aussicht_beitritt(b, q)} if q else None, "ressorts": A.RESSORTS, "bewerbungen": [f for f in fragen(b) if f.get("art") in ("bewerbung", "Bewerbung")]}

def aufteilen(werte, summe):
    """Ganze Zahlen im Verhältnis der Werte, die zusammen genau summe ergeben (größter Rest)"""
    t = sum(werte); roh = [x * summe / t for x in werte] if t > 0 else [0.0] * len(werte); g = [int(x) for x in roh]
    for i in sorted(range(len(g)), key=lambda i: g[i] - roh[i])[:max(0, summe - sum(g)) if t > 0 else 0]: g[i] += 1
    return g
_GROLL_GRUND = {"entscheidung": "ein Gesetz", "koalition_groll": "Koalition mit Verhassten", "start": "Regierungsbildung", "rauswerfen": "Rauswurf",
    "_bruch_folgen": "Bruch der Koalition", "aemter": "bei den Ämtern übergangen", "posten_je_partei": "bei den Ämtern übergangen", "_gesammelt": "Entscheidungen",
    "_vize_bruch": "gebrochene Zusage", "_kandidatur_zusagen": "gebrochene Zusage", "_poker_groll": "Verhandlungen", "kandidat": "Kandidatur", "_nein_groll": "Absage",
    "_loyal": "Treue zum Chef", "nachfolge": "Nachfolge im Vorsitz", "entlassen": "Entlassung", "chef_absetzen": "Absetzung", "herausforderung_ablehnen": "Kampfabstimmung",
    "vorsitz_ergebnis": "Kampfabstimmung", "_spaltung": "Spaltung", "_gnade_rueckkehr": "Rückkehr nach Begnadigung"}
def groll_liste(q):
    """93 Gegen wen ein Politiker Groll hegt und woher er vor allem kommt."""
    out = []
    for art, feld in (("partei", "groll_partei"), ("person", "groll_person")):
        for gegen, w in (q.get(feld) or {}).items():
            if w < 10: continue
            quellen = [(x, k.split("|")[2].split(":")[0]) for k, x in (q.get("groll_q") or {}).items() if k.startswith(f"{art}|{gegen}|")]
            out.append([art, gegen, round(w), _GROLL_GRUND.get(max(quellen)[1], "") if quellen else ""])
    return sorted(out, key=lambda x: -x[2])[:8]

@sicht("Mitglieder")
def mitglieder(b, p):
    s = b.s; par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); f = s.fin[par]; an = FI.anhaenger(s, par); aj = FI.anhaenger_jahr(s, par); z = []
    ganz = dict(zip(f["mitglieder"], aufteilen(list(f["mitglieder"].values()), round(sum(f["mitglieder"].values())))))
    for m, n in ganz.items():
        if not n: continue
        d = W.M.D["anteile"].get(m, {}); g = {a: d.get(a, 0) * PO.GEW_MITGL[a] for a in ("prag", "prinz", "kompr")}; t = sum(g.values()) or 1   # Aufteilung wie politiker.gruppen
        z.append([m, *aufteilen([g[a] / t for a in ("prag", "prinz", "kompr")], n), n])
    ms = ((b.partie.optionen or {}).get("mitschrift") or {}).get("mitglieder", {}).get(par) or []; u = FI.ueberlast(s, par)
    ber = {}
    for g_ in [*(f.get("mitglieder_gruende_jahre") or {}).values(), f.get("mitglieder_gruende") or {}]:
        for k, x in g_.items(): ber[k] = ber.get(k, 0.0) + x
    ber = {k: round(x) for k, x in ber.items() if abs(x) >= .5} or None
    if ber: zu, ab = sum(max(0, x) for x in ber.values()), sum(min(0, x) for x in ber.values())
    else: zu = sum(max(0, y[1] - x[1]) for x, y in zip(ms, ms[1:])); ab = sum(min(0, y[1] - x[1]) for x, y in zip(ms, ms[1:]))
    def seit(tage):   # 31 Zuwachs über den letzten Monat und das letzte Jahr
        if not ms: return None
        ab_ = (s.datum - datetime.timedelta(days=tage)).isoformat(); alt = [n for d_, n in ms if d_ <= ab_]
        return round(sum(f["mitglieder"].values()) - alt[-1]) if alt else None
    j_ = s.datum.year; gj = {**(f.get("mitglieder_gruende_jahre") or {})}; gj[f.get("mitglieder_gruende_jahr", j_)] = f.get("mitglieder_gruende") or {}
    jahre = {k: {x: round(n) for x, n in (gj.get(y) or {}).items() if abs(n) >= .5} or None for k, y in (("dieses", j_), ("letztes", j_ - 1))}   # 178
    return {"jahre": jahre, "jahr_nr": j_, "partei": par, "monat": seit(30), "jahr": seit(365), "zeilen": sorted(z, key=lambda x: -x[4]), "gesamt": round(sum(f["mitglieder"].values())), "ober": round(.15 * aj * u) if aj else None, "verlauf": ms, "zugang": round(zu), "abgang": round(ab), "gruende": ber,
            "buero_zugang": round(FI.BUERO[f["buero"]][2] * an / 1e5 * max(0.0, 1 - sum(f["mitglieder"].values()) / max(.15 * aj * u, 1)), 1) if f["buero"] and an else 0}

def grenze_laufend(s, p):
    """Freier Betrag unter der Grenze für laufende Ausgaben, dieselbe Rechnung wie finanzen.ausgabengrenze_ok, nur ohne zu buchen"""
    f = s.fin[p]; mg = FI._monatsgeld(s, p); j = s.datum.year
    if not mg: return None
    aj = f.get("ausgaben_jahr", (j, 0.0)); aus = aj[1] if aj[0] == j else 0.0; mj = f.get("monatsgeld_jahr", (j, 0.0)); bis = mj[1] if mj[0] == j else 0.0
    gr = 1.6 * (bis + mg * max(0, 12 - s.datum.month)); plan = aus + FI.unterhalt(f) * max(0, (datetime.date(j, 12, 31) - s.datum).days // 7)
    return {"grenze": fl(gr), "plan": fl(plan), "frei": fl(max(0.0, gr - plan))}
@sicht("Gebaeude")
def gebaeude(b, p):
    s = b.s; par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); f = s.fin[par]; gr = FI.anhaenger(s, par) + 3 * sum(f["mitglieder"].values()); st = f["zentrale"]
    al = lambda k: None if not 1 <= k <= 6 else 0 if math.isinf(FI.ZENTRALE[k - 1][0]) else round(100 * gr / FI.ZENTRALE[k - 1][0])
    fa = lambda x: None if x is None else {"f": "gruen" if x <= 100 else "gelb" if x <= 115 else "orange" if x <= 150 else "rot", "k": x}
    u = FI.ueberlast(s, par); bau = {a: {"stufe": k, "datum": iso(d)} for a, k, d in f.get("bau", [])}
    k1 = lambda t, i: None if i not in t else {"preis": fl(t[i][0]), "unterhalt": fl(t[i][1])}
    return {"partei": par, "frei": grenze_laufend(s, par), "bau": bau, "zentrale": {"stufe": st, "jetzt": fa(al(st)), "hoch": fa(al(st + 1)), "runter": fa(al(st - 1)), "schwaecher": round(100 * (1 - u)), "unterhalt": FI.ZENTRALE[st - 1][1],
                "preis": FI.ZENTRALE[st][2] - FI.ZENTRALE[st - 1][2] if st < 6 else None, "wochen": FI.BAUZEIT["zentrale"].get(st + 1)},
            "buero": {"stufe": f["buero"], "jetzt": k1(FI.BUERO, f["buero"]), "naechste": k1(FI.BUERO, f["buero"] + 1), "wochen": FI.BAUZEIT["buero"].get(f["buero"] + 1), "zugang": round(FI.BUERO[f["buero"]][2] * FI.anhaenger(s, par) / 1e5, 1)},
            "center": {"stufe": f["center"], "jetzt": k1(FI.CENTER, f["center"]), "naechste": k1(FI.CENTER, f["center"] + 1), "wochen": FI.BAUZEIT["center"].get(f["center"] + 1)}}

@sicht("Finanzen")
def finanzen(b, p):
    s = b.s; par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); f = s.fin[par]; wk = getattr(s, "wk", None); L = liste_von(b, par); d = WK.liste_von(s, par); n = sum(f["mitglieder"].values())
    gr = FI.grenze_einheiten(round(sum(FI.partei_sitze(s).get(x, 0) for x in b.listen.get(L, [par]))), all(s.fin.get(x, {}).get("neu", True) for x in b.listen.get(L, [par]))) * s.fin_einheit * WK.anteile_zahler(s, b.listen.get(L, [par])).get(par, 1.0)   # 111 ihr Teil der Grenze
    i = FI.zins(s) / 12; t = s.termine.get("knesset"); nm = max(1, (t - s.datum).days // 30) if t else 48
    sp = [j for q, j in getattr(s, "spenden", []) if q == par]
    pr = next((e[0] for e in reversed(s.chronik) if e[1].startswith("Staatskontrolleur") and e[1].endswith(f"bei {par}")), None)
    monat = {}
    for d_, art, x in f.get("buch", []):
        if d_ > s.datum - datetime.timedelta(days=31): monat[art] = monat.get(art, 0.0) + x
    zahltag = next(d_ for d_ in (s.datum + datetime.timedelta(weeks=k) for k in range(1, 7)) if d_.day <= 7)
    return {"monat": [[k_, fl(x)] for k_, x in sorted(monat.items(), key=lambda e: -e[1])], "saldo": fl(sum(monat.values())), "zahltag": iso(zahltag), "partei": par, "konto": fl(f["konto"]), "gesperrt": bool(f.get("gesperrt")), "staatsgeld": fl(FI._monatsgeld(s, par)), "beitraege": fl(n * s.beitrag / 12), "unterhalt": fl(FI.unterhalt(f) * 52 / 12), "laufend": grenze_laufend(s, par),
            "wahlkampf": {"grenze": fl(gr), "frei": fl(d["budget"]) if d else fl(gr), "laeuft": bool(d)}, "ruecklage": fl(f.get("ruecklage", 0.0)), "zins_r": FI.zins(s) * 50, "rahmen": fl(FI.kreditrahmen(s, par)), "schuld": fl(f["schuld"]), "zins": FI.zins(s) * 100,
            "rate": fl(f["schuld"] * i / (1 - (1 + i) ** -nm)) if f["schuld"] else 0, "spenden": sp, "pruefbericht": pr}

from kern.aktionen.wahlkampf import _rest as WK_REST   # Wochen bis zur Wahl, so weit lässt der Kern buchen
def buchung_zeile(x):
    """Eine Buchung aus s.buchungen (kern/wahlkampf.py, buchung_bauen) für die Tabelle Gebucht"""
    t = [y[0] for y in x.get("termine") or []]
    return {"art": x["art"], "region": x["ziel"] if x["art"] != "internet" else None, "milieu": x["ziel"] if x["art"] == "internet" else None, "termin": iso(t[0]) if t else None, "termine": len(t), "wochen": x.get("wochen"), "preis": fl(x["preis"])}
def wk_plan(s, start, tag, buch, agenturen):
    """Wochenplan des Wahlkampfs. Je Aktion der Stand je Woche, gelaufen, jetzt, geplant oder ausgefallen, bei Großveranstaltungen mit der
    Zahl der Termine, dazu die Kosten je Woche samt Agentur. agenturen als (Stufe, Stadt, ab, Kosten je Woche)"""
    w7 = datetime.timedelta(days=7); wo = [start + i * w7 for i in range(max(0, (tag - start).days // 7) + 1)]; z = []; ko = [0.0] * len(wo)
    def stand(t): return "gelaufen" if t < s.datum and t + w7 <= s.datum else "jetzt" if t <= s.datum else "geplant"
    for x in buch:
        aus = x.get("aus") or []; f = []; war = alle = 0
        for i, t in enumerate(wo):
            n = sum(t <= y[0] < t + w7 for y in x["termine"]) if x["art"] == "gross" else int(x["von"] < t + w7 and x["bis"] >= t)
            if not n: f.append(None); continue
            k = "ausgefallen" if any(t <= y < t + w7 for y in aus) else stand(t); f.append([k, n if x["art"] == "gross" else None]); alle += n; war += n * (k == "gelaufen")
            if k != "ausgefallen" and not x.get("bezahlt"): ko[i] += sum(y[2] for y in x["termine"] if t <= y[0] < t + w7) if x["art"] == "gross" else x["je_woche"]
        if x.get("bezahlt") and (i := next((i for i, t in enumerate(wo) if t <= x["von"] < t + w7), None)) is not None: ko[i] += x["preis"]   # 489 bezahlt in der Woche der Buchung
        z.append({**buchung_zeile(x), "felder": f, "war": war, "alle": alle, "gross": x["art"] == "gross"})
    for st, ort, ab, je, bez in agenturen:
        f = [[stand(t), None] if t + w7 > ab else None for t in wo]; war = sum(1 for y in f if y and y[0] == "gelaufen"); alle = sum(1 for y in f if y)
        erste = next((i for i, y in enumerate(f) if y), None)
        for i, y in enumerate(f): ko[i] += (je * alle if i == erste else 0.0) if bez else je if y else 0.0
        z.append({"agentur": st, "art": None, "region": ort, "milieu": None, "preis": fl(je * alle), "felder": f, "war": war, "alle": alle, "gross": False})
    return {"wochen": [{"datum": iso(t), "stand": stand(t), "kosten": fl(k)} for t, k in zip(wo, ko)], "zeilen": z} if z else None
def _agentur_zeile(d, ort, start):
    n = next((i for i, a in enumerate(WK.AGENTUR) if a[0] == d["agentur"]), 0)
    return [(n, ort, d.get("agentur_ab") or start, d.get("agentur_kosten") or 0.0, bool(d.get("agentur_bezahlt")))] if n else []
def _alle_buchungen(s, wahl, ps, ab): return sorted((x for x in [*(getattr(s, "buchungen_alt", None) or []), *(getattr(s, "buchungen", None) or [])] if x["wahl"] == wahl and x["partei"] in ps and x["bis"] >= ab), key=lambda x: x["von"])
def wk_buchungen(b, L):
    """Was die Parteien der Liste gebucht haben"""
    ps = b.listen.get(L, [L]); return [buchung_zeile(x) for x in getattr(b.s, "buchungen", None) or [] if x["wahl"] == "knesset" and x["partei"] in ps]
@sicht("Wahlkampf", "WahlkampfListe")
def wahlkampf(b, p):
    s = b.s; par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); L = liste_von(b, par); ps = b.listen.get(L, [par]); wk = getattr(s, "wk", None); gem = len(ps) > 1
    if (b.name == "WahlkampfListe") != gem: return {"umleiten": "WahlkampfListe" if gem else "Wahlkampf"}
    t = s.termine.get("knesset"); d = WK.liste_von(s, par); wb = WK._wb(); wo = WK_REST(s, wk["wahltag"]) if wk else 0
    ups = getattr(s, "umfrage_partei_sitze", None) or {}; sz = FI.partei_sitze(s); g = {x: ups.get(x, sz.get(x, 0)) for x in ps}
    if sum(g.values()) <= 0: g = {x: 1 for x in ps}
    gt = sum(g.values()); f = {x: s.fin[x] for x in ps if x in s.fin}; start = wk.get("start") if wk else None
    ag = WK.AGENTUR.index(next((a for a in WK.AGENTUR if d and a[0] == d["agentur"]), WK.AGENTUR[0])) if d else 0
    aus = sum(y for x in ([f[par]] if par in f else []) for dd, y in x.get("werbung", []) if start and dd >= start)
    thema = {"eigen": True, "thema": (getattr(s, "partei_thema", None) or {}).get(par), "thema_wahl": thema_wahl(b, par)} if par == b.ich else {}   # 26 auch hier wählbar
    th_ = TH.partei_themen(s); mit_ = [x for x in ps if x in th_]; th_von = max(mit_, key=lambda x: g[x]) if gem and mit_ else None   # 112 die stärkste gibt das Thema der Liste vor
    return {**thema, "partei": par, "liste": L, "partner": [{"partei": x, "anteil": round(100 * g[x] / gt), "konto": fl(s.fin[x]["konto"]) if x in s.fin else None} for x in ps], "plant": max(ps, key=lambda x: g[x]), "laeuft": bool(d), "wahl": iso(t), "stichtag": iso(t - datetime.timedelta(weeks=14)) if t else None, "wochen": wo,
            "frei": fl(d["budget"]) if d else None, "grenze": fl(FI.grenze_einheiten(round(sum(x.get("sitze_stichtag", 0) for x in f.values())), all(x.get("neu", True) for x in f.values())) * s.fin_einheit * WK.anteile_zahler(s, ps).get(par, 1.0)) if d else None, "thema_von": th_von, "ausgegeben": fl(aus), "agentur": ag, "agenturen": [[i, x[1] * s.preis] for i, x in enumerate(WK.AGENTUR) if i], "gebucht": wk_buchungen(b, L), "plan": wk_plan(s, wk["start"], wk["wahltag"], _alle_buchungen(s, "knesset", [par], wk["start"]), _agentur_zeile(d, None, wk["start"])) if d else None,
            "regionen": list(W.M.D["regionen"]), "milieus": LD.MIL, "preise": {"flyer": WK.PREIS["flyer"] * s.preis, "plakat": WK.PREIS["plakat"] * s.preis, "internet": {m: WK.PREIS_NETZ * WK._mil(m) / wb * s.preis for m in LD.MIL}, "gross": {r: 1.4e6 * WK._wb_r(r) / (wb / 17) * s.preis for r in W.M.D["regionen"]}},
            "events": sorted(({"datum": iso(t[0]), "partei": x["partei"], "region": t[1]} for x in getattr(s, "buchungen", None) or [] if x["wahl"] == "knesset" for t in x.get("termine") or [] if t[0] >= s.datum), key=lambda x: x["datum"]), "kommunal": any(k[1] == par for k in getattr(s, "wk_kommunal", None) or {})}
@sicht("WahlkampfKommunal")
def wahlkampf_kommunal(b, p):
    s = b.s; par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); wk = getattr(s, "wk_kommunal", None) or {}; ts = [t for k, t in s.termine.items() if k.startswith("kommunal ") and t]; t = min(ts) if ts else None
    tag_ = {r: s.termine.get("kommunal " + z_) for z_, (rs, _) in KM.BEZIRK.items() for r in rs}
    laeuft = bool(wk) and any(x["wahltag"] >= s.datum for x in wk.values()); z = []; wb = WK._wb()
    for r in s.raete:
        d = wk.get((r, par)); pl = (getattr(s, "kommunal_plan", None) or {}).get(r); bm = s.buergermeister.get(r) or {}
        ka = bm.get("name") if bm.get("partei") == par else None; plan_bm = (getattr(s, "kommunal_bm", None) or {}).get(r) if pl else None; stuetzt = (plan_bm or {}).get("hilfe", {}).get(par)
        if ka is None and pl and par in pl[0] and (par in plan_bm["kandidaten"] if plan_bm and r in KM.STAEDTE else r not in KM.STAEDTE and next((l[0] for l in pl[1] if par in l), None) == par): ka = (KM.kandidat(s, par, r, groll=False) or {}).get("name")
        rat = s.raete.get(r) or {}; an = sum(rat.get(q, 0) for q in next((l for l in (pl[1] if pl else ()) if par in l), [par])) / (sum(rat.values()) or 1); au = an + (.25 if ka else 0)
        z.append({"region": r, "kandidat": ka, "stuetzt": stuetzt, "agentur": WK.AGENTUR.index(next((a for a in WK.AGENTUR if a[0] == d["agentur"]), WK.AGENTUR[0])) if d else None, "frei": fl(d["budget"]) if d else None, "grenze": fl(d["grenze"]) if d and d.get("grenze") else None, "mit": [q for l in (pl[1] if pl else ()) if par in l for q in l if q != par], "tritt_an": None if pl is None else par in pl[0],
                  "aussicht": stufen(-au, (-.4, "gruen", "gute Chance"), (-.25, "gelb", "offen"), (-.12, "orange", "eher nicht"), (None, "rot", "kaum")), "faktor": WK._wb_r(r) / wb, "wahl": iso(tag_.get(r)), "wochen": WK_REST(s, d["wahltag"]) if d else None})
    z.sort(key=lambda x: x["wahl"] or "9")
    tw = [x["wahltag"] for k, x in wk.items() if k[1] == par]; ta = max(tw, default=None); ab = min(tw) - datetime.timedelta(weeks=14) if tw else None; ab = ab + datetime.timedelta(days=(s.datum - ab).days % 7) if ab else None
    plan = wk_plan(s, ab, ta, _alle_buchungen(s, "kommunal", [par], ab), [y for (r, q), x in wk.items() if q == par for y in _agentur_zeile(x, r, ab)]) if ab and laeuft else None
    return {"partei": par, "plan": plan, "wahl": iso(t), "stichtag": iso(t - datetime.timedelta(weeks=14)) if t else None, "laeuft": laeuft, "wochen": max([x["wochen"] for x in z if x["wochen"]] or [1]), "zeilen": z, "gebucht": [buchung_zeile(x) for x in getattr(s, "buchungen", None) or [] if x["wahl"] == "kommunal" and x["partei"] == par], "milieus": LD.MIL}

UMF_STUFEN = [("Wahlabsicht", "§Wahlabsicht§"), ("Milieu", "§Milieu§"), ("Detail", "§Milieu im Detail§"), ("Gesetz", "§Gesetz§")]
def eigene_umfragen(b, par):
    L = liste_von(b, par); ps = b.listen.get(L, [par]); u = getattr(b.s, "eigene_umfragen", {})
    return u.get(par) or (u.get(ps[0]) if b.ich is None or par in ps else None) or []
def sitze_aus(anteile):
    t = sum(anteile.values()) or 1
    try: return WA.knessetwahl({L: a / t for L, a in anteile.items()}, W.ANDERE_ANTEIL, [x for x in W.ABKOMMEN if x[0] in anteile and x[1] in anteile])
    except Exception: return {}
AUFST = {" Einzeln": "§jede Partei einzeln§", " Kommunal": "§Listen vor Ort§"}
def ohne_aufstellung(art): return next((art[:-len(k)] for k in AUFST if art.endswith("Wahlabsicht" + k)), art)
def aufstellung_text(art): return next((t for k, t in AUFST.items() if art.endswith("Wahlabsicht" + k)), None)
def befragte_von(b, par, eig, i):
    """75 Befragte einer eigenen Umfrage, bei älteren die übliche Zahl der Stufe"""
    from kern.aktionen.partei import UMFRAGEN
    n = (getattr(b.s, "umfrage_befragte", None) or {}).get(par, {}).get(i); st, r, *_ = zerlege(eig[i][1]); return n or UMFRAGEN[st.lower()][1 if r else 0]
def zerlege(art):
    """Art einer eigenen Umfrage -> (Stufe, Region, Milieu, Gesetz)"""
    art = ohne_aufstellung(art); d = art.endswith(" Detail"); x = art[:-7] if d else art; r = g = None
    if x.startswith("Region ") and x.endswith(" Wahlabsicht"): return ("Wahlabsicht", x[7:-12], None, None)
    if x.startswith("Region "): r, x = x[7:].split(" Milieu ", 1); return ("Detail" if d else "Milieu", r, x, None)
    if x.startswith("Gesetz "): g, m = x[7:].rsplit(" Milieu ", 1) if " Milieu " in x else (x[7:], None); return ("Gesetz", None, m, g)
    if x.startswith("Milieu "): return ("Detail" if d else "Milieu", None, x[7:], None)
    return ("Wahlabsicht", None, None, None)
def umfrage_mehr(b, x):
    """Zusätzliche Werte einer Umfrage im Detail (kern/umfragen.py, bestellen), sonst None"""
    if not isinstance(x, dict) or "anteile" not in x: return None
    m = {k: x[k] for k in ("anteile", "laune", "lebenslagen", "empoerung", "verdruss", "internet") if k in x} | {"wichtigkeit": x.get("gewichte") or {}}
    if "fluegel" in x: m["fluegel"] = [[f"§{n}§", round(100 * a)] for n, a in x["fluegel"]]
    if x.get("spannen"): m["spannen"] = {a: [max(-100, min(100, v)) for v in sp] for a, sp in x["spannen"].items()}
    if all(isinstance(t, list) for t in x.get("themen") or []) and "themen" in x: m["themen"] = [{"gesetz": g, "will": will_text(b, g, h)} for g, h in x["themen"]]   # alte Spielstände nennen nur die Themen im Land
    return m
def will_text(b, g, h):
    """Was mehr (h = 1) oder weniger (h = -1) bei einem Gesetz heißt, bei Stufen die nächste in dieser Richtung"""
    from . import betraege as B
    if B.art(g) == "betrag": return {"mehr": B.steigt(g, h)}
    o = B.optionen(g, b.spr); i = B.stand(b.s, g)["i"] + (1 if h > 0 else -1); return {"option": o[max(0, min(len(o) - 1, i))]}
def umfrage_ergebnis(b, eig, i, par=None):
    """Eine eigene Umfrage zum Ansehen, mit dem Unterschied zur letzten gleichen Umfrage davor"""
    from kern.aktionen.partei import UMFRAGEN
    d, a, x = eig[i]; st, r, m, g = zerlege(a); n = befragte_von(b, par, eig, i); vor = next((y for _, k, y in reversed(eig[:i]) if k == a), None)
    e = {"nr": i, "datum": iso(d), "stufe": f"§{dict(UMF_STUFEN)[st].strip('§')}§", "region": r, "milieu": m, "gesetz": g, "aufstellung": aufstellung_text(a), "befragte": n, "fehler": round(274 * (.25 / n) ** .5), "zeilen": [], "beteiligung": None, "mehr": None, "gesetz_zeilen": None}
    if st == "Gesetz":
        x = x if isinstance(x, dict) else {m: x}; vor = vor if isinstance(vor, dict) else {}
        return {**e, "gesetz_zeilen": sorted(([k, round(100 * float(v)), round(100 * v) - round(100 * vor[k]) if k in vor else None] for k, v in x.items()), key=lambda y: -y[1])}
    w = x["wahlabsicht"] if m else x; wv = (vor["wahlabsicht"] if m else vor) if vor else {}; si = sitze_aus(w) if st == "Wahlabsicht" and not r and not aufstellung_text(a) else {}; sv = sitze_aus(wv) if si and wv else {}
    e["zeilen"] = [{"liste": L, "anteil": round(100 * v, 1), "diff": round(100 * (v - wv[L]), 1) if L in wv else None, "sitze": round(si.get(L, 0)) if si else None, "sitze_diff": round(si.get(L, 0) - sv.get(L, 0)) if sv else None, "teile": umfrage_teile(b, L, round(si.get(L, 0))) if si and L in b.listen else None} for L, v in sorted(w.items(), key=lambda y: -y[1]) if v >= .01]
    return {**e, "beteiligung": round(100 * x["beteiligung"]) if m else None, "mehr": umfrage_mehr(b, x)}
@sicht("Umfragen")
def umfragen(b, p):
    s = b.s; par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); eig = eigene_umfragen(b, par); L = liste_von(b, par); um = s.umfragen; sch = getattr(s, "umfragen_schnitt", None) or []; dritte = getattr(s, "umfragen_institute", None)
    z = [{"liste": x["liste"], "inst": [round(i.get(x["liste"], 0)) for i in dritte] if dritte else [x["sitze"]], "schnitt": round(sch[-1].get(x["liste"], 0)) if sch else None, "vorher": round(um[-2][1].get(x["liste"], 0)) if len(um) > 1 else None, "ich": x["ich"], "prozent": umfrage_prozent(b, x["liste"]), "schluessel": umfrage_schluessel(b, x["liste"], round(sch[-1].get(x["liste"], 0)) if sch else x["sitze"]), "fraktion": x["fraktion"]} for x in umfrage_tabelle(b)["zeilen"]] if um else []
    akt_ = set(parteien_aktiv(s)); da = {x["liste"] for x in z}; ohne = [{"liste": x, "prozent": umfrage_prozent(b, x), "ich": bool(b.ich and b.ich in b.listen.get(x, [x]))} for x in b.listen if x not in da and any(q in akt_ for q in b.listen[x])]   # 180 auch die Parteien ohne Sitz
    ohne = sorted([x for x in ohne if x["prozent"] and (x["prozent"][0] >= .1 or x["ich"])], key=lambda x: -x["prozent"][0])
    wa = [(d, sitze_aus(x)) for d, a, x in eig if a == "Wahlabsicht"][-12:]; gross = max((um[-1][1] if um else {L: 1}).items(), key=lambda kv: kv[1] if kv[0] != L else -1)[0]
    nr = p.get("nr"); nr = nr if isinstance(nr, int) and 0 <= nr < len(eig) else len(eig) - 1
    meine = [{"nr": i, "datum": iso(d), **dict(zip(("stufe", "region", "milieu", "gesetz"), (f"§{dict(UMF_STUFEN)[zerlege(a)[0]].strip('§')}§", *zerlege(a)[1:]))), "aufstellung": aufstellung_text(a)} for i, (d, a, _) in enumerate(eig)][::-1][:60]
    return {"partei": par, "liste": L, "datum": um[-1][0] if um else None, "ohne": ohne, "institute": len(dritte) if dritte else 1, "zeilen": z, "preise": {k: v * s.preis for k, v in UM.PREIS.items()}, "stufen": UMF_STUFEN, "regionen": list(W.M.D["regionen"]), "milieus": LD.MIL, "gesetze": list(A.G),
            "eigene": {"datum": iso(wa[-1][0]), "reihen": [{"liste": x, "w": [round(d[1].get(x, 0)) for d in wa]} for x in (L, gross)]} if wa else None,
            "meine": meine, "ergebnis": umfrage_ergebnis(b, eig, nr, par) if eig else None}

def _aussichten(s, p, q):
    """133 je Form die echte Aussicht, nur Formen, bei denen ein Ja denkbar ist"""
    from kern.aktionen import buendnisse as BN
    if BN._grund(s, p, q): return {}
    with BN.probe(s): r = {f"{f}{'|' + w if w else ''}": BN.aussicht(s, p, q, f, w) for f, w in (("anschluss", "ich_gehe"), ("anschluss", "sie_kommen"), ("fusion", None))}
    return {k: v for k, v in r.items() if v}

@sicht("UmfragenVerlauf")
def umfragen_verlauf(b, p):
    """76 Verlauf der eigenen Umfragen, landesweit oder je Region. Gleiche Umfragen vom selben Tag werden ein Punkt, nach Befragten gewichtet"""
    s = b.s; par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); eig = eigene_umfragen(b, par); arten = {}
    for i, (d, a, x) in enumerate(eig):
        st, r, *_ = zerlege(a)
        if st == "Wahlabsicht": arten.setdefault((r, aufstellung_text(a)), {}).setdefault(iso(d), []).append((befragte_von(b, par, eig, i), x))
    gebiete = [[f"{r or ''}|{i}", r, t] for i, (r, t) in enumerate(arten)]; wahl_ = next((k for k, (g, *_) in zip(arten, gebiete) if g == p.get("gebiet")), next(iter(arten), None))
    if wahl_ is None: return {"partei": par, "gebiete": [], "reihen": []}
    tage = sorted(arten[wahl_].items()); pkt = []
    for d, xs in tage:
        n = sum(k for k, _ in xs); an = {L: sum(k * x.get(L, 0.0) for k, x in xs) / n for L in {y for _, x in xs for y in x}}
        pkt.append((d, n, an, sitze_aus(an) if wahl_ == (None, None) else {}))
    ls = sorted({L for _, _, an, _ in pkt for L in an}, key=lambda L: -pkt[-1][2].get(L, 0.0)); mein = liste_von(b, par)
    return {"partei": par, "gebiete": gebiete, "gebiet": next(g for k, (g, *_) in zip(arten, gebiete) if k == wahl_), "tage": [[d, n, round(274 * (.25 / n) ** .5, 1)] for d, n, *_ in pkt], "sitze": bool(pkt[-1][3]),
            "reihen": [{"liste": L, "ich": L in (mein, par), "prozent": [round(100 * an.get(L, 0.0), 1) for _, _, an, _ in pkt], "sitze": [round(si.get(L, 0)) for *_, si in pkt]} for L in ls if pkt[-1][2].get(L, 0) >= .005 or L in (mein, par)]}

@sicht("Anbieten")
def anbieten(b, p):
    s = b.s; z = []
    if not b.ich: return {"ich": None, "zeilen": []}
    for q in parteien_aktiv(s):
        if q == b.ich: continue
        try: w = KM.bw(q, b.ich)
        except Exception: w = -100
        if _SP.ist(q): formen, farbe = {"anschluss|ich_gehe": "gelb", "anschluss|sie_kommen": "gelb", "fusion": "gelb"}, c("grau", "anderer Spieler")
        else:   # 133 die Farbe ist die beste echte Aussicht, nur reden ist kein Grün
            formen = _aussichten(s, b.ich, q); beste = next((f for f in ("gruen", "gelb", "orange", "rot", "schwarz") if f in formen.values()), None)
            farbe = c(beste, {"gruen": "gute Chance", "gelb": "vielleicht", "orange": "verlangt mehr", "rot": "kaum", "schwarz": "kaum"}[beste]) if beste else c("grau", "will nicht reden")
        z.append({"partei": q, "farbe": farbe, "w": w, "formen": formen})
    z.sort(key=lambda x: (not x["formen"], ("gruen", "gelb", "orange", "rot", "schwarz", "grau").index(x["farbe"]["f"]), -x["w"])); [x.pop("w") for x in z]
    if not z: return {"ich": None, "zeilen": []}
    g = p.get("partei") if any(x["partei"] == p.get("partei") for x in z) else z[0]["partei"]; ch, c2 = PO.chef(s, b.ich), PO.chef(s, g)
    ge = [x for x in A.prioritaeten(g)][:4] if g in A.POS else []
    from kern.aktionen import buendnisse as BN
    with BN.probe(s): klein, gross = BN._paar(s, b.ich, g)   # 53 vor dem Abschicken steht da, wer in wem aufgeht
    return {"formen": next(x["formen"] for x in z if x["partei"] == g), "geht_auf": klein, "bleibt": gross, "ich": b.ich, "zeilen": z, "partei": g, "farbe": next(x["farbe"] for x in z if x["partei"] == g), "chef": ch and ch["name"], "chef2": c2 and c2["name"], "gesetze": ge}
@sicht("Aufstellung")
def aufstellung(b, p):
    s = b.s; par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); f = PO.FRAKTION_DER_PARTEI.get(par, par); ups = getattr(s, "umfrage_partei_sitze", None) or {}; n = round(ups.get(par, FI.partei_sitze(s).get(par, 0)))
    grs = PO.gruppen(f, par) if f in V.HAUPT else []; ges = sum(w for *_, w in grs) or 1; ro = sorted(((m, a, w / ges) for m, a, w in grs), key=lambda x: -x[2])
    jetzt = {tuple(k[-2:]): v for k, v in (getattr(s, "gruppen_sitze", None) or {}).items() if k[0] == f} if isinstance(getattr(s, "gruppen_sitze", None), dict) else {}
    roh = [x[2] * n for x in ro]; pl = [int(x) for x in roh]
    for i in sorted(range(len(roh)), key=lambda i: pl[i] - roh[i])[:max(0, n - sum(pl))]: pl[i] += 1
    return {"partei": par, "plaetze": n, "gruppen": [{"milieu": m, "anteil": a, "a_text": ANTEIL[a], "prozent": round(100 * w), "plaetze": k} for (m, a, w), k in zip(ro, pl)]}

from . import sicht_knesset, sicht_ereignisse, sicht_archiv   # noqa: E402  Anmeldung der übrigen Seiten
