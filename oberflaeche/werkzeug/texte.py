"""Hält sprache/de.json und en.json vollständig. Sammelt alle Schlüssel aus den Seiten und Ansichten.
python3 oberflaeche/werkzeug/texte.py            zeigt fehlende und überzählige Schlüssel
python3 oberflaeche/werkzeug/texte.py < datei    trägt Zeilen „Schlüssel | Englisch“ oder „Schlüssel | Deutsch | Englisch“ ein"""
import glob, json, os, re, sys
O = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lies(n): 
    p = os.path.join(O, "sprache", n + ".json"); return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
def schluessel():
    k = set()
    for f in glob.glob(O + "/web/**/*.js", recursive=True) + glob.glob(O + "/*.py"):
        a = open(f, encoding="utf-8").read()
        for m in re.finditer(r"§([^§|]+?)(?=\||§)", a):
            x = m[1]
            if not re.search(r"\$\{|['`<>=\n]|\{x|' \+|\{SCHL|\{y\}", x.replace("Be'er", "")) and re.match(r"[0-9A-Za-zÄÖÜäöü{]", x) and '"' not in x and x.strip() == x and re.search(r"[A-Za-zÄÖÜäöü]", x) and x not in ("Text", "Text {n}", "ausland", "kommunal", "knesset", "lage", "praesident", "regierung", "orange", "grund_unbekannt"): k.add(x.replace("{{n}}", "{n}"))
        for m in re.finditer(r"""(?:\bc\(|stufen\(|_\(|\(|, )"(?:gruen|gelb|orange|rot|schwarz|grau|blau)", "([^"§]+)\"""", a): k.add(m[1])
        for m in re.finditer(r"""(?:L_|G_|O_|R_), "([^"§]+)\"""", a): k.add(m[1])
        for m in re.finditer(r"""\*\{([^}]*)\}""", a):
            for y in re.finditer(r"""\("(?:gruen|gelb|orange|rot|schwarz|grau|blau)", "([^"§]+)\"""", m[1]): k.add(y[1])
    r = open(O + "/web/seiten/rahmen.js", encoding="utf-8").read(); k |= set(re.findall(r"'([^']+)'", r[r.index("const STUFENTEXT"):r.index("const stufentext")]))
    a = open(O + "/web/app.js", encoding="utf-8").read(); k |= set(re.findall(r"'([^']+)'", a[a.index("const ACHSEN = "):a.index("const ACHSE_KURZ")])) - set("WRSFN")
    k |= {"Überzeugter", "Loyalist", "Karrierist", "Egoist", "Volkstribun", "Strippenzieher", "pragmatisch", "prinzipientreu", "kompromisslos", "historisch", "locker", "aus", "Programmpartei", "Personenpartei", "Klientelpartei", "Wirtschaft", "Sicherheit"}
    c = json.load(open(os.path.join(O, "..", "daten", "chronik_vor_2015.json"), encoding="utf-8"))
    k |= {x["ende"] for x in c["regierungen"] if x["ende"]} | {t for v in c["parteien"].values() for _, t in v} | {x[3] for x in c["praesidenten"] if x[3]}
    return k
if __name__ == "__main__":
    de, en = lies("de"), lies("en"); ks = schluessel()
    if not sys.stdin.isatty():
        for z in sys.stdin:
            t = [x.strip() for x in z.rstrip("\n").split(" | ")]
            if len(t) == 2: de[t[0]] = de.get(t[0], t[0]); en[t[0]] = t[1]
            elif len(t) == 3: de[t[0]], en[t[0]] = t[1], t[2]
        for n, d in (("de", de), ("en", en)): json.dump(dict(sorted(d.items())), open(os.path.join(O, "sprache", n + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(ks), "Schlüssel, ohne Englisch", len(ks - set(en))); print("\n".join(sorted(ks - set(en))))
