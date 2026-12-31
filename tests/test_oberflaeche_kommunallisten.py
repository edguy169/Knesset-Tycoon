"""484, 487 und 491 Listen zu den Kommunalwahlen im Fenster. Ein Klick auf eine Partei öffnet sie darüber, die Auswahl bleibt stehen, Angebote
kommen im Kern an, danach Antreten und Bürgermeister, nach der Wahl steht das eigene Ergebnis oben auf der Seite."""
import os, random, sys, tempfile, warnings
warnings.filterwarnings("ignore"); os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp())
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kern import api
from oberflaeche.bruecke import Bruecke, mitschrift
from oberflaeche.server import starte
from playwright.sync_api import sync_playwright
import spieler_bot as SB
def bis(p, r, art, wochen=80):
    for _ in range(wochen * 30):
        fr = p.fragen()
        if not fr:
            p.zug_beenden(); continue
        f = fr[0]
        if f["art"] == art: return f
        a, par = SB.antwort(r, f); e = p.antworten(f["id"], a, **par)
        if not e["ok"]: assert any(p.antworten(f["id"], x)["ok"] for x in f["antworten"][::-1]), f["art"]
    raise AssertionError("keine Frage " + art)
def test_fenster(bilder=None):
    p = api.Partie.neu(4, [{"partei": "Otzma"}], {"kommunal": "bezirk"}); r = random.Random(2); f = bis(p, r, "kommunal_listen"); b = Bruecke(p); mitschrift(p); p.optionen.pop("wahl_neu", None); sv = starte(b); kon = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None); pg = br.new_page(viewport={"width": 1280, "height": 900})
        pg.on("console", lambda m: kon.append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: kon.append(str(e)))
        pg.goto("http://127.0.0.1:%d/index.html?sprache=de&seite=KommunalListen" % sv.server_address[1]); pg.wait_for_function("document.body.dataset.fertig")
        foto = lambda n: bilder and pg.screenshot(path=f"{bilder}/{n}.png", full_page=True)
        o = next(o for o in f["daten"]["orte"] if o["moeglich"]); w = pg.locator(f'select[name="e|{o["stadt"]}|{"+".join(o["moeglich"][0]["liste"])}"]'); w.select_option("ohne_fraktion"); foto("listen")
        pg.locator("[data-wahlzeile] [data-zurpartei]").first.click(); pg.wait_for_selector(".pfenster"); foto("partei"); pg.click(".pfenster [data-schluss]"); assert w.input_value() == "ohne_fraktion"
        pg.click("[data-antwort=schicken]"); pg.wait_for_timeout(2500); f = p.fragen()[0]; assert f["art"] == "kommunal_listen", f["art"]
        x = next(y for y in f["daten"]["orte"] if y["stadt"] == o["stadt"]); assert x["ergebnisse"] and x["ergebnisse"][0]["partner"] == o["moeglich"][0]["liste"], x["ergebnisse"]; foto("antwort")
        for _ in range(3):
            if p.fragen()[0]["art"] == "kommunal_listen": pg.click("[data-antwort=weiter]"); pg.wait_for_timeout(2500)
        while p.fragen()[0]["art"] == "liste_nachbessern": pg.click("[data-antwort=lassen]"); pg.wait_for_timeout(2500)
        while p.fragen()[0]["art"] == "liste_mitgehen": p.antworten(p.fragen()[0]["id"], "bleiben")   # Partner aus der Fraktion im Rat (98)
        pg.reload(); pg.wait_for_function("document.body.dataset.fertig")
        assert p.fragen()[0]["art"] == "kommunal_antreten", p.fragen()[0]["art"]; foto("antreten")
        pg.click("[data-antwort=festlegen]"); pg.wait_for_function("() => !document.querySelector('.warten')"); pg.wait_for_timeout(1500); s = p.s; assert not any(y["art"] == "kommunal_antreten" for y in p.fragen()), p.fragen()[0]["daten"]
        while not getattr(p.s, "kommunal_plan", None):   # in derselben Woche kann noch etwas anderes gefragt werden
            g = p.fragen()[0]; a, par = SB.antwort(r, g); e = p.antworten(g["id"], a, **par)
            if not e["ok"]: p.antworten(g["id"], g["antworten"][-1])
        s = p.s; assert s.kommunal_verlauf
        assert any(m[1].startswith("Listen ") for m in s.chronik[-60:])
        pg.goto("http://127.0.0.1:%d/index.html?sprache=de&seite=KommunalListen" % sv.server_address[1]); pg.wait_for_function("document.body.dataset.fertig"); foto("uebersicht")
        while not getattr(s, "kommunal_ergebnis", None):
            while p.fragen():
                g = p.fragen()[0]; a, par = SB.antwort(r, g); e = p.antworten(g["id"], a, **par)
                if not e["ok"]: p.antworten(g["id"], g["antworten"][-1])
            p.zug_beenden(); s = p.s
        pg.goto("http://127.0.0.1:%d/index.html?sprache=de&seite=KommunalArcade" % sv.server_address[1]); pg.wait_for_function("document.body.dataset.fertig"); foto("ergebnis"); assert "Nötig für einen Sitz" in pg.inner_text("body")
        br.close()
    sv.shutdown(); assert not kon, kon
if __name__ == "__main__": test_fenster(sys.argv[1] if len(sys.argv) > 1 else None); print("ok")
