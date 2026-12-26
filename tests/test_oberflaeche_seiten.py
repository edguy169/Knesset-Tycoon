"""Rendert jede Seite in Chrome auf Deutsch und Englisch mit echtem Spielstand aus Woche 1, 30, 100 und 200.
Meldet Fehler der Konsole, fehlende Schlüssel, überlaufenden oder abgeschnittenen Text, echte Namen und leere Werte.
python3 tests/test_oberflaeche_seiten.py [--wochen 1,30] [--seiten Main,Karte] [--sprachen de] [--bilder ordner] [--breite 1280x720]
Braucht playwright und google-chrome. Ein Spiel wird einmal gerechnet und läuft von Halt zu Halt weiter."""
import argparse, json, os, re, sys, tempfile, time, warnings
warnings.filterwarnings("ignore")
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W)
os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp(prefix="knesset_"))
# Partei, mit der eine Seite in ihrer Rolle erscheint
ROLLE = {"Kabinett": "Likud", "Politik": "Likud", "Verteidigung": "Likud", "Erweiterung": "Likud", "Verhandler": "Likud", "Neuwahl": "Likud", "KabinettPartner": "Kulanu", "KabinettOpp": "Yesh Atid", "NeuwahlOpp": "Awoda",
         "WahlkampfListe": "Awoda", "ParteizentraleRat": "Shas", "Koalition": "Kulanu", "Gesetz": "Likud", "Abstimmung": "Likud", "Praesident": "Likud", "KabinettRotation": "Yesh Atid"}
PRUEFE = r"""() => { const f = new Set(), sicht = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const kurz = e => (e.innerText || e.value || '').trim().replace(/\s+/g, ' ').slice(0, 50);
  for (const e of document.querySelectorAll('#app *')) { if (e.closest('svg') || !sicht(e)) continue; const s = getComputedStyle(e);
    if (e.matches('.scroll,.modal,.card,.top,.main,.nav,.innen,.tabs,.btn,.chip,td,th,h1,h2,h3,p,label,.zz,.grid2,.grid3,.row') && e.scrollWidth > e.clientWidth + 2 && e.clientWidth > 0 && s.display !== 'inline') f.add('zu breit ' + (e.className || e.tagName) + ' „' + kurz(e) + '“ ' + e.scrollWidth + '>' + e.clientWidth);
    if (e.matches('select')) { const c = document.createElement('canvas').getContext('2d'); c.font = s.font; const b = Math.max(0, ...[...e.selectedOptions].map(o => c.measureText(o.text).width)); if (b > e.clientWidth - parseFloat(s.paddingLeft) - 16) f.add('Auswahl zu schmal „' + (e.selectedOptions[0] || {}).text + '“'); }
    const k = e.closest('.card'); if (k && k !== e && e.children.length === 0 && kurz(e)) { const a = e.getBoundingClientRect(), b = k.getBoundingClientRect(); if (a.right > b.right + 1 || a.left < b.left - 1) f.add('ragt aus der Karte „' + kurz(e) + '“'); } }
  if (document.documentElement.scrollWidth > innerWidth + 1) f.add('Fenster zu breit');
  const x = document.getElementById('app').innerText; for (const m of x.match(/undefined|NaN|\[object|§|\bnull\b/g) || []) f.add('leerer Wert ' + m);
  return {fehler: [...f], text: x + ' ' + [...document.querySelectorAll('option')].map(o => o.text).join(' ')}; }"""
def echte_namen():
    from oberflaeche.namen import PARTEI
    from oberflaeche.ersatz_namen import POL
    fikt = " ".join(PARTEI.values()) + " " + " ".join(POL.values())
    ns = [n for n in list(PARTEI) + list(POL) if n not in ("Hatnua",) and n not in fikt] + ["Hatnua"]
    return re.compile(r"(?<![\w'])(" + "|".join(map(re.escape, sorted(ns, key=len, reverse=True))) + r"|ZU|VL|JH|YB|Partei (?:Gantz|Bennett|Ya'alon|Lapid|Netanyahu)|Gantz|Bennett)(?!\w)")
def pruefe(wochen, sprachen=("de", "en"), seiten=None, bilder=None, breiten=((1440, 900), (1280, 720)), kommunal="ein_tag", partei="Yesh Atid"):
    from playwright.sync_api import sync_playwright
    from oberflaeche.bruecke import Bruecke, mitschrift
    from oberflaeche.server import starte
    b = Bruecke(); r = b.neu([], {"startwert": 1, "kommunal": kommunal}); assert r["ok"], r   # Zuschauer, die Rolle wechselt je Seite
    from kern import spiel; from oberflaeche import ansichten as X
    s = b._p.s; sv = starte(b); url = "http://127.0.0.1:%d/index.html" % sv.server_address[1]; aus = {}; echt = echte_namen(); w = 0
    alle = seiten or [x for x in X.SEITEN if x != "Liste"]   # 474 ein Fenster, keine Seite
    def rolle(n):
        ps = ["Yesh Atid", "Kulanu"] if n == "MainSpieler" else [ROLLE.get(n, partei)]
        b._p.spieler = [{"nr": i, "partei": p, "name": f"Spieler {i + 1}"} for i, p in enumerate(ps)]; b._p.am_zug = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None, channel=None if os.path.exists("/usr/bin/google-chrome") else "chrome")
        pg = br.new_page(viewport={"width": 1440, "height": 900}); kon = []
        pg.on("console", lambda m: kon.append(m.type + " " + m.text) if m.type in ("error", "warning") else None); pg.on("pageerror", lambda e: kon.append("Ausnahme " + str(e)))
        b._p.am_zug = None; pg.goto(url); pg.wait_for_function("document.body.dataset.fertig")
        for z in wochen:
            while w < z: spiel.woche(s); mitschrift(b._p); w += 1
            for sp in sprachen:
                pg.evaluate("async s => { await py('sprache_setzen', s); await sprache(s); Z.fehlt.clear(); }", sp)
                for n in alle:
                    rolle(n); kon.clear(); rot = None
                    if n == "KabinettRotation" and s.regierung.get("koalition") and not s.regierung.get("uebergang"):   # kommt im Lauf selten vor, für das Bild kurz gesetzt
                        import datetime; rot = s.__dict__.get("rotation"); s.rotation = {"erster": s.regierung["koalition"][0], "zweiter": s.regierung["koalition"][1], "wechsel": s.datum + datetime.timedelta(weeks=60)}
                    for br_, ho in breiten:
                        pg.set_viewport_size({"width": br_, "height": ho}); pg.evaluate("async n => { delete document.body.dataset.fertig; Z.entwurf = null; await zeige(n, {}); }", n); d = pg.evaluate(PRUEFE); f = list(d["fehler"])
                        f += ["Konsole " + k for k in dict.fromkeys(kon)]; kon.clear()
                        f += ["echter Name " + x for x in sorted(set(echt.findall(d["text"])))]
                        if f: aus.setdefault((n, sp, z, br_), []).extend(f)
                        if bilder and br_ == breiten[0][0]:
                            os.makedirs(bilder, exist_ok=True); h = pg.evaluate("Math.max(...[...document.querySelectorAll('.main,.dim,.frei')].map(e => e.scrollHeight), 0)"); pg.set_viewport_size({"width": br_, "height": min(2600, max(ho, h + 70))}); pg.screenshot(path=f"{bilder}/{n}_{sp}_{z}.png")
                    if rot is not None or n == "KabinettRotation": s.rotation = rot
        br.close()
    sv.shutdown(); return aus, len(alle)
def test_seiten():
    aus, n = pruefe([1, 30, 100, 200]); assert n >= 73 and not aus, "\n".join(f"{k}: {v}" for k, v in aus.items())
if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--wochen", default="1,30,100,200"); a.add_argument("--seiten"); a.add_argument("--sprachen", default="de,en"); a.add_argument("--bilder"); a.add_argument("--breite"); a.add_argument("--kommunal", default="ein_tag"); a.add_argument("--partei", default="Yesh Atid"); a = a.parse_args(); t = time.time()
    aus, n = pruefe([int(x) for x in a.wochen.split(",")], a.sprachen.split(","), a.seiten and a.seiten.split(","), a.bilder, [tuple(map(int, x.split("x"))) for x in a.breite.split(",")] if a.breite else ((1440, 900), (1280, 720)), a.kommunal, a.partei)
    for k, v in aus.items(): print(*k, "|", " ; ".join(dict.fromkeys(v))[:700])
    print(n, "Seiten,", len(aus), "Fälle mit Meldung,", round(time.time() - t), "s"); sys.exit(1 if aus else 0)
