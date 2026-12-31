"""Spielt über den Browser wie ein Mensch. Beendet Wochen, füllt jede Frage des Spiels über ihr Formular aus und drückt die Knöpfe der Seiten.
Meldet Fehler der Konsole, Gründe ohne Text, Fragen ohne eigenes Formular, zu breite Felder und Stellen, an denen es nicht weitergeht.
python3 tests/test_oberflaeche_spiel.py [--wochen 60] [--partei Likud[,Kulanu]] [--start 1] [--wahl 3] [--bilder ordner] [--sprache de]
Läuft nur, wenn kern/api.py da ist."""
import argparse, collections, os, random, sys, tempfile, time, warnings
warnings.filterwarnings("ignore")
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W); sys.path.insert(0, os.path.join(W, "tests"))
os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp(prefix="knesset_"))
from test_oberflaeche_seiten import PRUEFE, echte_namen
KNOEPFE = ["Gebaeude", "Finanzen", "Umfragen", "Wahlkampf", "Politik", "Anwerben", "Aufstellung", "Kabinett", "Verteidigung", "Neuwahl", "Anbieten", "WahlkampfKommunal", "Erweiterung"]
def spiele(wochen=60, parteien=("Likud",), startwert=1, wahl=3, bilder=None, sprache="de", kommunal="ein_tag", knoepfe=True):
    from playwright.sync_api import sync_playwright
    from oberflaeche import verbindung as VB
    from oberflaeche.bruecke import Bruecke
    from oberflaeche.server import starte
    if not VB.API_ECHT: print("kern/api.py fehlt noch"); return {}, collections.Counter(), collections.Counter()
    b = Bruecke(); r = b.neu([x if isinstance(x, dict) else {"partei": x} for x in parteien], {"startwert": startwert, "kommunal": kommunal}); assert r["ok"], r
    sv = starte(b); rnd = random.Random(wahl); fehler = collections.OrderedDict(); arten = collections.Counter(); akt = collections.Counter(); echt = echte_namen(); w = 0; steht = 0
    def merk(wo, was): fehler.setdefault((wo, was), b._p.s.datum.isoformat())
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None); pg = br.new_page(viewport={"width": 1280, "height": 720}); kon = []
        pg.on("console", lambda m: kon.append(m.type + " " + m.text) if m.type in ("error", "warning") else None); pg.on("pageerror", lambda e: kon.append("Ausnahme " + str(e)))
        pg.goto("http://127.0.0.1:%d/index.html?sprache=%s&seite=Main" % (sv.server_address[1], sprache)); pg.wait_for_function("document.body.dataset.fertig")
        def ruhig(): pg.wait_for_function("!document.querySelector('.warten:not(.voll)') && document.body.dataset.fertig", timeout=300000)
        def schau(wo):
            for _ in range(20):   # nach jedem Klick neu suchen, ein Knopf kann das Fenster mit den anderen Knöpfen schließen
                v = pg.query_selector(".warten.voll:not(.fragefenster) [data-schluss]") or pg.query_selector(".warten.voll:not(.fragefenster) button")
                if not v: break
                try: v.click(timeout=5000)
                except Exception: pg.wait_for_timeout(100)
            d = pg.evaluate(PRUEFE)
            for x in d["fehler"]: merk(wo, x)
            for x in set(echt.findall(d["text"])): merk(wo, "echter Name " + x)
            for x in dict.fromkeys(kon): merk(wo, "Konsole " + x)
            kon.clear()
        def zeige(n, p=None):
            pg.evaluate("async ([n, p]) => { delete document.body.dataset.fertig; await zeige(n, p); }", [n, p or {}]); ruhig()
        def tutzu():
            """Tutorial wie ein Spieler wegklicken, den Rundgang beenden, eine Erklärung verstanden"""
            for _ in range(3):
                k = pg.query_selector(".tut.tour .tut-fuss button") or pg.query_selector(".tut.mitte .tut-fuss button:last-child")
                if not k: return
                akt["Tutorial " + pg.inner_text(".tut h2")] += 1; k.click(); pg.wait_for_timeout(60)
        def drueck(k):
            tutzu()
            if k.evaluate("x => !x.closest('.warten')"):   # ein Meldefenster liegt über der Seite, wie ein Spieler erst schließen
                pg.wait_for_timeout(700)
                for v in pg.query_selector_all(".warten.pfenster:not(.fragefenster) [data-schluss]"): v.click()
                if pg.query_selector(".fragefenster"): return   # die Frage geht vor, der Lauf beantwortet sie in der nächsten Runde
            pg.evaluate("delete document.body.dataset.fertig"); welcher = k.evaluate("x => x.outerHTML.slice(0, 200) + ' in ' + (document.querySelector('main h1, h1') || {}).innerText"); k.click()
            try: pg.wait_for_function("document.body.dataset.fertig || document.querySelector('.meldefeld.rot') || document.querySelector('.warten [data-j], .fragefenster')", timeout=60000)
            except Exception: merk("Knopf", "keine Reaktion " + welcher + " | Fenster " + pg.evaluate("[...document.querySelectorAll('.warten')].map(x => x.className + ' ' + x.innerText.slice(0, 160)).join(' || ')")); pg.evaluate("document.body.dataset.fertig = 1"); return
            j = pg.query_selector(".warten [data-j]")
            if j: j.click(); pg.wait_for_function("document.body.dataset.fertig || document.querySelector('.meldefeld.rot')", timeout=300000)
            pg.evaluate("document.body.dataset.fertig = 1"); ruhig()
        def fenster():
            """475 Offene Entscheidungen kommen als Fenster über die Seite. Beantworten oder für später stehen lassen"""
            for _ in range(30):
                if not pg.query_selector(".fragefenster"):
                    ruhig(); pg.wait_for_timeout(200)   # nach der Woche fragt die Seite erst noch nach neuen Fragen
                    if not pg.query_selector(".fragefenster"): return
                schau("Fragefenster"); ks = [k for k in pg.query_selector_all(".fragefenster [data-antwort], .fragefenster [data-spaeter]") if k.is_visible() and k.is_enabled()]
                if not ks: merk("Fragefenster", "kein Knopf"); return
                pg.wait_for_timeout(700)   # Meldefenster (Wahlkampf, Regierung) kommen kurz danach und liegen darüber
                for v in pg.query_selector_all(".warten.pfenster:not(.fragefenster) [data-schluss]"): v.click()
                k = rnd.choice(ks); akt["Fenster " + (k.get_attribute("data-antwort") or "später")] += 1; vor = pg.inner_text(".fragefenster .modal"); k.click(); pg.wait_for_timeout(150); ruhig()
                if pg.query_selector(".fragefenster .meldefeld.rot, .meldefeld.rot"):
                    pg.evaluate("document.querySelectorAll('.meldefeld').forEach(x => x.remove())"); z = pg.query_selector(".fragefenster [data-spaeter]")
                    if z: z.click(); pg.wait_for_timeout(150)
            merk("Fragefenster", "bleibt offen")
        def antworte(f):
            """Füllt Felder zufällig und drückt eine Antwort. Sagt der Kern nein, geht eine andere"""
            arten[f["art"]] += 1; zeige(f.get("bildschirm") or "Nachrichten", {"frage": f["id"]}); schau("Frage " + f["art"])
            if not pg.evaluate("a => !!FR[a]", f["art"]): merk("Frage " + f["art"], "kein eigenes Formular")
            if bilder and arten[f["art"]] == 1: os.makedirs(bilder, exist_ok=True); pg.screenshot(path=f"{bilder}/frage_{f['art']}.png")
            for versuch in range(8):
                ks = [k for k in pg.query_selector_all(f"[data-antwort][data-id='{f['id']}']") if k.is_visible() and k.is_enabled()]
                if not ks: merk("Frage " + f["art"], "keine Antwort sichtbar"); return False
                if rnd.random() < .5 and versuch < 5:
                    for s in pg.query_selector_all("[data-frage-inh] [data-form] select"):
                        if rnd.random() < .3:
                            o = [x.get_attribute("value") for x in s.query_selector_all("option")]; s.select_option(value=rnd.choice(o))
                k = rnd.choice(ks); a = k.get_attribute("data-antwort"); pg.evaluate("document.querySelectorAll('.meldefeld').forEach(x => x.remove())"); drueck(k)
                rot = pg.query_selector(".meldefeld.rot")
                if not rot: akt["Antwort " + f["art"] + " " + a] += 1; schau("nach " + f["art"]); return True
                akt["abgewiesen " + f["art"] + " " + a + ", " + rot.inner_text()] += 1; pg.evaluate("document.querySelectorAll('.meldefeld').forEach(x => x.remove())")
            merk("Frage " + f["art"], "nach 8 Versuchen keine gültige Antwort"); return False
        letzte = b._p.s.datum
        while w < wochen and steht < 250:
            fenster(); schau("vor der Woche"); fs = b.fragen()
            if fs and (str(fs[0]["id"]).startswith("j") or fs[0].get("pflicht") or rnd.random() < .8):
                antworte(fs[0]); steht += 1
            else:
                if knoepfe and rnd.random() < .5:
                    n = rnd.choice(KNOEPFE); zeige(n); schau(n); ks = [k for k in pg.query_selector_all("[data-akt]") if k.is_visible() and k.is_enabled()]
                    if ks and not (n in ("Kabinett", "Neuwahl") and rnd.random() < .8):
                        k = rnd.choice(ks); a = k.get_attribute("data-akt"); drueck(k); rot = pg.query_selector(".meldefeld.rot"); akt["Knopf " + a + (", " + rot.inner_text() if rot else "")] += 1; pg.evaluate("document.querySelectorAll('.meldefeld').forEach(x => x.remove())"); schau("nach " + a)
                    if any(str(f["id"]).startswith("j") for f in b.fragen()): continue
                if pg.query_selector(".fragefenster"): continue   # erst die Frage beantworten, sie liegt über der Seite
                k = pg.query_selector("[data-woche]")
                if not k: zeige("Main"); k = pg.query_selector("[data-woche]")
                drueck(k); schau("nach Woche"); steht += 1
            if b._p.s.datum != letzte: letzte = b._p.s.datum; w += 1; steht = 0
            if not b._p.spieler: merk("Spiel", "kein Spieler mehr"); break
        if steht >= 250: merk("Spiel", "steht, offen " + str([(f["art"], f["antworten"]) for f in b.fragen()][:2]))
        br.close()
    sv.shutdown(); return fehler, arten, akt
def test_spiel():
    f, *_ = spiele(30); assert not f, "\n".join(f"{k}: {v}" for k, v in f.items())
if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--wochen", type=int, default=60); a.add_argument("--partei", default="Likud"); a.add_argument("--start", type=int, default=1); a.add_argument("--wahl", type=int, default=3); a.add_argument("--bilder"); a.add_argument("--sprache", default="de"); a.add_argument("--kommunal", default="ein_tag"); a = a.parse_args(); t = time.time()
    f, ar, ak = spiele(a.wochen, a.partei.split(","), a.start, a.wahl, a.bilder, a.sprache, a.kommunal)
    print("Fragen", dict(ar)); print("\n".join(f"{n:4} {k}" for k, n in sorted(ak.items()))); print("\n".join(f"FEHLER {v} {k[0]}: {k[1]}" for k, v in f.items()) or "keine Fehler"); print(f"{time.time() - t:.0f} s"); sys.exit(bool(f))
