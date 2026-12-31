"""Ansichten Land und Wähler, Knesset und Regierung"""
import datetime, sys
from kern import spieler as SP, parteien as _PA
from .ansichten import (sicht, A, V, W, LD, FI, PO, KO, KM, GZ, UM, TH, RL, RG, B, N, STUFE, ANTEIL, c, stufen, iso, fl, runde, pos, wuerfel, amt, sitze_fraktionen, liste_von, eigene_umfragen,
                        zerlege, parteien_aktiv, umfrage_tabelle, lage_farbe, lage_wert, wohnpreise, regionswahl, fragen, termine, katalog_fest)
L_, G_, O_, R_ = "gruen", "gelb", "orange", "rot"
def bedrohung(x): return stufen(x, (25, L_, "niedrig"), (60, O_, "mittel"), (None, R_, "hoch"))
def beziehung(x): return stufen(x, (25, R_, "schlecht"), (45, O_, "kühl"), (55, G_, "neutral"), (75, L_, "gut"), (None, L_, "sehr gut"))
ZUFR = {1: ("gruen", "zufrieden"), 2: ("gelb", "unzufrieden"), 3: ("rot", "blockiert"), 4: ("schwarz", "vor dem Austritt")}
from .ansichten import fraktion_teile
def zufriedenheit(b, f): return c(*ZUFR[KO.stufe(getattr(b.s, "zufrieden", {}).get(f, 60), V.CH[f]["typ"])])
def st_partner(b, f): return KO.stufe(getattr(b.s, "zufrieden", {}).get(f, 60), V.CH[f]["typ"])
def minister(b, r):
    """Wer das Ressort führt. Halter ist eine Fraktion, der Politiker trägt es als Amt"""
    h = b.halter.get(r); q = next((q for q in b.s.politiker if q.get("amt") == r and q["status"] == "aktiv"), None)
    if r == "Amt des Ministerpräsidenten":
        h = b.kopf; q = next((q for q in b.s.politiker if q.get("amt") == "Ministerpräsident" and q["status"] == "aktiv"), None) or (PO.chef(b.s, V.HAUPT[h]) if h in V.HAUPT else None)
    if q is None and r in A.RESSORTS:   # 121 ein Ressort ohne Minister führt der Regierungschef kommissarisch, zum Start 2015 die Bildung das Jüdische Heim
        f_ = "JH" if b.uebergang and r == "Bildung" and "JH" in V.HAUPT and not getattr(b.s, "wahlen_gezaehlt", 0) else h if h in V.HAUPT and h in b.koal else b.kopf
        ch_ = PO.chef(b.s, V.HAUPT[f_]) if f_ in V.HAUPT else None
        if ch_: return {"ressort": r, "name": ch_["name"], "partei": ch_.get("partei"), "kommissarisch": True}
    return {"ressort": r, "name": q["name"] if q else None, "partei": (q.get("partei") if q else None) or (V.HAUPT.get(h) if h else None)}
RESSORTS = ["Religionsangelegenheiten", "Bildung", "Verteidigung", "Gesundheit", "Inneres", "Finanzen", "Außen", "Bau, Verkehr und Infrastruktur", "Justiz", "Wirtschaft und Soziales", "Amt des Ministerpräsidenten"]
def regierung_nr(b): return 33 + max(1, len((getattr(b.s, "chroniken", None) or {}).get("Regierungen", []))) if not b.uebergang else 33

@sicht("Lage")
def lage(b, p):
    s = b.s; l = s.land; ms = (b.partie.optionen or {}).get("mitschrift") or {}; ab = p.get("seit", "alle"); v = ms.get("land", []); n = {"1": 52, "4": 208}.get(ab); v = v[-n:] if n else v
    r = lambda k: [x[1].get(k) for x in v][::max(1, len(v) // 60)] or [l[k]]
    bev = {m: sum(R["wb"] * R["anteile"][m] for R in W.M.D["regionen"].values()) for m in LD.MIL}; t = sum(bev.values())
    k = [("§Wachstum§", l["wachstum"], stufen(-l["wachstum"], (-3, L_, "hoch"), (-1, G_, "mittel"), (0, O_, "schwach"), (None, R_, "Rückgang")), "wachstum"), ("§Arbeitslosigkeit§", l["arbeitslos"], stufen(l["arbeitslos"], (6, L_, "niedrig"), (8, G_, "erhöht"), (None, R_, "hoch")), "arbeitslos"),
         ("§Inflation§", l["inflation"], stufen(l["inflation"], (0, G_, "sehr niedrig"), (3, L_, "normal"), (6, O_, "hoch"), (None, R_, "sehr hoch")), "inflation"), ("§Defizit im Haushalt§", l["defizit"], stufen(l["defizit"], (3, L_, "unter der Grenze"), (4, O_, "über der Grenze"), (None, R_, "weit über der Grenze")), "defizit"),
         ("§Staatsschulden§", l["schuld"], stufen(l["schuld"], (60, L_, "niedrig"), (75, G_, "mittel"), (None, R_, "hoch")), "schuld"), ("§Leitzins§", l["leitzins"], stufen(l["leitzins"], (2, L_, "niedrig"), (4.5, G_, "mittel"), (None, R_, "hoch")), "leitzins")]
    pr = lambda x: 1000 * x
    return {"seit": ab, "kennzahlen": [{"k": a, "wert": round(float(x), 1), "chip": f, "verlauf": [None if y is None else round(float(y), 2) for y in r(kk)]} for a, x, f, kk in k],
            "regionen": sorted(({"region": q, "preis": pr(x), "farbe": R_ if x >= 2400 else O_ if x >= 1900 else G_ if x >= 1350 else L_, "lage": lage_farbe(lage_wert(s, q))} for q, x in wohnpreise(s).items()), key=lambda x: -x["preis"]),
            "ausgaben": l["ausgaben"] * 1e9, "einnahmen": (l["ausgaben"] - l["defizit"] / 100 * l["bip"]) * 1e9, "rating": l["rating"], "sicherheit": [[e, bedrohung(LD.bedrohung(s, e))] for e in ("Iran", "Hisbollah", "Hamas", "Judäa und Samaria")],
            "bevoelkerung": sorted(([m, round(100 * x / t, 1)] for m, x in bev.items()), key=lambda x: -x[1]), "proteste": [k_[1] for k_ in getattr(s, "proteste", {}) if len(k_) > 1 and k_[1] in LD.MIL]}

def ki_zeile(b, g, m):
    """Kerninteresse mit Wunsch und Stand. Erfüllt heißt, der Stand liegt am gewollten Ende"""
    s = b.s; h = A.KI_MIL[g][1]; a = B.art(g)
    if a == "auswahl":
        n = len(B.optionen(g, b.spr)) - 1; i = B.stand(s, g)["i"]; ziel = n if h > 0 else 0; ok = i == ziel
        return {"gesetz": g, "wunsch": {"option": ziel}, "optionen": B.optionen(g, b.spr), "stand": {"i": i}, "chip": {"f": "gruen" if ok else "gelb" if abs(i - ziel) < n and n > 1 else "rot", "k": "§erfüllt§" if ok else None}}
    from kern import milieus as MI
    try: v = (getattr(s, "bezug", None) or {}).get((g, m, "prinz"), 1.0); j = LD.verhaeltnis(s, g)
    except Exception: v = j = 1.0
    f = stufen(-(j - v) * h, (-.05, "gruen", "gestiegen" if h > 0 else "gesenkt"), (.05, "gelb", "wie gewohnt"), (None, "rot", "gekürzt" if h > 0 else "erhöht"))
    return {"gesetz": g, "wunsch": {"mehr": B.steigt(g, h)}, "stand": B.stand(s, g), "chip": f}
@sicht("Milieus")
def milieus(b, p):
    s = b.s; m = p.get("milieu") or (A.ZIEL.get(b.ich) or [LD.MIL[0]])[0]; D = W.M.D; ges = sum(R["wb"] for R in D["regionen"].values()); gr = sum(R["wb"] * R["anteile"][m] for R in D["regionen"].values()); g = D["gewichte"][m]
    vh = [[n, *{2: (L_, "verbündet"), 1: (L_, "befreundet"), 0: (G_, "neutral"), -1: (O_, "verfeindet"), -2: (R_, "stark verfeindet")}[MMV(m, n)]] for n in LD.MIL if n != m]
    vh.sort(key=lambda x: [L_, G_, O_, R_].index(x[1])); u = det = None
    if b.ich or b.zuschauer:
        par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); e = next(((d, zerlege(a), x) for d, a, x in reversed(eigene_umfragen(b, par)) if zerlege(a)[2] == m and isinstance(x, dict) and zerlege(a)[0] != "Gesetz"), None)
        # Spannen, Achsen und Flügel zeigt nur eine eigene Umfrage im Detail, mit ihrem Datum (Doc Umfragen, 453)
        det = next(({"datum": iso(d), "region": zerlege(a)[1], **detail(b, x)} for d, a, x in reversed(eigene_umfragen(b, par)) if zerlege(a)[0] == "Detail" and zerlege(a)[2] == m and isinstance(x, dict) and "anteile" in x), None)
        if e:
            d, (st, r, *_), x = e; n = 1000 if (st == "Detail") == bool(r) else 2000 if st == "Detail" else 500
            u = {"datum": iso(d), "region": r, "detail": st == "Detail", "befragte": n, "fehler": round(274 * (.25 / n) ** .5), "beteiligung": round(100 * x["beteiligung"]), "parteien": sorted(([k, round(100 * v)] for k, v in x["wahlabsicht"].items() if v >= .02), key=lambda y: -y[1])[:7], "mehr": detail(b, x)}
    ms = [q for q in ("Likud", "Awoda", "Yesh Atid", "Kulanu", "Shas") if q in A.POS]; ps = sorted(parteien_aktiv(s), key=lambda q: -FI.partei_sitze(s).get(q, 0))[:6]; ps += [b.ich] if b.ich and b.ich not in ps else []
    ar, ge = s.armut[m], s.gewalt[m]; wp = sum(wohnpreise(s)[r] * R["wb"] * R["anteile"][m] for r, R in D["regionen"].items()) / max(1, gr)
    return {"milieu": m, "regionen": sorted(([r, round(100 * R["anteile"][m]), round(R["wb"] * R["anteile"][m], -3)] for r, R in D["regionen"].items() if R["anteile"][m] >= .005), key=lambda x: -x[2]), "groesse": round(100 * gr / ges), "detail": det, "parteien": [{"partei": q, "pos": pos(q)} for q in ps],
            "ki": [ki_zeile(b, x, m) for x in A.KI_MIL if m in A.KI_MIL[x][0]], "verhaeltnisse": [[n, c(f, k)] for n, f, k in vh],
            "wohnen": stufen(wp, (1350, L_, "niedrig"), (1700, G_, "mittel"), (None, O_, "hoch")), "armut": stufen(ar, (12, L_, "niedrig"), (25, G_, "mittel"), (None, R_, "hoch")), "gewalt": stufen(ge, (1.2, L_, "niedrig"), (2.5, G_, "mittel"), (None, R_, "hoch")),
            "umfrage": u, "preis": UM.PREIS[1000] * s.preis, "preis_detail": UM.PREIS[2000] * s.preis, "protest": any(m in k for k in getattr(s, "proteste", {}))}
def MMV(m, n):
    from kern import modell as MM
    return int(MM.VERHAELTNIS.get((m, n), 0))
def detail(b, x):
    """Nur was die Umfrage im Detail wirklich mitgeschrieben hat (Teil 1), sonst bleibt es verdeckt"""
    from .ansichten import umfrage_mehr; return umfrage_mehr(b, x)

@sicht("Parlament")
def parlament(b, p):
    s = b.s; vor = not s.sitze; d = getattr(s, "letzte_wahl", None); fr = sorted(b.sz.items(), key=lambda x: -x[1])
    z = [{"fraktion": f, "sitze": n, "mitglieder": V.MITGLIEDER.get(f, []), "seite": c("blau", "Regierung") if f in b.koal else c("gelb", "toleriert") if f in b.tol else c("grau", "Opposition"), "ich": f == b.f} for f, n in fr]
    if vor and sum(x["sitze"] for x in z) == 118: z.append({"fraktion": "Hal'a", "sitze": 2, "mitglieder": [], "seite": c("grau", "Opposition"), "ich": False})   # 120 tritt 2015 nicht mehr an
    # 91 von links nach rechts Araber, Zentrum, Peripherie, Russischsprachige, Traditionelle, Nationalreligiöse, Haredim, innerhalb
    # eines Blocks nach der Sicherheit. Darüber sitzt die Koalition geschlossen auf ihrer Seite
    block = ["Arabische Bürger", "Drusen", "Säkulares Zentrum", "Säkulare Peripherie", "Russischsprachige", "Traditionelle", "Nationalreligiöse", "Ultraorthodoxe"]
    def lr(x):
        p = V.HAUPT.get(x["fraktion"], x["fraktion"]); m = (A.ZIEL.get(p) or ["Säkulares Zentrum"])[0]
        return (block.index(m) if m in block else 2, A.POS.get(p, {"S": 0})["S"])
    def mittel(xs): return sum(A.POS.get(V.HAUPT.get(x["fraktion"], x["fraktion"]), {"S": 50})["S"] * x["sitze"] for x in xs) / max(1, sum(x["sitze"] for x in xs))
    reg = sorted((x for x in z if x["fraktion"] in b.koal), key=lr); opp = sorted((x for x in z if x["fraktion"] not in b.koal), key=lr)
    ord_ = opp + reg if reg and mittel(reg) >= mittel(opp) else reg + opp
    return {"nr": 19 if vor else 19 + getattr(s, "wahlen_gezaehlt", 1), "gewaehlt": "2013-01-22" if vor else (regionswahl(b)[-1]["datum"] if regionswahl(b) else iso(d)), "wahl": iso(s.termine.get("knesset")), "zeilen": z, "halbkreis": [[x["fraktion"], x["sitze"], x["fraktion"] in b.koal] for x in ord_], "regierung": sum(n for f, n in b.sz.items() if f in b.koal), "uebergang": b.uebergang, "praesident": s.praesident, "praes_bis": iso(s.praesident_bis)}

def rote_linien(b, g):
    """Koalitionspartner, für die ein Schritt weg vom Stand schwarz ist"""
    out = []
    for f in b.koal:
        if f == b.f: continue
        richtungen = []
        for d in (1, -1):
            try:
                if GZ.farbe(f, g, d, getattr(b.s, "erledigt", {}), st_partner(b, f))[0] == "schwarz" and A.ki_eigen(V.HAUPT[f], g): richtungen.append(d)
            except Exception: pass
        if richtungen: out.append([f, richtungen])
    return out
def gesetz_zeile(b, g, par, themen, prio, vorgemerkt):
    ki = [[m, B.art(g) == "auswahl" and None or A.KI_MIL[g][1] > 0] for m in A.KI_MIL[g][0]] if g in A.KI_MIL else []
    bed = None
    if g == "Haltung zum Atomabkommen" and not b.s.status.get("atomabkommen"): bed = "§erst nach dem Atomabkommen mit dem Iran§"
    if g in ("Wehrdienstdauer", "Wehrdienst für Ultraorthodoxe", "Zivildienst für arabische Bürger") and GZ.erledigt_ja(b.s, "Berufsarmee"): bed = "§entfällt mit der Berufsarmee§"
    # 208 gezeigt wird, was gewählt ist, auch wenn es erst ab der nächsten Woche gilt
    k = (par, g); neu = getattr(b.s, "haltung_neu", None) or {}; ziel = getattr(b.s, "haltung_ziel", None) or {}
    fest = neu[k] is not None if k in neu else k in ziel; h = B.wunschstufe(par, g) if par in A.POS else 0
    if k in neu: h = neu[k] if neu[k] is not None else (_PA.ziel_auto(par, g) if B.art(g) == "auswahl" else A.wunsch(par, g)[0])
    if B.art(g) == "ja_nein": h = int(h > 0)
    return {"gesetz": g, "art": B.art(g), "stand": B.stand(b.s, g, b.spr), "optionen": B.optionen(g, b.spr), "haltung": h, "fest": fest, "ab_woche": k in neu, "ki": ki, "thema": g in themen, "prio": g in prio, "rot": rote_linien(b, g) if b.koal else [], "aus": bed,
            "vorgemerkt": g == vorgemerkt, "veto": veto(b, g)}
def veto(b, g):
    """8 (1.1.2) Partner in der Koalition, für die ein Schritt bei diesem Gesetz schwarz ist"""
    out = []
    for q in b.koal:
        if q == b.f or b.uebergang or q not in V.HAUPT: continue
        try:
            if any(GZ.wert(q, g, d, getattr(b.s, "erledigt", {}))[1] for d in (-1, 1)): out.append(q)
        except Exception: pass
    return out
def runden(b):
    """Wer in den nächsten Runden dran ist, nach demselben Schlüssel wie koalition.wer_ist_dran"""
    s = b.s
    if b.uebergang or not b.koal or not getattr(s, "naechste_runde", None): return []
    r = dict(s.runden); sz = KO.sitze_f(s); out = []; d = s.naechste_runde
    kg = (s.regierung or {}).get("kgesetz")
    if kg and not getattr(s, "laufend", None):   # 79 zuerst das Koalitionsgesetz, es zählt nicht als eigener Zug (40)
        out.append({"fraktion": kg["fuer"], "datum": iso(d), "woche": d.isocalendar()[1], "kg": True}); d += datetime.timedelta(weeks=8)
    for i in range(3 - len(out)):
        f = max(b.koal, key=lambda f: sz[f] / (r.get(f, 0) + 1)); r[f] = r.get(f, 0) + 1; out.append({"fraktion": f, "datum": iso(d), "woche": d.isocalendar()[1]}); d += datetime.timedelta(weeks=8)
    return out
def dran_woche(b):
    """10 Die Woche, in der die eigene Fraktion wieder mit einem Gesetz an der Reihe ist"""
    s = b.s
    if b.uebergang or not b.koal or b.f not in b.koal or not getattr(s, "naechste_runde", None): return None
    r = dict(s.runden); sz = KO.sitze_f(s); d = s.naechste_runde
    if (s.regierung or {}).get("kgesetz") and not getattr(s, "laufend", None): d += datetime.timedelta(weeks=8)
    for i in range(60):
        f = max(b.koal, key=lambda f: sz[f] / (r.get(f, 0) + 1))
        if f == b.f: return d.isocalendar()[1]
        r[f] = r.get(f, 0) + 1; d += datetime.timedelta(weeks=8)

def vorgemerkt_zeile(b, vm):
    """9 Welches Gesetz vorgemerkt ist, in welche Richtung, und wessen rote Linie es trifft"""
    if not vm or not vm.get("gesetz"): return {"passen": True} if vm and vm.get("passen") else None
    g, d = vm["gesetz"], vm.get("richtung") or 0; opt = B.optionen(g, b.spr); i = B.stand(b.s, g, b.spr).get("i")
    return {"gesetz": g, "d": d, "ziel": opt[i + d] if B.art(g) != "betrag" and i is not None and 0 <= i + d < len(opt) else None,
            "warnung": [f for f, r in rote_linien(b, g) if d in r]}

@sicht("Politik", "PolitikOpp")
def politik(b, p):
    s = b.s; reg = b.f in b.koal and not b.uebergang if b.f else b.zuschauer
    if (b.name == "Politik") != bool(reg): return {"umleiten": "Politik" if reg else "PolitikOpp", "param": p}
    par = p.get("partei") or b.ich or V.HAUPT.get(b.kopf); r = p.get("ressort", RESSORTS[0]); th = {t[0] for t in getattr(s, "themen", [])}; pr = A.prioritaeten(par) if par in A.POS else []
    vm = (getattr(s, "vorgemerkt", None) or {}).get(b.ich) if isinstance(getattr(s, "vorgemerkt", None), dict) else None; t = s.termine.get("knesset")
    pause = bool(t and s.datum >= t - datetime.timedelta(weeks=PO.STICHTAG_WOCHEN))
    return {"partei": par, "eigen": par == b.ich, "ressort": r, "ressorts": RESSORTS, "wahl": parteien_aktiv(s), "kern": [a for a in "WRSFN" if A.w(par, a) == 3], "prio": pr, "rot": [g for g in A.G if A.ki_eigen(par, g)][:4], "runden": runden(b), "dran": dran_woche(b) if par == b.ich else None, "vormerk": vorgemerkt_zeile(b, vm) if par == b.ich else None, "opposition": not reg, "pause": pause,
            "kgesetz": {"gesetz": kg["gesetz"], "fuer": kg["fuer"], "frist": iso(kg["frist"])} if reg and (kg := (s.regierung or {}).get("kgesetz")) else None, "laufend": [{"fraktion": x[0], "gesetz": x[1], "datum": iso(x[3])} for x in (getattr(s, "laufend", None), getattr(s, "laufend_not", None)) if x and x[0] != -1 and len(x) > 3], "zeilen": [gesetz_zeile(b, g, par, th, pr, vm) for g in A.G if A.G[g]["ressort"] == r], "zustaendig": minister(b, r)["partei"], "halter_ich": b.halter.get(r) == b.f and bool(b.f)}

HF = {"grün": ("gruen", "dafür"), "orange": ("orange", "dafür, wird unzufriedener"), "rot": ("rot", "dagegen"), "schwarz": ("schwarz", "dagegen, droht mit Austritt")}
def grund_partei(q, g, d=0, st=0):
    """Warum die Fraktion so stimmt. Wer den heutigen Stand will, stimmt gegen jeden Schritt davon weg (455)"""
    p = V.HAUPT[q]
    if st < 0 and A.haltung(p, g) == 0 and GZ.will_stand(p, g, d): return "§will, dass es bleibt§"
    if A.ki_eigen(p, g): return "§Kerninteresse der Zielmilieus§"
    ax = A.G[g]["achsen"]
    if ax and max(A.w(p, a) for a in ax) == 3: return "§Kernachse§"
    return "§Priorität§" if g in A.prioritaeten(p) else ""
def schaetzung(b, g, d, einbringer):
    """Haltung jeder Fraktion, wie koalition.schaetzung, ohne zu rechnen, was der Spieler nicht wissen soll"""
    s = b.s; erl = getattr(s, "erledigt", {}); out = []; ja = nein = 0; hr = {x[0]: x for x in (getattr(s, "stimmverhalten", None) or [])}
    for q, n in sorted(b.sz.items(), key=lambda x: -x[1]):
        if q not in V.HAUPT: continue
        if q == einbringer: f, k, st, gr = "gruen", "dafür", 1, "§eigener Vorschlag§"
        elif q in b.koal:
            cc, _ = GZ.farbe(q, g, d, erl, st_partner(b, q)); f, k = HF[cc]; st = 1 if cc in ("grün", "orange") else -1; gr = grund_partei(q, g, d, st) if cc != "grün" or A.haltung(V.HAUPT[q], g) == d else ""
        else:
            x = KO.stimme_aussen(s, q, g, d) if b.koal else "enthaltung"; f, k, st = {"ja": ("gruen", "dafür", 1), "nein": ("rot", "dagegen", -1)}.get(x, ("grau", "enthält sich", 0)); r_ = GZ.stimmrichtung(V.HAUPT[q], g, d, erl)
            gr = "" if SP.fuehrt(q) else "§schlechtes Verhältnis zur Regierung§" if b.koal and (st < 0 and r_ != -d or not st and r_ == d and A.haltung(V.HAUPT[q], g) and V.BW.get((q, b.koal[0]), 0) < 0) else grund_partei(q, g, d, st) if st else ""
        ja += n * (st > 0); nein += n * (st < 0); out.append({"fraktion": q, "sitze": n, "chip": c(f, k), "grund": gr, "ich": q == b.f})
    return out, ja, nein
def blockade(b, g, d):
    """Zustimmung des zuständigen und des zweiten Ressorts"""
    out = []
    r = A.G[g]["ressort"]
    for x, zweit in ((r, False), (A.ZUSTIMMUNG.get(g), True)):
        if not x: continue
        h = b.halter.get(x) if x != "Amt des Ministerpräsidenten" else b.kopf; mi = minister(b, x)
        if h and h != b.f:
            cc, _ = GZ.farbe(h, g, d, getattr(b.s, "erledigt", {}), st_partner(b, h)); cc = c(*{"grün": ("gruen", "stimmt zu"), "orange": ("orange", "stimmt zu, wird unzufriedener")}.get(cc, ("rot", "blockiert")))
        else: cc = c("gruen", "eigenes Ressort") if h else c("grau", "unbesetzt")
        out.append({**mi, "chip": cc, "zweit": zweit, "blockiert": cc["f"] == "rot"})
    return out
LL = {"an": "§Arbeitnehmer§", "se": "§Selbstständige§", "al": "§Arbeitslose§", "re": "§Rentner§", "st": "§Studierende§", "el": "§Eltern§", "so": "§Soldaten und Reservisten§"}
def richtung(b, g, p):
    """Vorgeschlagene Richtung, aus der Auswahl, sonst aus der eigenen Haltung"""
    s = b.s; a = B.art(g); d = p.get("d")
    if d in (1, -1, "1", "-1"): d = int(d)
    else: d = (A.haltung(b.ich, g) if b.ich in A.POS else 0) or -1
    if a == "auswahl":
        i = B.stand(s, g)["i"]; n = len(B.optionen(g)); d = 1 if i == 0 else -1 if i == n - 1 else d
        return d, {"i": i + d}
    if a == "ja_nein": i = B.stand(s, g)["i"]; return (1, {"i": 1}) if not i else (-1, {"i": 0})
    return d, {"betrag": B.betrag(s, g, d)}
def sag(b, m, g, d, h=None, kern=False):
    """Stärke in Worten aus dem Bauchgefühl, bei Zielmilieus genauer. Eigener, immer gleicher Fehler je Monat, nie die echte Zahl"""
    h = TH.haltung_milieu(m, g) if h is None else h; genau = m in (A.ZIEL.get(b.ich) or []) if b.ich else False
    x = h * d * (1.0 if kern else .7) + wuerfel(g, m, b.s.datum.year, b.s.datum.month).gauss(0, .06 if genau else .14)
    return stufen(-x, (-.8, "gruen", "sehr stark dafür"), (-.45, "gruen", "stark dafür"), (-.15, "gruen", "dafür"), (.15, "gelb", "geteilt"), (.45, "orange", "dagegen"), (.8, "rot", "stark dagegen"), (None, "schwarz", "sehr stark dagegen"))
def ausland(b, g, d):
    """Einheiten, bei denen der Schritt eine rote Linie auslöst. Rechnet wie rotelinien.kosten am kurz geänderten und sofort zurückgelegten Stand"""
    ax = A.G[g]["achsen"]
    if not ax or any(e["start"] is None for e in ax.values()): return []
    def an():
        o = set()
        for k in RL.AUSLOESER:
            if k.startswith("Einsatz"): continue
            try:
                if RL.AUSLOESER[k][0](b.s): o.add(k)
            except Exception: pass
        return o
    vor = an(); alt = {a: dict(e) for a, e in ax.items()}; ik = dict(b.s.inkraft) if hasattr(b.s, "inkraft") else None
    try:
        for a, e in ax.items():
            if e["betrag"]: e.setdefault("start0", e["start"]); e["start"] = GZ.betrag_nach(g, a, e, d); e["n"] = e.get("n", 0) + d
            else: e["start"] = max(0, min(len(e["opts"]) - 1, e["start"] + d))
        nach = an()
    finally:
        for a, e in ax.items(): e.clear(); e.update(alt[a])
        if ik is not None: b.s.inkraft.clear(); b.s.inkraft.update(ik)
    out = {}
    for k in nach - vor:
        for e, w in RL.AUSLOESER[k][1].items():
            x = RL._staerke(b.s, w)
            if x: out[e] = max(out.get(e, 0), x, key=abs)
    feind = ("Hamas", "Hisbollah", "Iran", "Judäa und Samaria")
    return [[e, c(*(("rot", "Bedrohung steigt stark") if x >= 30 else ("orange", "Bedrohung steigt") if x > 0 else ("gruen", "Bedrohung sinkt")))] if e in feind else [e, c("rot" if x >= 30 else "orange", "stark verärgert" if x >= 30 else "verärgert") if x > 0 else c("gruen", "erfreut")] for e, x in out.items()]
def gesetz_kopf(b, p):
    g = p.get("gesetz") or "Öffentlicher Verkehr am Schabbat"; d, neu = richtung(b, g, p); a = B.art(g); st = B.stand(b.s, g); n = len(B.optionen(g))
    return g, d, {"gesetz": g, "d": d, "art": a, "optionen": B.optionen(g, b.spr), "stand": st, "neu": neu, "hoch": a == "betrag" or a == "auswahl" and st["i"] < n - 1, "runter": a == "betrag" or a == "auswahl" and st["i"] > 0, "ressort": A.G[g]["ressort"], "reg": b.f in b.koal and not b.uebergang if b.f else False}
@sicht("Gesetz")
def gesetz(b, p):
    s = b.s; g, d, aus = gesetz_kopf(b, p); ax = A.G[g]["achsen"]; erl = getattr(s, "erledigt", {})
    ki = [[m, sag(b, m, g, d, A.KI_MIL[g][1], True)] for m in A.KI_MIL[g][0]] if g in A.KI_MIL else []
    a0 = next(iter(ax), None); kern = [[m, sag(b, m, g, d)] for m in LD.MIL if a0 and any(W.M.D["gewichte"][m].get(a, 0) >= 30 for a in ax) and m not in [x[0] for x in ki]]
    ll = [[LL[k], c("gruen", "dafür") if r * d > 0 else c("rot", "dagegen")] for k, gs in LD.LL_GESETZE.items() for x, r in gs if x == g]
    hz, ja, nein = schaetzung(b, g, d, b.f if b.f in b.koal else None)
    zf = []
    for q in b.koal[1:] if not b.uebergang else []:
        if q == b.f: continue
        cc, v = GZ.farbe(q, g, d, erl, st_partner(b, q)); gewollt = A.haltung(V.HAUPT[q], g) == d
        zf.append([q, c(*{"grün": ("gruen", "steigt" if gewollt and b.f == q else "bleibt gleich"), "orange": ("orange", "sinkt"), "rot": ("rot", "sinkt stark"), "schwarz": ("schwarz", "tritt aus")}[cc])])
    return {**aus, "vormerken": bool(p.get("vor") and b.ich), "ki": ki, "achse": a0, "kern": kern, "lagen": ll, "partner": zf, "ausland": ausland(b, g, d), "fraktionen": hz, "ressorts": blockade(b, g, d) if not b.uebergang else [], "preis": UM.PREIS[1000] * s.preis, "mehrheit": KO.mehrheit_noetig(g, d) or (61 if g in A.GRUND61 else 0)}
def runde_hilfe(b, f, p):
    """80 Der eigene Bildschirm für die Runde in der Knesset, nur Gesetze, die man jetzt einbringen kann, mit Aussicht"""
    from kern.aktionen import knesset as KN
    s = b.s; ich = f["partei"]; vm = f["daten"].get("vorgemerkt") or {}; th = {t[0] for t in getattr(s, "themen", [])}; prio = A.prioritaeten(ich) if ich in A.POS else []; z = []
    for g in A.G:
        for d in (-1, 1):
            grund, farbe, folgen = KN._vorlage(s, ich, g, d)
            mein = vm.get("gesetz") == g and vm.get("richtung") == d
            if grund and not mein: continue   # das Vorgemerkte bleibt sichtbar, mit dem Hindernis
            art = "vorgemerkt" if vm.get("gesetz") == g and vm.get("richtung") == d else "thema" if g in th else "prio" if g in prio and A.haltung(ich, g) == d else None
            _, _, k = gesetz_kopf(b, {"gesetz": g, "d": d})
            z.append({"gesetz": g, "d": d, "wichtig": art, "hindernis": grund, "ressort": A.G[g]["ressort"], "stand": k["stand"], "neu": k["neu"], "optionen": k["optionen"], "ja": folgen["ja"], "nein": folgen["nein"], "will": A.haltung(ich, g) == d if ich in A.POS else False})
    r = {"vorgemerkt": 0, "thema": 1, "prio": 2, None: 3}; z.sort(key=lambda x: (r[x["wichtig"]], not x["will"], -((x["ja"] or 0) - (x["nein"] or 0))))
    w = next((x for x in z if x["gesetz"] == p.get("g") and x["d"] == p.get("gd")), z[0] if z else None)
    info = None
    if w:
        info = gesetz(b, {"gesetz": w["gesetz"], "d": w["d"]}); info["kosten"] = round(LD.kosten_schritt(s, w["gesetz"], w["d"]), 1)
        info["fr"] = [[m, c("gruen", "dafür") if TH.haltung_milieu(m, w["gesetz"]) == w["d"] else c("rot", "dagegen")] for m in LD.MIL if TH.haltung_milieu(m, w["gesetz"]) and TH.gewicht_milieu(m, w["gesetz"]) >= .05]
    return {"zeilen": z, "gewaehlt": w, "info": info}
@sicht("Abstimmung")
def abstimmung(b, p):
    g, d, aus = gesetz_kopf(b, p); e = b.f if b.f in b.koal else b.halter.get(A.G[g]["ressort"]) or b.kopf; hz, ja, nein = schaetzung(b, g, d, e); bl = blockade(b, g, d) if not b.uebergang else []
    fr = [[m, c("gruen", "freut sich über {p}")] for m in LD.MIL if TH.gewicht_milieu(m, g) >= .1 and TH.haltung_milieu(m, g) == -d]   # 164 es freuen sich die, die das Gesetz nicht wollen
    return {**aus, "fraktionen": hz, "ja": ja, "nein": nein, "ressorts": bl, "blockiert": [x for x in bl if x["blockiert"]], "oeffentlich": fr, "ich": b.ich, "laeuft": any(x and x[1] == g and x[0] != b.f for x in (getattr(b.s, "laufend", None), getattr(b.s, "laufend_not", None))),
            "stimme": (getattr(b.s, "stimmen", None) or {}).get((b.ich, g, d)), "runde": any(f.get("art") == "runde" for f in fragen(b)), "mehrheit": KO.mehrheit_noetig(g, d) or (61 if g in A.GRUND61 else 0)}

def _regierungsparteien(b):
    """150, 198 jede Partei der Regierung für sich, auch die in der eigenen Fraktion und die des Ministerpräsidenten"""
    from kern import regierung as RG
    if b.uebergang: return []
    out = []; koal = tuple(b.koal); T = tuple(b.tol); halter = {r: h for r, h in b.halter.items() if h}
    for f in koal:
        ps = V.MITGLIEDER.get(f) or [V.HAUPT.get(f)]; sz = {p: n for p, n in (fraktion_teile(b, f) or [])}
        for p in ps:
            if p == V.HAUPT.get(f): k = None if p == b.ich or f == b.kopf else zufriedenheit(b, f)
            elif p == b.ich or p not in V.D["CHEFS"]: k = None
            else:
                with RG.mit_regeln(): x = V._mitglied_wert(f, p, koal[0], koal, T, halter, None)
                k = c("gruen", "bleibt gern") if x >= 0 else c("orange", "ist unzufrieden") if x >= -15 else c("rot", "will raus")
            out.append({"partei": p, "sitze": sz.get(p, b.sz.get(f, 0) if len(ps) == 1 else 0), "chip": k, "ich": p == b.ich, "mp": p == V.HAUPT.get(b.kopf), "eigene": f == b.f and p != b.ich and b.ich is not None})
    return out
def _es_bleiben(b):
    """151 Parteien der eigenen Fraktion, die bei einem Austritt in der Regierung blieben"""
    from kern import koalition as KO
    return KO.wer_bleibt(b.s, b.f, fragen=False) if not b.uebergang and b.f in b.koal[1:] else []
@sicht("Kabinett", "KabinettOpp", "KabinettPartner", "KabinettRotation")
def kabinett(b, p):
    s = b.s; rot = getattr(s, "rotation", None) if not b.uebergang else None
    soll = "KabinettRotation" if rot else "KabinettPartner" if b.rolle == "partner" and not b.uebergang else "KabinettOpp" if b.f and b.rolle in ("opposition", "tolerierer") else "Kabinett"
    if b.name != soll: return {"umleiten": soll}
    ms = [minister(b, "Amt des Ministerpräsidenten")] + [minister(b, r) for r in sorted(A.RESSORTS, key=lambda r: -A.GEWICHT.get(r, 0))]; ges = sum(b.sz.get(f, 0) for f in b.koal)
    pa = [{"fraktion": f, "chip": zufriedenheit(b, f), "stufe": st_partner(b, f), "entlassbar": LD.streit_zahl(b.s, b.koal[0], f, "veto") >= 2, "ohne": ges - b.sz.get(f, 0), "ich": f == b.f} for f in b.koal[1:]] if not b.uebergang else []
    aus = {"rolle": b.rolle, "minister": ms, "uebergang": b.uebergang, "nr": regierung_nr(b), "seit": iso(s.regierung.get("ab")) if not b.uebergang else None, "sitze": ges, "parteien": _regierungsparteien(b), "partner": pa, "tolerierer": list(b.tol), "ich": b.ich, "kopf": b.kopf, "es_bleiben": _es_bleiben(b), "eigene_ressorts": [r for r, h in b.halter.items() if h == b.f] if b.f else []}
    if rot:
        w = rot.get("wechsel"); gt = rot.get("getauscht"); a, z = rot["erster"], rot["zweiter"]; ab = getattr(s, "regierung_seit", s.datum); feste = w and w.year < 9000
        ms.insert(1, {"ressort": None, "k": "§Wechsel-Ministerpräsident§", "name": (V.CH.get(z) or {}).get("name"), "partei": V.HAUPT.get(z), "ich": z == b.f})
        aus["rotation"] = {"jetzt": (V.CH.get(a) or {}).get("name"), "danach": (V.CH.get(z) or {}).get("name"), "datum": iso(w) if feste else None, "wochen": max(0, (w - s.datum).days // 7) if feste else None, "anteil": round(100 * (s.datum - ab).days / max(1, (w - ab).days)) if feste else 100, "getauscht": bool(gt), "veto": b.f == z}
    ms += [{"ressort": None, "k": "§Minister ohne Geschäftsbereich§", "name": q["name"], "partei": q["partei"], "ich": q["partei"] == b.ich} for q in s.politiker if q.get("amt") == "Minister" and q.get("status") == "aktiv"]   # 105
    aus["praesident"] = b.s.praesident; aus["praes_bis"] = iso(b.s.praesident_bis)
    return aus

@sicht("Ressorts")
def ressorts(b, p):
    s = b.s; r = p.get("ressort", "Außen")
    if r == "Verteidigung": return {"umleiten": "Verteidigung"}
    j = s.datum.year; w = j + (-j) % 4; ende = next(y for y in range(j, j + 5) if y % 4 == 1 and datetime.date(y, 1, 20) > s.datum)
    aus = {"ressort": r, "ressorts": RESSORTS, "minister": minister(b, r), "zeilen": [{"gesetz": g, "stand": B.stand(s, g, b.spr), "optionen": B.optionen(g, b.spr)} for g in A.G if A.G[g]["ressort"] == r and not (g == "Haltung zum Atomabkommen" and not s.status.get("atomabkommen"))]}
    if r == "Außen": aus.update(beziehungen=[[e, beziehung(LD.beziehung(s, e))] for e in ("USA", "EU", "Russland", "Golfstaaten", "Ägypten und Jordanien")], pa=c("rot", "ruht") if s.kipp.get("pa_aus") else stufen(LD.beziehung(s, "Autonomiebehörde"), (25, R_, "kaum noch"), (50, O_, "eingeschränkt"), (None, L_, "gut")),
                                usa={"partei": s.status["washington"], "ende": f"{ende}-01", "wahl": f"{ende - 1}-11"})
    k = {"Finanzen": [("§Defizit im Haushalt§", s.land["defizit"]), ("§Staatsschulden§", s.land["schuld"]), ("§Inflation§", s.land["inflation"])], "Wirtschaft und Soziales": [("§Arbeitslosigkeit§", s.land["arbeitslos"]), ("§Wachstum§", s.land["wachstum"])]}.get(r)
    if k: aus["kennzahlen"] = [[a, round(float(x), 1)] for a, x in k]
    return aus
@sicht("Verteidigung", "VerteidigungOpp")
def verteidigung(b, p):
    s = b.s; ent = bool(b.f) and not b.uebergang and (b.halter.get("Verteidigung") == b.f or b.rolle == "kopf") or b.zuschauer; soll = "Verteidigung" if ent else "VerteidigungOpp"
    if b.name != soll: return {"umleiten": soll}
    E = s.einsatz; al = [a for a in getattr(s, "anlaesse", []) if (s.datum - a[0]).days <= 21]; mild = LD.beziehung(s, "USA") > 70 and s.status["washington"] == "Republikaner"
    wellen = []   # 33 was nach den Anschlägen der letzten acht Wochen geschah
    for ziel_ in ("Judäa und Samaria", "Hamas", "Hisbollah", "Iran"):
        w_ = [x for x in getattr(s, "anlaesse", []) if x[1] == ziel_ and (s.datum - x[0]).days <= 56]
        if not w_: continue
        an_ = (getattr(s, "antworten", None) or {}).get(ziel_)
        if LD.gegen(s, ziel_): was = "§Einsatz läuft§"
        elif an_ and (s.datum - an_[0]).days <= 56: was = "§Zurückhaltung§" if an_[1] == "Zurückhaltung" else "§Einsatz beendet§"
        elif any((s.datum - x[0]).days <= 14 for x in w_): was = "§noch offen§"   # 158 entschieden wird je Woche nur einmal
        else: was = "§keine Antwort, zu klein§"
        wellen.append([ziel_, iso(max(x[0] for x in w_)), was])
    return {"wellen": wellen, "entscheidet": ent, "dauerbefehl": bool((getattr(s, "dauerbefehle", None) or {}).get(b.ich)) if b.ich and b.halter.get("Verteidigung") == b.f and not b.uebergang else None, "minister": minister(b, "Verteidigung"), "ressorts": RESSORTS, "bedrohungen": [[e, bedrohung(LD.bedrohung(s, e))] for e in ("Iran", "Hisbollah", "Hamas", "Judäa und Samaria")], "usa": bool(mild), "verdeckt": s.land["aufklaerung"] > 60, "syrien": s.status.get("syrien"),
            "einsaetze": [{"ziel": e["ziel"], "umfang": e["umfang"], "wochen": e.get("wochen", 0), "bedrohung": c("gruen", "sinkt") if e.get("zerstoert", 0) > 1 else c("gelb", "bleibt gleich"), "aegypten": beziehung(LD.beziehung(s, "Ägypten und Jordanien"))} for e in LD.einsaetze(s)],
            "geheim": [[iso(d_), t_.rsplit(" gegen ", 1)[-1].replace(" fliegt auf", "").replace("das Atomprogramm des Irans", "Iran"), "fliegt auf" in t_] for d_, t_ in [(x[0], x[1]) for x in s.chronik[-900:]] if t_.startswith("Verdeckter Einsatz gegen") and (s.datum - (d_ if hasattr(d_, "year") else datetime.date.fromisoformat(str(d_)[:10]))).days <= 120],
            "anlass": {**(al[-1][4] if len(al[-1]) > 4 else {}), "offen": (s.datum - al[-1][0]).days <= 28 and not LD.gegen(s, al[-1][1]), "ort": al[-1][1], "datum": iso(al[-1][0]), "schwere": stufen(al[-1][2], (25.001, G_, "leicht"), (45.001, O_, "mittel"), (None, R_, "schwer"))} if al else None,
            "zeilen": [{"gesetz": g, "stand": B.stand(s, g, b.spr), "optionen": B.optionen(g, b.spr)} for g in A.G if A.G[g]["ressort"] == "Verteidigung"], "armee": stufen(-s.armee, (-65, L_, "gut"), (-50, G_, "mittel"), (None, R_, "schlecht"))}

def stimmen_aufloesung(b):
    """Wer für eine Auflösung wäre, aus dem Anreiz der letzten Prüfung (alle 4 Wochen, Doc Neuwahlanreiz)"""
    a = getattr(b.s, "anreiz", None) or {}; return [f for f, n in b.sz.items() if a.get(f, 0) > 10]
def bestaetigung_zeilen(b):
    s = b.s; will = set(stimmen_aufloesung(b)); z = []; ja = nein = 0
    for f, n in sorted(b.sz.items(), key=lambda x: -x[1]):
        if f in b.koal: k = 1 if f == b.kopf or st_partner(b, f) < 3 and f not in will else -1
        elif f in b.tol: k = -1 if f in (s.regierung.get("tol_bruch") or ()) or f in will else 0
        else: k = -1
        ja += n * (k > 0); nein += n * (k < 0); z.append({"fraktion": f, "sitze": n, "chip": c(*{1: ("gruen", "dafür"), 0: ("grau", "enthält sich"), -1: ("rot", "dagegen")}[k]), "ich": f == b.f})
    return z, ja, nein
@sicht("Neuwahl", "NeuwahlOpp")
def neuwahl(b, p):
    s = b.s; opp = [f for f in b.sz if f not in b.koal and f not in b.tol]; of = max(opp, key=lambda f: b.sz[f]) if opp else None; bin_of = bool(b.f) and b.f == of and not b.uebergang; soll = "NeuwahlOpp" if bin_of else "Neuwahl"
    if b.name != soll: return {"umleiten": soll}
    fs = stimmen_aufloesung(b); ja = sum(b.sz[f] for f in fs); ges = sum(b.sz.get(f, 0) for f in b.koal); fest = sum(b.sz.get(f, 0) for f in b.koal if f == b.kopf or st_partner(b, f) < 3) if not b.uebergang else ges
    z, bj, bn = bestaetigung_zeilen(b) if not b.uebergang else ([], 0, 0); of_ch = V.CH.get(of) if of else None; bl = [f for f in b.koal[1:] if not b.uebergang and st_partner(b, f) >= 3]
    alt = []
    if of:
        for f, n in sorted(b.sz.items(), key=lambda x: -x[1]):
            if f == of or f == b.kopf: continue
            w = V.BW.get((f, of), 0); alt.append({"fraktion": f, "sitze": n, "an": w >= 0, "chip": stufen(-w, (-20, "gruen", "ja"), (30, "orange", "umstritten"), (None, "rot", "nein"))})
    pau = getattr(s, "misstrauen_pause", None); mis = ges < 61 or bool(bl)
    return {"sitze": ges, "uebergang": b.uebergang, "blockiert": bl, "aufloesung": {"stimmen": ja}, "mehrheit": c("rot", "fehlt") if ges < 61 else c("orange", "wackelt") if fest < 61 else c("gruen", "steht"), "wackelt": fest < 61, "rolle": b.rolle, "oppfuehrer": of_ch and of_ch.get("name"), "opp_partei": of, "alternative": alt, "alt_sitze": b.sz.get(of, 0) if of else 0,
            "misstrauen_offen": mis, "pause": iso(pau) if pau and pau > s.datum else None, "bestaetigung": {"datum": iso(getattr(s, "bestaetigung", None)), "ja": bj, "nein": bn} if not b.uebergang else None, "leute": {f: [q["name"] for q in PO.aktive(s) if q.get("fraktion") == f][:6] for f in b.sz}}
@sicht("Bestaetigung")
def bestaetigung(b, p):
    if b.uebergang: return {"leer": True}
    z, ja, nein = bestaetigung_zeilen(b); fr = next((f for f in fragen(b) if f.get("bildschirm") == "Bestaetigung"), None)
    return {"datum": iso(b.s.bestaetigung), "wochen": max(0, (b.s.bestaetigung - b.s.datum).days // 7), "zeilen": z, "ja": ja, "nein": nein, "ich": b.ich, "frage": fr}
