"""Ansichten der Ereignisse vor und nach Wahlen. Steht eine Frage des Spiels offen, kommt sie als frage mit, sonst zeigt die Seite den Stand"""
import datetime, itertools, random, re, sys
from .ansichten import (rats_parteien, sicht, A, V, W, LD, FI, PO, KO, KM, GZ, UM, RG, B, N, WA, c, stufen, iso, fl, pos, amt, liste_von, parteien_aktiv, umfrage_tabelle, fragen, termine, regionswahl, lager_von, lager_sitze, person_kurz, STUFE, groll_farbe, BU)
from .sicht_knesset import zufriedenheit, st_partner, minister, bestaetigung_zeilen, blockade
def frage(b, *namen):
    fs = [f for f in fragen(b) if f.get("bildschirm") in namen]; i = b.p.get("frage")
    return next((f for f in fs if str(f["id"]) == str(i)), fs[0] if fs else None)
def bez(b, p, q):
    try: return KM.bw(p, q)
    except Exception: return -100
def bez_farbe(w): return stufen(-w, (-40, "gruen", "gut"), (0, "gelb", "mittel"), (40, "orange", "schlecht"), (None, "rot", "sehr schlecht"))
def aussicht(w): return stufen(-w, (-60, "gruen", "gute Chance"), (-20, "gelb", "vielleicht"), (20, "orange", "eher nicht"), (None, "rot", "kaum"))
def leute(b, p): return [q["name"] for q in sorted(PO.aktive(b.s, p), key=lambda q: (not q["chef"], -q["bek"]))][:8] if p else []
def ich_oder(b): return b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get))

@sicht("Listen")
def listen(b, p):
    s = b.s; ich = ich_oder(b); L = liste_von(b, ich); ps = b.listen.get(L, [ich]); um = s.umfragen[-1][1] if s.umfragen else {}; ups = getattr(s, "umfrage_partei_sitze", None) or {}
    pa = sorted(([q, bez(b, q, ich)] for q in parteien_aktiv(s) if q not in ps), key=lambda x: -x[1]); g = p.get("partner") or pa[0][0]; t = next((x for x in termine(b) if x["ziel"] == "Listen"), None); ch, c2 = PO.chef(s, ich), PO.chef(s, g)
    anteil = getattr(s, "umfrage_anteile", None) or {}; zus = None
    if anteil:   # Vorschau aus der letzten öffentlichen Umfrage, beide Listen zusammengezählt
        Lg = liste_von(b, g); a = {k: float(v) for k, v in anteil.items()}
        if Lg in a and L in a and Lg != L: a[L] += a.pop(Lg)
        try: zus = round(WA.knessetwahl(a, W.ANDERE_ANTEIL, [x for x in W.ABKOMMEN if x[0] in a and x[1] in a]).get(L, 0))
        except Exception: zus = None
    return {"ich": ich, "frage": frage(b, "Listen"), "angebote": [f for f in fragen(b) if f.get("bildschirm") == "Listen"], "termin": t, "listen": [{"liste": x, "parteien": y, "sitze": round(um.get(x, 0))} for x, y in b.listen.items()], "partner": [[q, aussicht(w)] for q, w in pa], "gewaehlt": g, "aussicht": aussicht(dict(pa)[g]),
            "chefs": [x["name"] for x in (ch, c2) if x], "allein": round(um.get(L, 0)) if um else None, "zusammen": zus, "eigene_liste": ps, "ressorts": A.RESSORTS}

def restsitz(b, anteile, x, y):
    """Bringt das Abkommen einen Sitz mehr. Gerechnet mit der letzten öffentlichen Umfrage und zwei kleinen Verschiebungen"""
    treffer = 0
    for d in (0.0, .003, -.003):
        a = {k: max(0.0, float(v) + (d if k == x else 0)) for k, v in anteile.items()}
        try: o = WA.knessetwahl(a, W.ANDERE_ANTEIL, []); m = WA.knessetwahl(a, W.ANDERE_ANTEIL, [(x, y)])
        except Exception: return c("grau", "unklar")
        treffer += m.get(x, 0) + m.get(y, 0) > o.get(x, 0) + o.get(y, 0)
    return c("gruen", "wahrscheinlich") if treffer == 3 else c("gelb", "möglich") if treffer else c("rot", "kaum")
@sicht("Stimmteilung")
def stimmteilung(b, p):
    s = b.s; ich = ich_oder(b); L = liste_von(b, ich); an = getattr(s, "umfrage_anteile", None) or {}; abk = getattr(s, "abkommen", None); start = abk is None
    abk = list(abk if not start else [x for x in W.ABKOMMEN if x[0] in b.listen and x[1] in b.listen]); mein = next(([x for x in y if x != L][0] for y in abk if L in y), None); z = []
    for M_ in b.listen:
        if M_ == L: continue
        w = min(bez(b, b.listen[M_][0], ich), bez(b, ich, b.listen[M_][0])); v = next((x for x in abk if M_ in x), None)
        z.append({"liste": M_, "bez": bez_farbe(w), "rest": restsitz(b, an, L, M_) if L in an and M_ in an else c("grau", "unklar"), "vergeben": bool(v) and L not in v, "mein": M_ == mein, "w": w})
    z.sort(key=lambda x: -x["w"]); [x.pop("w") for x in z]
    return {"ich": ich, "liste": L, "zeilen": z, "abkommen": [list(x) for x in abk], "termin": next((x for x in termine(b) if x["ziel"] == "Stimmteilung"), None), "frage": frage(b, "Stimmteilung")}

def _ruht(w, L):
    """221 aufgegangene Parteien stehen nicht mehr am Wahlabend, solange sie keine Sitze haben"""
    return not w["sitze"].get(L) and all(q in BU.RUHEND for q in ((w.get("listen") or {}).get(L) or [L]))
def wahlnacht(w):
    """Der Abend zum Ansehen, drei Prognosen um 22 Uhr und die Auszählung in Schritten. Der letzte Schritt ist das echte Ergebnis, alles davor
    wackelt mit einem eigenen Zufall um das Ergebnis herum und ändert nichts am Spiel. Kleine Listen schwanken im Verhältnis stärker, so
    bleibt die Sperrklausel lange offen"""
    from kern import wahl as WA; z = random.Random("wahlabend " + str(w["datum"]) + str(sorted(w["sitze"].items()))); an = w["anteile"]; ls = [L for L, a in an.items() if a >= .003 and not _ruht(w, L)]
    def sitze(x):
        t = sum(x.values()); return WA.knessetwahl({L: a / t for L, a in x.items()}, W.ANDERE_ANTEIL, [tuple(y) for y in w.get("abkommen") or [] if y[0] in x and y[1] in x])
    zug = {L: z.gauss(0, 1) for L in ls}; streu = lambda L: .045 / max(.02, an[L]) ** .5   # bei 23 % etwa 2 Punkte, bei 3,5 % etwa 0,8 Punkte
    def bild(k, sd):
        x = {L: an[L] * max(.3, 1 + streu(L) * sd * (.7 * zug[L] + .7 * k[L])) for L in ls}; t = sum(x.values()) / (sum(an[L] for L in ls) or 1); return {L: a / t for L, a in x.items()}
    prog = []
    for _ in range(3): x = bild({L: z.gauss(0, 1) for L in ls}, .55); prog.append({L: round(n) for L, n in sitze(x).items()})
    st = []; k = {L: z.gauss(0, 1) for L in ls}
    for pct, uhr in ((4, "22:40"), (11, "23:30"), (24, "0:20"), (38, "1:10"), (55, "2:00"), (71, "3:10"), (86, "4:30"), (96, "6:00")):
        k = {L: .75 * k[L] + .66 * z.gauss(0, 1) for L in ls}; x = bild(k, (1 - pct / 100) ** .5); s_ = sitze(x); st.append({"pct": pct, "uhr": uhr, "zeilen": {L: [round(100 * x[L] * (1 - W.ANDERE_ANTEIL), 2), round(s_.get(L, 0))] for L in ls}})
    st.append({"pct": 100, "uhr": "", "zeilen": {L: [round(100 * an[L] * (1 - W.ANDERE_ANTEIL), 2), round(w["sitze"].get(L, 0))] for L in ls}})
    return {"prognosen": prog, "stufen": st, "lager": {L: lager_von(L) for L in ls}, "huerde": round(100 * WA.HUERDE, 2)}
@sicht("Wahlabend")
def wahlabend(b, p):
    s = b.s; ws = regionswahl(b); w = ws[-1] if ws else None; nr = 19 + getattr(s, "wahlen_gezaehlt", 0)
    if not getattr(s, "wahlen_gezaehlt", 0): return {"leer": True, "nr": 20, "wahl": iso(s.termine.get("knesset")), "jetzt": umfrage_tabelle(b)["zeilen"]}
    if not w: w = {"datum": iso(getattr(s, "letzte_wahl", None)), "sitze": {k: v for k, v in s.sitze.items()}, "anteile": {k: float(v) for k, v in (getattr(s, "wahl_anteile", None) or {}).items()}, "vorher": {}, "vorher_anteile": {}, "beteiligung": None, "listen": {k: v for k, v in b.listen.items()}}
    va = w.get("vorher_anteile") or {}; gf = 1 - W.ANDERE_ANTEIL; gv = gf if nr > 20 else 1.0   # an allen gültigen Stimmen, die Werte von 2013 sind es schon
    z = [{"liste": L, "sitze": round(w["sitze"].get(L, 0)), "diff": round(w["sitze"].get(L, 0) - w["vorher"][L]) if L in w.get("vorher", {}) else None, "anteil": round(100 * a * gf, 1), "a_diff": round(100 * (a * gf - va[L] * gv), 1) if L in va else None, "ich": bool(b.ich and b.ich in (w["listen"].get(L) or [L]))} for L, a in w["anteile"].items() if a >= .003 and not _ruht(w, L)]
    jp = w.get("je_partei") or ({p_: round(k) for p_, k in (getattr(s, "sitze_parteien", None) or {}).items()} if w["datum"] == (ws[-1]["datum"] if ws else None) else {})   # 473 Sitze je Partei der Liste
    for x in z:
        ps = w["listen"].get(x["liste"]) or []; x["teile"] = [[q, jp.get(q, 0)] for q in sorted(ps, key=lambda q: -jp.get(q, 0))] if len(ps) > 1 and sum(jp.get(q, 0) for q in ps) == x["sitze"] and x["sitze"] else None
    f = next((f for f in b.partie.fragen() if f.get("pflicht")), None) if b.partie.spieler else None; an = {k: v * 100 * (1 - W.ANDERE_ANTEIL) for k, v in w["anteile"].items()}
    from kern import wahl as WA
    return {"abend": wahlnacht(w) if w.get("regionen") is not None else None, "weiter": [f.get("bildschirm") or "Nachrichten", {"frage": f["id"]}] if f else ["Regierungsbildung", {}], "live": bool(p.get("live")),
            "gescheitert": sorted(([L, round(a, 2)] for L, a in an.items() if a >= 1 and not w["sitze"].get(L)), key=lambda x: -x[1]), "huerde": round(100 * WA.HUERDE, 2), "lager": lager_sitze({L: w["sitze"].get(L, 0) for L in w["anteile"]}, getattr(s, "lager_wahl", None)),
            "nr": nr, "listen": {L: list(ps) for L, ps in (w.get("listen") or {}).items() if len(ps) > 1}, "datum": w["datum"], "zeilen": sorted(z, key=lambda x: (-x["sitze"], -x["anteil"])), "beteiligung": w.get("beteiligung"), "gesamt": w.get("beteiligung_gesamt"), "uebergang": b.uebergang, "offen": bool(frage(b, "Regierungsbildung", "Verhandler", "Koalition", "Zuschauer"))}

def kombinationen(b, mit=None, n=6):
    """Mögliche Mehrheiten ohne überzählige Partner, von den beiden größten Fraktionen aus. Reihenfolge nach dem Beziehungswert der Partner zum Kopf"""
    out = []; fr = [f for f in sorted(b.sz, key=lambda f: -b.sz[f]) if f in V.HAUPT]
    for k in fr[:2]:
        rest = [f for f in fr if f != k and V.BW.get((f, k), 0) > -60]
        for r in range(1, min(6, len(rest)) + 1):
            for x in itertools.combinations(rest, r):
                g = b.sz[k] + sum(b.sz[f] for f in x)
                if g < 61 or any(g - b.sz[f] >= 61 for f in x) or mit and mit not in (k,) + x: continue
                if any(V.BW.get((f, h), 0) < -60 for f in x for h in x if f != h): continue
                out.append(((k,) + x, g, sum(b.sz[f] * V.BW.get((f, k), 0) for f in x) / max(1, g - b.sz[k])))
    out.sort(key=lambda x: -x[2]); return out[:n]
def echte_marken(b, f):
    """Koalitionen mit Mehrheit und was jede Partei in der Sondierung wirklich sagt (457). Der eigene Eintrag ist offen, das entscheidet der
    Spieler. Vorn stehen die mit den wenigsten Nein, dann die besten für den, der verhandelt"""
    m = RG.sondierung_vorschau(dict(b.sz)); out = []
    for c, x in m.items():
        g = sum(b.sz.get(q, 0) for q in c)
        if g < 61: continue
        a = {q: bool(x[q][0]) for q in c if q != f}; out.append((sum(not v for v in a.values()), -x[c[0]][1], c, g, a))
    return [(c, g, a) for _, _, c, g, a in sorted(out, key=lambda y: y[:2])]
def empfohlen(b):
    """48 Wer beim Präsidenten wen empfohlen hat, je Kandidat mit den Sitzen und der Koalition, die er will"""
    W = getattr(b.s, "koalsuche", None); e = (W or {}).get("empfohlen")
    if not e: return None
    k = sorted({x for x in e.values() if x}, key=lambda x: -sum(b.sz.get(f, 0) for f, y in e.items() if y == x))
    return {"kandidaten": [{"kopf": x, "sitze": sum(b.sz.get(f, 0) for f, y in e.items() if y == x), "von": [[f, b.sz.get(f, 0)] for f in sorted(e, key=lambda f: -b.sz.get(f, 0)) if e[f] == x]} for x in k],
            "niemand": [[f, b.sz.get(f, 0)] for f in sorted(e, key=lambda f: -b.sz.get(f, 0)) if not e[f] and b.sz.get(f)]}
def empfehlungen(b):
    """Voraussichtliche Empfehlungen an den Präsidenten nach dem Lager der beiden Führenden"""
    fu = [f for f in getattr(V, "LAGER_FUEHR", []) if f and b.sz.get(f)][:2]; z = {f: 0 for f in fu}; ohne = 0
    for f, n in b.sz.items():
        k = next((x for x in fu if f == x or V.LAGER.get((f, x))), None)
        if k: z[k] += n
        else: ohne += n
    return [[(V.CH.get(f) or {}).get("name"), n, f] for f, n in sorted(z.items(), key=lambda x: -x[1])], ohne
def versuche(b):
    """461 Stand einer laufenden Regierungsbildung, die gescheiterten Versuche und der nächste Termin"""
    W = getattr(b.s, "koalsuche", None)
    if not W or not W.get("weiter"): return None
    z = []
    for kopf, c_, antw, weg in W["log"]:
        g = lambda *w: [f.lstrip("~") for f, a in antw.items() if a in w]
        wer, was = (weg, "nein") if weg else (g("nein"), "nein") if g("nein") else (g("gegen"), "keine Einigung") if g("gegen") else (g("ent"), "nur Enthaltung") if g("ent") else ([], "abgebrochen")
        z.append({"kopf": kopf, "koalition": [f.lstrip("~") for f in c_ or ()], "wer": wer, "was": c("rot", was)})
    return {"nr": W["nr"], "am": iso(W["weiter"]), "zeilen": z}
@sicht("Regierungsbildung")
def regierungsbildung(b, p):
    f = b.f or max(b.sz, key=b.sz.get); em, ohne = empfehlungen(b); fr = frage(b, "Regierungsbildung")
    zeig = lambda x: {"fraktionen": [[q, None if q == f else c("gruen", "ja") if x[2][q] else c("rot", "nein")] for q in x[0]], "sitze": x[1]}
    alle = echte_marken(b, f)
    return {"fraktion": f, "frage": fr, "mit": [zeig(x) for x in alle if f in x[0]][:3], "ohne": [zeig(x) for x in alle if f not in x[0]][:4], "kandidaten": em, "empfohlen": empfohlen(b), "uebergang": b.uebergang, "versuche": versuche(b),
            "neuwahl": iso(b.s.termine.get("knesset")) if b.s.regierung.get("geschaeftsfuehrend") and not getattr(b.s, "bildung_offen", False) else None}
@sicht("Zuschauer")
def zuschauer(b, p):
    s = b.s; em, ohne = empfehlungen(b); r = s.regierung; ges = sum(b.sz.get(f, 0) for f in b.koal); fr = frage(b, "Zuschauer")
    return {"frage": fr, "empfohlen": empfohlen(b), "empfehlungen": em, "ohne": ohne, "uebergang": b.uebergang, "kopf": b.kopf, "mp": (V.CH.get(b.kopf) or {}).get("name"), "partner": list(b.koal[1:]), "tolerierer": list(b.tol), "sitze": ges, "versuch": r.get("versuch"), "seit": iso(r.get("ab")), "ressorts": [[x, V.HAUPT.get(h)] for x, h in b.halter.items() if h]}
@sicht("Koalition")
def koalition(b, p):
    f = b.f or b.kopf; k = b.kopf
    return {"frage": frage(b, "Koalition"), "fraktion": f, "ich": b.ich, "kopf": k, "mp": (V.CH.get(k) or {}).get("name"), "wunsch": list((V.WR.get(f) or ([],))[0]) if f in V.WR else [], "gesetze": [g for g in A.prioritaeten(V.HAUPT.get(f, b.ich))][:4] if V.HAUPT.get(f) in A.POS else [], "partner": [[x, zufriedenheit(b, x) if not b.uebergang else c("grau", "offen")] for x in b.koal[1:] if x != f]}
@sicht("Verhandler")
def verhandler(b, p):
    f = b.f or max(b.sz, key=b.sz.get); ks = [x for x in kombinationen(b, f, 12) if x[0][0] == f][:5] or [x for x in kombinationen(b, f, 5)]
    i = int(p.get("option") or 0); wahl = ks[min(i, len(ks) - 1)] if ks else None; pa = p.get("partner") or (wahl[0][1] if wahl and len(wahl[0]) > 1 else None)
    return {"frage": frage(b, "Verhandler"), "fraktion": f, "optionen": [{"fraktionen": list(x[0]), "sitze": x[1], "chip": aussicht(x[2])} for x in ks], "option": min(i, len(ks) - 1) if ks else 0, "partner": pa, "wunsch": list((V.WR.get(pa) or ([],))[0]) if pa else [], "ressorts": A.RESSORTS, "gesetze": [g for g in A.prioritaeten(V.HAUPT[pa])][:4] if pa in V.HAUPT and V.HAUPT[pa] in A.POS else []}
@sicht("Erweiterung")
def erweiterung(b, p):
    s = b.s; ges = sum(b.sz.get(f, 0) for f in b.koal); z = []
    for f, n in b.sz.items():
        if f in b.koal or f not in V.HAUPT: continue
        w = min([V.BW.get((f, x), 0) for x in b.koal] or [0]); z.append({"fraktion": f, "sitze": ges + n, "chip": aussicht(w), "w": w})
    z.sort(key=lambda x: -x["w"]); [x.pop("w") for x in z]; g = p.get("partner") or (z[0]["fraktion"] if z else None); wr = list((V.WR.get(g) or ([],))[0]) if g else []
    r = p.get("ressort") or (wr[0] if wr else None); mi = minister(b, r) if r else None
    return {"frage": frage(b, "Erweiterung"), "sitze": ges, "partner": z, "gewaehlt": g, "wunsch": wr, "ressort": r, "verliert": mi, "gesetze": [x for x in A.prioritaeten(V.HAUPT[g])][:4] if g and V.HAUPT[g] in A.POS else [], "uebergang": b.uebergang, "darf": b.rolle == "kopf",
            "bisher": [[x, c("rot", "wird unzufriedener") if g and V.BW.get((x, g), 0) < -40 else c("orange", "wird unzufriedener") if g and V.BW.get((x, g), 0) < 0 else zufriedenheit(b, x)] for x in b.koal[1:]] if not b.uebergang else [],
            "aerger": [[m, c("orange", "spürbar")] for m in LD.MIL if g and m in {y for x in b.koal for y in (A.ZIEL.get(V.HAUPT.get(x)) or [])} and any(A.REL[m].get(y, 0) <= -1 for y in (A.ZIEL.get(V.HAUPT[g]) or []))]}
@sicht("Verhandlung")
def verhandlung(b, p):
    f = frage(b, "Verhandlung"); d = (f or {}).get("daten") or {}; q = d.get("partei") or d.get("partner") or d.get("von")
    return {"frage": f, "partei": q, "ich": ich_oder(b), "chefs": [x["name"] for x in (PO.chef(b.s, ich_oder(b)), PO.chef(b.s, q) if q else None) if x], "gesetze": A.prioritaeten(q)[:4] if q in A.POS else []}
@sicht("Zustimmung")
def zustimmung(b, p):
    f = frage(b, "Zustimmung"); d = (f or {}).get("daten") or {}; g = d.get("gesetz"); aus = {"frage": f, "gesetz": g}
    if g in A.G:
        r = d.get("richtung") or d.get("d") or 1; e = d.get("fraktion") or d.get("von") or b.kopf
        n = B.stand(b.s, g)["i"] if B.art(g) == "auswahl" else None
        aus.update(einbringer=e, optionen=B.optionen(g, b.spr), neu={"i": n + r} if n is not None else {"betrag": B.betrag(b.s, g, r)}, ressort=A.ZUSTIMMUNG.get(g) if b.halter.get(A.ZUSTIMMUNG.get(g)) == b.f else A.G[g]["ressort"],
                   ki=[[m, c("schwarz", "Kerninteresse verletzt") if A.KI_MIL[g][1] == -r else c("gruen", "Kerninteresse erfüllt"), c("gruen", "zufrieden") if A.KI_MIL[g][1] == -r else c("orange", "enttäuscht")] for m in A.KI_MIL[g][0]] if g in A.KI_MIL else [])
    return aus
@sicht("Veto")
def veto(b, p):
    s = b.s; f = frage(b, "Veto"); rot = getattr(s, "rotation", None) or {}; um = s.umfragen[-1][1] if s.umfragen else {}; w = rot.get("wechsel")
    return {"frage": f, "wechsel": (V.CH.get(rot.get("zweiter")) or {}).get("name"), "wechsel_f": rot.get("zweiter"), "mp": (V.CH.get(b.kopf) or {}).get("name"), "umfrage": round(um.get(liste_von(b, b.ich), 0)) if b.ich and um else None, "ich": b.ich, "datum": iso(w) if w and w.year < 9000 else None}
@sicht("GemeinsamerStaat")
def gemeinsamer_staat(b, p):
    g = "gemeinsamer Staat mit gleicher Staatsbürgerschaft"; o = b.partie.optionen or {}
    return {"beschlossen": B.stand(b.s, g)["i"] == 0, "frage": frage(b, "GemeinsamerStaat"), "name": (o.get("staat") or {}).get("name"), "flagge": (o.get("staat") or {}).get("flagge", 0)}

def praes_kandidat(b, par):
    """Wer nominiert werden kann, wie personen._nominierung"""
    s = b.s; return [q["name"] for q in PO.aktive(s, par) if not q.get("amt") and not q.get("chef") and PO.alter(s, q) >= 60 and q["bek"] >= 50 and q["typ"] not in ("Egoist", "Volkstribun") and not (q.get("sperre_bis") and s.datum.isoformat() < q["sperre_bis"])]
@sicht("Praesident")
def praesident(b, p):
    s = b.s; alle = dict(getattr(s, "praes_kandidaten", None) or {}); ka = {}; stuetzt = {}; t = [x for x in termine(b) if x["art"] == "praesident"]; z = []; ohne = 0
    for f, n in alle.items():   # 196 mehrere Fraktionen können dieselbe Person stützen
        e = next((k for k, x in ka.items() if x == n), None); stuetzt[f] = e or f
        if e is None: ka[f] = n
    st = {f: 0 for f in ka}
    for f, n in sorted(b.sz.items(), key=lambda x: -x[1]):
        w = max(ka, key=lambda k: 100 if stuetzt.get(f) == k else V.BW.get((f, k), 0)) if ka and not (f == b.f and f not in stuetzt) else None
        if w: st[w] += n
        else: ohne += n
        z.append({"fraktion": f, "sitze": n, "kandidat": ka.get(w), "ich": f == b.f})
    return {"kandidaten": [{"name": ka[f], "fraktion": f, "von": [x for x, y in stuetzt.items() if y == f], "stimmen": n} for f, n in sorted(st.items(), key=lambda x: -x[1])], "offen": ohne, "zeilen": z, "termine": t, "darf": bool(b.f and b.sz.get(b.f, 0) >= 10), "wahl": praes_kandidat(b, b.ich) if b.ich else [], "ich": b.ich, "praesident": s.praesident, "bis": iso(s.praesident_bis), "frage": frage(b, "Praesident")}
@sicht("PraesidentWahl")
def praesident_wahl(b, p):
    s = b.s; e = next((x for x in reversed(s.chronik) if "wird Staatspräsident (" in x[1]), None); q = b.person(s.praesident)
    return {"praesident": s.praesident, "gewaehlt": iso(e[0]) if e else None, "stimmen": int(re.search(r"\((\d+) Stimmen", e[1])[1]) if e else None, "frau": bool(N.aussehen_aus(s.praesident, q).get("frau")) if q else False, "bis": iso(s.praesident_bis)}

# ---------- Kommunal ----------
def kommunal_ergebnis(b):
    """Bürgermeister und Stimmen der letzten Wahl je Stadt aus der Chronik"""
    s = b.s; out = {}
    for d, x in reversed(s.chronik):
        m = re.match(r"(Kommunalwahl|Stichwahl) ([^:]+):", x)
        if not m or m[2] in out and out[m[2]].get("prozent"): continue
        pz = re.search(r"\(([^()]*?), (\d+) %\)", x); o = out.setdefault(m[2], {"datum": d}); o.setdefault("datum", d)
        if pz: o["prozent"] = int(pz[2])
    return out
def rat(b, r):
    x = {k: v for k, v in (b.s.raete.get(r) or {}).items() if v}; return {"region": r, "sitze": sorted(x.items(), key=lambda y: -y[1]), "groesse": sum(x.values()), "koalition": rats_parteien(b.s, r), "stadt": r in KM.STAEDTE, "vize": next(({"name": q["name"], "partei": q.get("partei")} for q in b.s.politiker if q.get("heimat") == r and q.get("amt") in ("Vize-Bürgermeister", "Vorsitz Regionalrat") and q["status"] == "aktiv"), None)}
def kommunal_eigen(b):
    """491 Eigenes Ergebnis je Ort, der letzte Wahltag zuerst. Wer zugelegt hat, zählt nach Sitzen gegen die Wahl davor."""
    s = b.s; ich = b.ich; aus = []
    if not ich: return []
    for r, e in (getattr(s, "kommunal_ergebnis", None) or {}).items():
        l = next((l for l in e["listen"] if ich in l[0]), None); alt = e.get("alt"); bm = s.buergermeister.get(r) or {}; st = (getattr(s, "stichwahl", None) or {}).get(r)
        va = next((x for x in alt["listen"] if ich in x[0]), None) if alt else None; jetzt, vor = e["sitze"].get(ich, 0), e["vorher"].get(ich, 0)
        if l is None and not vor: continue
        plus = sorted(((q, n - e["vorher"].get(q, 0)) for q, n in e["sitze"].items() if q != ich and n > e["vorher"].get(q, 0)), key=lambda x: -x[1])[:3]
        aus.append({"region": r, "stadt": r in KM.STAEDTE, "datum": iso(e["datum"]), "angetreten": l is not None, "partner": [q for q in l[0] if q != ich] if l else [], "form": l[3] if l else None, "anteil": round(100 * l[1], 1) if l else None, "eigen": round(100 * e["anteil"].get(ich, 0), 1),
                    "noetig": round(100 * e["noetig"][ich], 1) if ich in e["noetig"] else None, "sitze_liste": l[2] if l else 0, "sitze": jetzt, "vorher": vor, "groesse": e["groesse"], "alt": round(100 * alt["anteil"].get(ich, 0), 1) if alt else None, "alt_partner": [q for q in va[0] if q != ich] if va else [],
                    "plus": [list(x) for x in plus] if jetzt < vor else [], "bm": bm.get("name") if not st else None, "bm_partei": bm.get("partei") if not st else None, "stichwahl": iso(st["tag"]) if st else None})
    return sorted(aus, key=lambda x: x["datum"], reverse=True)
@sicht("Kommunalwahl", "KommunalArcade")
def kommunalwahl(b, p):
    s = b.s; arc = any(r not in KM.STAEDTE for r in s.raete); soll = "KommunalArcade" if arc else "Kommunalwahl"
    if b.name != soll: return {"umleiten": soll, "param": p}
    e = kommunal_ergebnis(b); sw = getattr(s, "stichwahl", None) or {}; z = []
    zul = max((x["datum"] for x in e.values()), default=None); neu_ = [r for r in s.raete if zul and r in e and e[r]["datum"] == zul]   # 467 zuerst ein Ort der letzten Wahl, wenn möglich mit eigenen Sitzen
    reg = p.get("region") or next((r for r in neu_ if b.ich and s.raete[r].get(b.ich)), neu_[0] if neu_ else "Tel Aviv-Jaffa")
    for r in s.raete:
        bm = s.buergermeister.get(r) or {}; st = sw.get(r); z.append({"region": r, "stadt": r in KM.STAEDTE, "bm": bm.get("name") if not st else None, "partei": bm.get("partei") if not st else None, "stichwahl": iso(st["tag"]) if st else None, "paar": list(st["paar"]) if st else None, "prozent": (e.get(r) or {}).get("prozent"), "ich": r == reg})
    t = [x for x in termine(b) if x["ziel"] == "Kommunalwahl"]
    v_ = (getattr(s, "kommunal_voll", None) or {}).get(reg)
    voll = {"datum": iso(v_["datum"]), "listen": [[list(l), round(100 * a, 1), k, k - alt] for l, a, k, alt in v_["listen"]],
            "bm": [{"datum": iso(g["datum"]), "sieger": g["sieger"], "kandidaten": [[n_, q, round(100 * a, 1)] for n_, q, a in g["kandidaten"]]} for g in v_["bm"]]} if v_ else None
    return {"voll": voll, "eigen": kommunal_eigen(b), "zeilen": z, "rat": rat(b, reg), "bm": (s.buergermeister.get(reg) or {}).get("name"), "datum": max((x["datum"] for x in e.values()), default=None), "termin": t[0] if t else None, "frage": frage(b, "Kommunalwahl", "KommunalArcade", "Stadtrat"), "arcade": arc}
@sicht("Stadtrat")
def stadtrat(b, p):
    s = b.s; fr = frage(b, "Stadtrat", "Kommunalwahl"); reg = p.get("region") or ((fr or {}).get("daten") or {}).get("stadt") or "Haifa"; x = rat(b, reg); bm = s.buergermeister.get(reg) or {}
    return {"rat": x, "regionen": list(s.raete), "bm": bm.get("name"), "bm_partei": bm.get("partei"), "stadt": reg in KM.STAEDTE, "koalition_sitze": sum(n for q, n in x["sitze"] if q in x["koalition"]), "frage": fr}
@sicht("KommunalListen")
def kommunal_listen(b, p):
    s = b.s; ich = ich_oder(b); pl = getattr(s, "kommunal_plan", None) or {}; z = []
    for r in s.raete:
        x = s.raete[r]; bm = s.buergermeister.get(r) or {}; ls = (pl[r][1] if r in pl else (getattr(s, "kommunal_listen", None) or {}).get(r)) or []; bu = next((l for l in ls if ich in l and len(l) > 1), None)
        lok = [q["name"] for q in PO.aktive(s, ich) if q.get("heimat") == r and not q.get("chef") and (not q.get("amt") or q.get("amt") == "Bürgermeister") and (q["bek"] <= 50 or bm.get("name") == q["name"])]
        z.append({"verlauf": [y for y in (getattr(s, "kommunal_verlauf", None) or {}).get((ich, r)) or [] if y["ergebnis"] != "angenommen"] if r in pl else [], "form": (getattr(s, "kommunal_form", None) or {}).get(r, {}).get(tuple(sorted(bu))) if bu else None, "stuetzt": (((getattr(s, "kommunal_bm", None) or {}).get(r) or {}).get("hilfe") or {}).get(ich) if r in pl else None, "region": r, "fest": r in pl, "stand": "buendnis" if bu else "antreten" if r not in pl or ich in pl[r][0] else "verzichten", "partner": [q for q in bu or [] if q != ich], "kandidat": bm.get("name") if bm.get("partei") == ich else lok[0] if lok else None, "leute": lok, "sitze": x.get(ich, 0), "groesse": sum(x.values()), "bm": bm.get("name"), "bm_partei": bm.get("partei")})
    t = next((x for x in termine(b) if x["ziel"] == "KommunalListen"), None)
    z.sort(key=lambda x: 0 if x["region"] in pl else 1)
    return {"ich": ich, "zeilen": z, "termin": t, "fest": bool(pl), "frage": frage(b, "KommunalListen")}
@sicht("KommunalStimmteilung")
def kommunal_stimmteilung(b, p):
    s = b.s; ich = ich_oder(b); ab = getattr(s, "kommunal_abk", None) or {}; z = []
    for r in s.raete:
        if not s.raete[r].get(ich): continue
        k = sorted(((q, min(bez(b, q, ich), bez(b, ich, q))) for q, n in s.raete[r].items() if n and q != ich and q in A.POS), key=lambda x: -x[1])
        for q, w in k[:2]:
            v = next((x for x in ab.get(r) or [] if ich in x[0] or ich in x[1]), None); z.append({"region": r, "partei": q, "bez": bez_farbe(w), "mein": bool(v and (q in v[0] or q in v[1]))})
    return {"ich": ich, "zeilen": z, "termin": next((x for x in termine(b) if x["ziel"] == "KommunalStimmteilung"), None), "frage": frage(b, "KommunalStimmteilung")}
