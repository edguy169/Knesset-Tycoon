"""Anzeige. 1. Jeder Aufruf von melde im Rechenkern hat eine Regel in kern/anzeige.py, auch jede Seite einer Fallunterscheidung. 2. In
einem Spiel über 260 Wochen enthält keine angezeigte Meldung, in keiner Sprache, einen echten Namen aus den Startdaten, ein internes
Kürzel oder ein deutsches Wort im englischen Text. 3. Gesetze, Möglichkeiten, Ressorts, Regionen und Milieus sind vollständig übersetzt.
4. Neue Politiker und Parteien haben eigene Namen, die nach dem Laden gleich bleiben.
python3 tests/test_anzeige_meldungen.py [Startwert] [Wochen]     etwa 1 Minute"""
import sys, os, ast, glob, itertools, json, random, re, tempfile, warnings
warnings.filterwarnings("ignore"); HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HIER)
from kern import spiel, anzeige as AZ, statistik as ST, speichern as SP
k = int(sys.argv[1]) if len(sys.argv) > 1 else 1; WOCHEN = int(sys.argv[2]) if len(sys.argv) > 2 else 260
s = spiel.neues_spiel(k); A = sys.modules["abgeleitet"]; V = sys.modules["vtest"]

# ---- 1. alle Aufrufe
WERTE = ["Likud", "Benjamin Netanyahu", "Zivilehe", "Traditionelle", "Haifa", "2019-11-05", "61", "3.5", "Hamas", "begrenzt", "wohnen", "PR", "dafür", "Finanzen", "nein", "Großstädte", "Republikaner",
         "Armee", "Klientel", "Chefwechsel", "Verurteilung", "abgelehnt", "Kabinett", "Hetze zum Rassismus", "Annexion", "AA", "Loyalist", "pragmatisch", "Ministerpräsident", "Likud 30, Shas 7", "Likud und Shas", "Meir Mazuz",
         "Friedensplan der USA", "Weltwirtschaft Boom", "1", "Zivilehe (Kabinett)", "Verteidigung, Finanzen", "Kommunalwahl Haifa: Likud 8, Shas 3", "eine Regierung", "die Politik der Regierung", "Partei Muster", "1 %", "Plakate"]
def formen(n, src):
    """Alle Fassungen eines Ausdrucks als Listen aus festem Text (str) und Platzhaltern (None, für Zahlen 0)."""
    if isinstance(n, ast.Constant): return [[str(n.value)]]
    if isinstance(n, ast.JoinedStr): return [sum(x, []) for x in itertools.product(*[formen(v, src) for v in n.values])]
    if isinstance(n, ast.FormattedValue) and (n.format_spec is not None or ast.unparse(n.value) == "st_"): return [[0]]   # Zahl
    if isinstance(n, ast.FormattedValue): return formen(n.value, src) if isinstance(n.value, (ast.IfExp, ast.Constant)) else [[None]]
    if isinstance(n, ast.IfExp): return formen(n.body, src) + formen(n.orelse, src)
    if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add): return [a + b for a in formen(n.left, src) for b in formen(n.right, src)]
    return [[None]]
fehlt = []; anzahl = 0; rnd = random.Random(1)
for f in sorted(glob.glob(os.path.join(HIER, "kern", "*.py")) + glob.glob(os.path.join(HIER, "kern", "aktionen", "*.py"))):
    if os.path.basename(f) in ("anzeige.py", "speichern.py", "statistik.py", "editor.py", "zustand.py"): continue
    src = open(f, encoding="utf-8").read()
    for n in ast.walk(ast.parse(src)):
        if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "melde"): continue
        for form in formen(n.args[0], src):
            anzahl += 1; frei = [i for i, x in enumerate(form) if x is None]
            form = [x if x != 0 else "3" for x in form]; frei = [i for i, x in enumerate(form) if x is None]
            if form == ["Regierung ", None, ""]: continue   # kommt nicht vor, mit Koalition steht immer der Versuch dabei
            if form == [None]: continue   # der Text kommt aus einer Variablen, geprüft über das Spiel und die Liste unten
            ok = False
            for v in range(1 if not frei else 40000 if len(frei) > 2 else len(WERTE) ** len(frei)):
                if len(frei) <= 2: w = [WERTE[(v // len(WERTE) ** j) % len(WERTE)] for j in range(len(frei))]
                else: w = [rnd.choice(WERTE) for _ in frei]
                x = list(form)
                for i, y in zip(frei, w): x[i] = y
                t = "".join(x)
                if any(m for m in AZ._regel(t)) and AZ.uebersetzen(("2019-11-05", t)) and AZ.uebersetzen(("2019-11-05", t), "en"): ok = True; break
            if not ok: fehlt.append((os.path.basename(f), n.lineno, "".join("…" if x is None else x for x in form)))
for t in ("USA erkennen Jerusalem als Hauptstadt an", "US-Botschaft zieht nach Jerusalem", "Gerichtshof in Den Haag ordnet Maßnahmen an", "Spanien, Irland und Norwegen erkennen Palästina an", "Gutachten des Gerichtshofs zur Besatzung",
          "Haftbefehle des Strafgerichtshofs", "Frankreich, Großbritannien, Kanada und Australien erkennen Palästina an", "Weltwirtschaft Talfahrt", "Weltwirtschaft Aufwind", "Weltwirtschaft Krise", "Weltwirtschaft Boom"):
    if not AZ.uebersetzen(("2019-11-05", t)): fehlt.append(("", 0, t))
assert not fehlt, "ohne Regel in kern/anzeige.py:\n" + "\n".join(map(str, fehlt))
for k_, d in AZ.WORTE.items():
    if k_ == "linie":
        from kern import rotelinien; assert set(d) >= set(rotelinien.AUSLOESER), set(rotelinien.AUSLOESER) - set(d)

# ---- 3. Vollständigkeit der Übersetzungen
for g in A.G:
    d = AZ.N["gesetze"].get(g); assert d and d["de"] and d["en"], g
    e = next(iter(A.G[g]["achsen"].values()), None)
    if e and not e["betrag"]:
        assert len(d["optionen"]) == len(e["opts"]), g
        for i, o in enumerate(e["opts"]): assert AZ.option(g, i) == AZ.option(g, o[0]) and AZ.option(g, i, "en")
for r in list(s.raete) + list(sys.modules["kern.waehler"].M.D["regionen"]): assert r in AZ.N["regionen"], r
assert set(A.RESSORTS) <= set(AZ.N["ressorts"]) and set(A.MIL) == set(AZ.N["milieus"])

# ---- 2. ein Spiel
def kuerzel():
    """Alles, was der Spieler nie lesen darf."""
    x = {p["name"] for p in json.load(open(os.path.join(HIER, "daten", "politiker_2015.json"), encoding="utf-8"))} | {p[1] for p in json.load(open(os.path.join(HIER, "daten", "personen2015.json"), encoding="utf-8"))}
    x |= set(AZ.PERSONEN) | set(AZ.PARTEIEN) | set(AZ.LISTEN) | set(AZ.FRAKTIONEN) | set(AZ.N["rabbiner"])
    x |= {n.split()[-1] for n in x if " " in n and n in AZ.PERSONEN} | {"Soleimani", "Assad", "Trump", "Biden", "Obama"}   # auch der Nachname allein
    x -= {b for v in AZ.PERSONEN.values() for b in [v, *v.split()]} | {b for p in AZ.N["personennamen"].values() for b in [*p["nach"], *p.get("vor", [])]} | {b.split()[-1] for b in AZ.N["pruefliste"]} & {b for p in AZ.N["personennamen"].values() for b in p["nach"]}
    # Wörter, die auch in erfundenen Partei- und Listennamen vorkommen (Shalom Bayit), und „Zur“ am Satzanfang
    x -= {w for n in sys.modules["re"].findall(r"[\w'-]+", json.dumps([AZ.N["parteinamen"], AZ.N["listennamen"], ST._vor()["namen_parteien"]], ensure_ascii=False)) for w in [n] if n not in AZ.PARTEIEN} | {"Zur"}
    return x
verboten = re.compile(r"(?<![\w'-])(" + "|".join(sorted(map(re.escape, kuerzel()), key=len, reverse=True)) + r")(?![\w'-])")
technisch = re.compile(r"Neu [A-ZÄÖÜ]\w+ \d{4}|Quereinsteiger \w+ \w* ?\d{4}|Bedarf |Nachwuchs \w+ \d|Partei [A-ZÄÖÜ\d]|Bürgermeister \w+ \w+ \d{4}|Neue Partei|Neues Gesicht|\+|None|[{}\[\]]|\(Ü\)|Groll|Stufe \d|Druck \d|Ärger \d|Spannung \d|\(S\)|_")
deutsch = re.compile(r"\b(der|die|das|und|mit|von|Sitze|wird|nicht|eine?|Regierung|Knessetwahl)\b")
def pruefe(text, sprache, quelle):   # A+ in „Bonität A+“ ist eine echte Stufe (kern/land.RATING), kein Kürzel
    a = verboten.search(text); b = technisch.search(re.sub(r"\b(A|BB|BBB)\+(?=,)", r"\1", text)); c = deutsch.search(text) if sprache == "en" else None
    assert not a, f"echter Name „{a[1]}“ in „{text}“ ({quelle})"
    assert not b, f"internes Kürzel „{b[0]}“ in „{text}“ ({quelle})"
    assert not c, f"deutsches Wort „{c[0]}“ in „{text}“ ({quelle})"
    assert "—" not in text and " – " not in text and not re.search(r"\s,|  ", text), text
gelesen = 0
for _ in range(WOCHEN):
    spiel.woche(s)
    for e in s.chronik[gelesen:]:
        for sp in ("de", "en"):
            r = AZ.uebersetzen(e, sp); assert r, f"keine Regel für {e}"
            pruefe(r[1], sp, e[1])
    gelesen = len(s.chronik)
def texte(x):
    if isinstance(x, dict):
        for a, b in x.items():
            if not str(a).endswith("intern") and a != "minister_alle": yield from texte(b)
    elif isinstance(x, (list, tuple)):
        for b in x: yield from texte(b)
    elif isinstance(x, str): yield x
for sp in ("de", "en"):
    for x in (ST.chronik_regierungen(s, sp), ST.chronik_wahlen(s, sp), ST.chronik_aemter(s, sp), [ST.chronik_partei(s, p, sp) for p in A.POS], [ST.lebenslauf(s, p["name"], sp) for p in s.politiker]):
        for t in texte(x): pruefe(t, sp, "Chronik")

# ---- Chroniken und Verläufe (kern/statistik.py)
g = ST.chronik_regierungen(s); assert g[-1]["von"] == "14. Mai 1948" and sum(x["laufend"] for x in g) == 1 and g[0]["laufend"] and len(g) >= 35
for a, b in zip(g[1:], g): assert a["bis"] == b["von"], (a, b)   # lückenlos, 33 Regierungen vor dem Spiel und die vorläufige
assert [x["nr"] for x in g][::-1] == ["vorläufig"] + [f"{i}." for i in range(1, len(g))]
w = ST.chronik_wahlen(s); assert [x["knesset"] for x in w][::-1] == list(range(1, len(w) + 1)) and len(w) == 19 + s.wahlen_gezaehlt
for x in w[:s.wahlen_gezaehlt]: assert sum(n for _, n in x["sitze"]) == 120, x
a = ST.chronik_aemter(s); assert len(a["buergermeister"]) == 10 and a["praesidenten"][-1]["von"] == "Februar 1949" and sum(x["laufend"] for x in a["ministerpraesidenten"]) == 1
for x in ("umfragen", "sitze", "wirtschaft", *ST.WIRTSCHAFT, "rating", "mitglieder", "konto", "wohnpreis", "milieu:Drusen", "fluegel:Traditionelle", "stimmung:Drusen", "person:Benjamin Netanyahu"):
    v = ST.verlauf(s, x); assert v["reihen"], x
    for n, l in v["reihen"].items(): assert len(l) == len(v["daten"]), (x, n)
assert len(ST.verlauf(s, "inflation")["daten"]) == WOCHEN

# ---- 4. neue Namen
namen = [AZ.politiker(p["name"]) for p in s.politiker]
assert len(set(namen)) == len(namen), "zwei Politiker heißen gleich"
for p in s.politiker: pruefe(AZ.politiker(p["name"]), "de", p["name"]); assert AZ.milieu(p["milieu"]) != "Ultraorthodoxe" or not AZ.frau(p["name"])
pn = [AZ.partei(p) for p in sys.modules["kern.waehler"].PARTEIEN]
assert len(set(pn)) == len(pn), pn
class Partie: pass
SP.erlaube(Partie); p = Partie(); p.s = s; alt = json.dumps(s.namen_anzeige); m = SP.merken(p); s.namen_anzeige = {}
assert json.dumps(SP.zurueck(m).s.namen_anzeige) == alt
print(f"ok, {anzahl} Fassungen von melde, {gelesen} Meldungen gelesen, {len(s.politiker) - 85} neue Politiker, Parteien {pn}")
