"""Ansichten Archiv, Editor und Rahmen"""
import json, os, re
from .ansichten import sicht, A, V, W, LD, FI, PO, KM, B, N, c, iso, stufen, pos, parteien_aktiv, umfrage_tabelle, liste_von, eigene_umfragen, sitze_aus, zerlege, katalog_fest, regionswahl, STUFE, BU
from .sicht_knesset import minister, regierung_nr, RESSORTS
from . import verbindung as VB
_C = json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "chronik_vor_2015.json"), encoding="utf-8"))
F2E = {v: k for k, v in N.PARTEI.items()}
C_ALT = {"Poalei HaAretz": "#C62828", "Brit HaPoalim": "#C62828", "Ichud Poalim": "#C62828", "Achvat Poalim": "#E06666", "Poalim Meuchadim": "#A8323E", "HaDror": "#1F4FA3", "Gush HaDror": "#1F4FA3", "Lechidut mit Yisrael Artzeinu": "#1F4FA3", "HaMerkaz HaTzioni": "#5B8DD6", "HaEzrach": "#5B8DD6",
         "Dat VeUma": "#2A6B3F", "Chazit HaEmuna": "#2A6B3F", "Poalei HaRuach": "#4E8C61", "Agudat HaTorah": "#3D3D3D", "Chazit HaTorah": "#3D3D3D", "Hal'a": "#14A3C7", "Tnuat HaMifne": "#F08A24", "Mifne": "#F08A24", "HaKidma": "#E0A100", "Brit Aduma": "#E05A47", "Brit Aduma Chadasha": "#E05A47"}
VORLAEUFER = {"Likud": ("HaDror", "Gush HaDror"), "Awoda": ("Poalei HaAretz", "Brit HaPoalim", "Ichud Poalim"), "Jüdisches Heim": ("Merkaz HaRuach", "Dat VeUma"), "UTJ": ("Agudat HaTorah",), "Meretz": ("Zchuyot",), "Hadash": ("Brit Aduma", "Brit Aduma Chadasha")}
_CE = json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "chronik_en.json"), encoding="utf-8"))
def ue(b, x): return _CE.get(x, x) if b is not None and b.spr == "en" and isinstance(x, str) else x   # 348 Bündnisse und Koalitionen vor 2015 auf Englisch
def alt(n, b=None): return {"text": ue(b, n), "farbe": N.FARBE[F2E[n]] if n in F2E else N.FARBE["Ra'am"] if n == "Ra'ad mit Taghyir" else C_ALT.get(n, "#8B95A8")}
MON = {m: i + 1 for i, m in enumerate("Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split())}
def d_alt(x):
    """'14. Mai 1948' oder 'Juli 2007' -> ISO, sonst wie es ist"""
    m = re.match(r"(?:(\d+)\. )?([A-ZÄ][a-zä]+) (\d{4})$", x or "")
    return f"{m[3]}-{MON[m[2]]:02d}" + (f"-{int(m[1]):02d}" if m[1] else "") if m and m[2] in MON else x
SCHL = lambda x: f"§{x}§" if x else ""   # freier Text der Chronik ist zugleich Schlüssel, übersetzt wird er in sprache/en.json
def bild_alt(n): return N.aussehen_aus(n, {"jahrgang": 1945, "frau": n.split()[0] in N.FRAU})

@sicht("Archiv")
def archiv(b, p):
    s = b.s; par = p.get("partei") or b.ich or "Likud"; f = N.PARTEI.get(par); z = [[y, SCHL(t)] for y, t in (_C["parteien"].get(f) or [])]
    for d, t in (getattr(s, "chroniken", None) or {}).get("Partei", {}).get(par, []): z.append([d, N.meldung((d, t), b.spr)])
    pat = re.compile(r"(?<![\w'])" + re.escape(par) + r"(?!\w)")
    for e in s.chronik:
        if pat.search(e[1]) and any(w in e[1] for w in ("wird Chef", "Knessetwahl", "Fusion", "Anschluss", "schließt", "gründet", "Gründung", "löst sich", "spaltet", "nimmt", "wird Klientel", "wird Programm", "wird Personen", "wird Protest", "aus der Regierung", "führt einen Flügel")):
            if not e[1].startswith("Knessetwahl"): z.append([e[0], N.meldung(e, b.spr)])   # 60 die Sitze stehen in einer eigenen Tabelle
    from .ansichten import vorsitz_mit_frueher
    vl = [list(x) for x in (getattr(s, "chefs_log", None) or {}).get(par, [])]; ruht = par in BU.RUHEND
    # 60 Sitze je Knesset, vor 2015 aus der Chronik, danach aus den gemerkten Wahlen
    kn = [[x["knesset"], d_alt(x["datum"]), k, ue(b, n) if n != f else None] for x in _C["wahlen"] for n, k in x["sitze"] if f and {f, *VORLAEUFER.get(par, ())} & set(n.split(" mit "))]
    for i, w in enumerate(regionswahl(b)):
        L = next((L for L, ps in w["listen"].items() if par in ps), par)
        if L in w["sitze"]: ge = w["listen"].get(L, [par]); kn.append([20 + i, w["datum"], round(w["sitze"][L]), {"p": [q for q in ge if q != par]} if len(ge) > 1 else None])
    ende = next((e for e in reversed(s.chronik) if any(e[1].startswith(par + w) for w in (" fusioniert mit", " schließt sich", " löst sich auf"))), None) if ruht else None
    if ende: kn = [x for x in kn if x[1] <= iso(ende[0])]
    extra = {"knessets": kn[::-1], "vorsitzende": vorsitz_mit_frueher(par, vl), "ruht": ruht, "ende": [iso(ende[0]), N.meldung(ende, b.spr)] if ende else None, "gegruendet": z[0][0] if z else None}
    ch = PO.chef(s, par); return {**extra, "partei": par, "wahl": list(dict.fromkeys(parteien_aktiv(s) + sorted(BU.RUHEND))), "zeilen": z[::-1], "chef": ch and ch["name"], "seit": iso((getattr(s, "partei_seit", None) or {}).get(par))}

def regierungen(b):
    s = b.s; neu = []; rs = [(d, k, x) for d, k, x in (getattr(s, "chroniken", None) or {}).get("Regierungen", [])]; ms = (b.partie.optionen or {}).get("mitschrift") or {}
    for i, (d, k, x) in enumerate(rs):
        nxt = rs[i + 1] if i + 1 < len(rs) else None; grund = "§im Amt§" if not nxt else "§Umbildung§" if nxt[1] == k else "§neue Mehrheit§"
        if nxt and any(d <= e[0] <= nxt[0] and e[1].startswith("Knessetwahl") and e[0] > d for e in s.chronik): grund = "§Neuwahl§"
        neu.append({"nr": str(34 + i) + ".", "mp": (ms.get("mp") or {}).get(d) or (V.CH.get(k) or {}).get("name"), "echt": True, "koalition": [{"p": f} for f in x], "von": d, "bis": nxt[0] if nxt else None, "ende": grund})
    a = [{"nr": x["nr"], "mp": x["ministerpraesident"], "echt": False, "bild": bild_alt(x["ministerpraesident"]), "koalition": ue(b, x["koalition"]), "von": d_alt(x["von"]), "bis": d_alt(x["bis"]) or None, "ende": SCHL(x["ende"])} for x in _C["regierungen"]]
    if neu: a[-1] = {**a[-1], "bis": neu[0]["von"]}
    return neu[::-1] + a[::-1]
@sicht("ArchivRegierungen")
def archiv_regierungen(b, p): return {"zeilen": regierungen(b), "nr": regierung_nr(b), "minister": [minister(b, "Amt des Ministerpräsidenten")] + [minister(b, r) for r in A.RESSORTS], "uebergang": b.uebergang}
AMT_SEIT = {"Jerusalem": "2008", "Tel Aviv-Jaffa": "1998", "Haifa": "2003", "Rischon LeZion": "2013", "Petach Tikwa": "2013", "Aschdod": "2008", "Netanja": "1998", "Be'er Scheva": "2008", "Bnei Brak": "2013", "Nazareth": "2014"}
@sicht("ArchivAemter")
def archiv_aemter(b, p):
    s = b.s; ms = (b.partie.optionen or {}).get("mitschrift") or {}; mp = [{"name": n, "bild": bild_alt(n), "partei": alt(q, b), "von": d_alt(v), "bis": d_alt(x) or None} for n, q, v, x in _C["ministerpraesidenten"]]
    for d, n, q in ms.get("mp_liste", []):
        if mp and (mp[-1].get("echt") == n or N.politiker(n) == mp[-1]["name"]): continue
        mp[-1]["bis"] = d; mp.append({"name": N.politiker(n), "echt": n, "partei": {"p": q}, "von": d, "bis": None})
    pr = [{"name": n, "bild": bild_alt(n), "von": d_alt(v), "bis": d_alt(x) or None, "ende": SCHL(e)} for n, v, x, e in _C["praesidenten"]]
    for d, t in (getattr(s, "chroniken", None) or {}).get("Ämter", []):
        if t.startswith("Staatspräsident "): pr[-1].update(bis=d, ende="§Ende der Amtszeit§"); n = t[16:]; pr.append({"name": N.politiker(n), "echt": n, "von": d, "bis": None, "ende": ""})
    seit = ms.get("bm_seit") or {}
    return {"mp": mp[::-1], "praesidenten": pr[::-1], "buergermeister": [{"region": r, "name": x["name"], "partei": x.get("partei"), "seit": seit.get(r, {}).get("seit") if seit.get(r, {}).get("name") == x["name"] else AMT_SEIT.get(r)} for r, x in s.buergermeister.items() if x]}
@sicht("ArchivWahlen")
def archiv_wahlen(b, p):
    s = b.s; ws = regionswahl(b); alte = [{"nr": x["knesset"], "datum": d_alt(x["datum"]), "beteiligung": x["beteiligung"], "sitze": [[alt(n, b), k] for n, k in x["sitze"]]} for x in _C["wahlen"]]
    neu = [{"nr": 20 + i, "datum": w["datum"], "beteiligung": w.get("beteiligung_gesamt"), "sitze": [[{"p": L}, round(n)] for L, n in sorted(w["sitze"].items(), key=lambda x: -x[1]) if n]} for i, w in enumerate(ws)]
    l = ws[-1] if ws else None; let = None
    if l: let = {"nr": 19 + len(ws), "datum": l["datum"], "zeilen": [{"liste": L, "anteil": round(100 * a * (1 - W.ANDERE_ANTEIL), 1), "sitze": round(l["sitze"].get(L, 0)), "diff": round(l["sitze"].get(L, 0) - l["vorher"][L]) if L in l["vorher"] else None, "ich": bool(b.ich and b.ich in (l["listen"].get(L) or [L]))} for L, a in sorted(l["anteile"].items(), key=lambda x: -x[1]) if a >= .003],
                 "gemeinsam": [[L, ps] for L, ps in l["listen"].items() if len(ps) > 1], "abkommen": l.get("abkommen", [])}
    return {"letzte": let, "alle": neu[::-1] + alte[::-1]}
@sicht("ArchivUmfragen")
def archiv_umfragen(b, p):
    s = b.s; art = p.get("art", "oeffentlich"); par = b.ich or V.HAUPT.get(max(b.sz, key=b.sz.get)); r = []
    if art == "oeffentlich": r = [(d, x) for d, x in s.umfragen]
    elif art == "eigene": r = [(iso(d), sitze_aus(x)) for d, a, x in eigene_umfragen(b, par) if a == "Wahlabsicht"]
    else: r = [(iso(d), {k: 100 * v for k, v in x["wahlabsicht"].items()}, zerlege(a)[2]) for d, a, x in eigene_umfragen(b, par) if zerlege(a)[2] and isinstance(x, dict)]
    sp = r[-6:]; ls = []; summe = {}
    for x in r[-60:]:
        for L, n in x[1].items(): summe[L] = max(summe.get(L, 0), n)
    ls = sorted([L for L, n in summe.items() if n >= 1], key=lambda L: -(r[-1][1].get(L, 0) if r else 0))[:14]; v = r[-60:]
    return {"art": art, "spalten": [[x[0], x[2] if len(x) > 2 else None] for x in sp], "zeilen": [{"liste": L, "w": [round(x[1][L]) if L in x[1] else None for x in sp], "ich": bool(b.ich and b.ich in b.listen.get(L, [L]))} for L in ls],
            "linien": [{"liste": L, "w": [round(float(x[1][L]), 1) if L in x[1] else None for x in v]} for L in ls] if art != "milieu" else []}

# ---------- Rahmen und Editor, auch ohne laufendes Spiel ----------
def fest(b, spr):
    """Katalog für Seiten ohne Spielstand, aus den Startdaten"""
    if b is not None: return {}
    pol = {q["name"]: {"name": N.politiker(q["name"]), "bild": N.aussehen_aus(q["name"], q), "partei": q.get("partei")} for q in START_POL}
    return {"katalog": {"parteien": {p: {"name": N.partei(p), "farbe": N.farbe(p), "logo": N.logo(p)} for p in N.PARTEI}, "politiker": pol, **katalog_fest(spr)}}
START_POL = json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "politiker_2015.json"), encoding="utf-8"))
START_P = ["Likud", "Awoda", "Hatnua", "Yesh Atid", "Kulanu", "Jüdisches Heim", "Tkuma", "Shas", "Yisrael Beiteinu", "UTJ", "Meretz", "Hadash", "Ra'am", "Balad", "Ta'al", "Otzma", "Yachad", "Zehut"]
def chefs(): return {q["partei"]: q["name"] for q in START_POL if "Chef" in str(q.get("posten"))}
spr = lambda b, p: b.spr if b is not None else p.get("_sprache", "de")
@sicht("Menue")
def menue(b, p): return {"spiel": b is not None, "sprache": spr(b, p), "speichern": VB.SPEICHERN_ECHT, **fest(b, spr(b, p))}
@sicht("Optionen")
def optionen(b, p): return {"spiel": b is not None, "optionen": (b.partie.optionen if b is not None else {}) and {k: v for k, v in b.partie.optionen.items() if k in ("ereignisse", "kommunal", "sprache", "tempo")}, "echt": VB.API_ECHT, **fest(b, spr(b, p))}
START_LISTEN = [[L, list(ps)] for L, ps in W._START_LISTEN.items() if len(ps) > 1]   # Stand beim Laden, bevor ein Spiel die Listen ändert
START_REGIERUNG = {"Likud", "Yisrael Beiteinu", "Jüdisches Heim", "Tkuma"}   # Übergangsregierung bis zur Wahl, 43 Sitze (Doc Startdaten Personen), wie reg_parteien im Kern
def start_lage(x):
    """Sitze der 19. Knesset, Seite, Ämter und Listenpartner einer Partei im Januar 2015"""
    n = FI.STICHTAG_2015.get(x, 0); am = [[r, q["name"]] for q in START_POL if q.get("partei") == x for r in (*A.RESSORTS, "Ministerpräsident", "Oppositionsführer") if (q.get("posten") or "").startswith(r)]
    return {"sitze": n, "seite": c("blau", "Regierung") if x in START_REGIERUNG else c("grau", "Opposition") if n else c("grau", "nicht in der Knesset"), "aemter": am, "liste": next(([y for y in ps if y != x] for _, ps in START_LISTEN if x in ps), []), "liste_name": next((L for L, ps in START_LISTEN if x in ps), None)}
@sicht("Spielstart")
def spielstart(b, p):
    ch = chefs(); D = A.D
    return {"parteien": [{"partei": x, "typ": D["TYP"].get(x, "Programm"), "chef": ch.get(x), "pos": {a: round(v) for a, v in D["POS"][x].items()}, "ziel": list(D["ZIEL"].get(x) or []), **start_lage(x)} for x in START_P], "echt": VB.API_ECHT, **fest(b, spr(b, p))}
@sicht("Gruendung", "Aussehen")
def gruendung(b, p):
    M_ = roh_waehler(); st = lambda x: 3 if x >= 30 else 2 if x >= 15 else 1   # Kern-, Neben- und Randachse wie auf dem Bildschirm Milieus
    return {"profil": {m: {a: [*(round(x) for x in M_["spannen"][m][a][:2]), st(M_["gewichte"][m].get(a, 0))] for a in "WRSFN"} for m in LD.MIL}, "milieus": LD.MIL, "chefziele": [[m, {a: [float(x) for x in M_["spannen"][m][a][:2]] for a, g in M_["gewichte"][m].items() if g >= 20}] for m in M_["spannen"]], "regionen": list(W.M.D["regionen"]), "rel": {m: {n: A.D["REL"][m][n] for n in LD.MIL if n in A.D["REL"][m]} for m in LD.MIL}, "echt": VB.API_ECHT, **fest(b, spr(b, p))}
@sicht("Speichern")
def speichern(b, p): return {"spiel": b is not None, "echt": VB.SPEICHERN_ECHT, "partei": b.ich if b is not None else None, "datum": iso(b.s.datum) if b is not None else None, **fest(b, spr(b, p))}
@sicht("Logos")
def logos(b, p): return {"parteien": START_P + ["Zionistische Union", "Vereinte Liste"], "ressorts": RESSORTS, **fest(b, spr(b, p))}

def szenario():
    """Startdaten für den Editor, aus den unveränderten Dateien (kern/editor.py ersetzt das, sobald es da ist)"""
    return A.D
@sicht("Editor", "EditorPolitiker", "EditorMilieus", "EditorGesetze", "EditorBeziehungen", "EditorSperrklausel")
def editor(b, p):
    D = szenario(); n = p.get("_name") or (b.name if b is not None else "Editor"); s_ = spr(b, p); ch = chefs(); aus = {"seite": n, "echt": VB.EDITOR is not None, **fest(b, s_)}
    if n == "Editor":
        x = p.get("partei") or "Yesh Atid"; q = next((q for q in START_POL if q["name"] == ch.get(x)), {}); wr = A.wunschressorts(x)[0] if x in A.POS and b is not None else []
        aus.update(parteien=START_P, partei=x, typ=D["TYP"].get(x), chef=ch.get(x), leute=[q["name"] for q in START_POL if q.get("partei") == x], heimat=q.get("heimat"), regionen=list(W.M.D["regionen"]), ziele=D["ZIEL"].get(x, []), milieus=LD.MIL, ressorts=A.RESSORTS, wunsch=list(wr), mitglieder=FI.MITGLIEDER0.get(x), pos={a: D["POS"][x][a] for a in "WRSFN"}, stufen={a: D["ST"][x][a] for a in "WRSFN"})
    elif n == "EditorPolitiker":
        x = p.get("politiker") or "Yair Lapid"; q = next(q for q in START_POL if q["name"] == x)
        aus.update(politiker=[[q["name"], q.get("partei")] for q in START_POL], gewaehlt=x, person={k: q.get(k) for k in ("name", "partei", "jahrgang", "milieu", "anteil", "typ", "heimat", "bek", "bel")}, pos=q["pos"], parteien=START_P, milieus=LD.MIL, regionen=list(W.M.D["regionen"]))
    elif n == "EditorMilieus":
        m = p.get("milieu") or LD.MIL[0]; M_ = roh_waehler(); aus.update(milieus=LD.MIL, milieu=m, achsen={a: [*M_["spannen"][m][a][:2], M_["gewichte"][m].get(a, 0)] for a in "WRSFN"}, anteile={k: round(100 * v, 1) for k, v in M_["anteile"][m].items()}, ki=[[g, D["KI_MIL"][g][1]] for g in D["KI_MIL"] if m in D["KI_MIL"][g][0]], alle_ki=list(D["KI_MIL"]))
    elif n == "EditorGesetze":
        r = p.get("ressort") or RESSORTS[0]; aus.update(ressort=r, ressorts=RESSORTS, zeilen=[{"gesetz": g, "art": B.art(g), "optionen": B.optionen(g, s_), "start": roh_gesetze()[g], "betrag": dict(zip(("x", "e"), B.START.get(g, (None, "alter")))) if B.art(g) == "betrag" else None} for g in A.G if A.G[g]["ressort"] == r])
    elif n == "EditorBeziehungen": aus.update(milieus=LD.MIL, rel={m: dict(D["REL"][m]) for m in LD.MIL}, parteien=START_P)
    else: o = B.optionen("Sperrklausel", "de"); aus.update(sperr_i=next((i for i, x in enumerate(o) if x.startswith("3,25")), 3), optionen=B.optionen("Sperrklausel", s_))
    return aus
_ROH = {}
def _datei(n): return json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", n), encoding="utf-8"))
def roh_gesetze():
    if "g" not in _ROH: g = _datei("gesetze.json"); _ROH["g"] = {k: next((x["start"] for x in v["achsen"].values()), 0) for k, v in g.items()}; _ROH["g"].update({k: 0 for k in A.G if k not in _ROH["g"]}); _ROH["g"].setdefault("Sperrklausel", 3)
    return _ROH["g"]
def roh_waehler():
    """Spannen, Gewichte und Anteile beim Start. Kopie beim Laden des Moduls, bevor ein Spiel sie bewegt"""
    return _ROH["w"]
import copy as _copy
_ROH["w"] = _copy.deepcopy({k: W.M.D[k] for k in ("spannen", "gewichte", "anteile")})
