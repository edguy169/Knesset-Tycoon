"""478 Eine Buchung im Wahlkampf der Städte landet in der gewählten Stadt, auch wenn bei der Agentur darunter eine andere steht, und umgekehrt."""
import os, random, sys, tempfile, warnings
warnings.filterwarnings("ignore"); os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp())
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kern import api
from oberflaeche.bruecke import Bruecke
from oberflaeche.server import starte
from playwright.sync_api import sync_playwright
import spieler_bot as SB
def test_stadt():
    p = api.Partie.neu(4, [{"partei": "Otzma"}], {"kommunal": "bezirk"}); r = random.Random(2); s = p.s
    eig = lambda: [k[0] for k in (getattr(s, "wk_kommunal", None) or {}) if k[1] == "Otzma"]
    for _ in range(140):
        while p.fragen():
            f = p.fragen()[0]; a, par = SB.antwort(r, f); e = p.antworten(f["id"], a, **par)
            if not e["ok"]: assert any(p.antworten(f["id"], x)["ok"] for x in f["antworten"][::-1]), f["art"]
        if len(eig()) >= 2: break
        p.zug_beenden()
    assert len(eig()) >= 2; s.fin["Otzma"]["konto"] = 2e7; sv = starte(Bruecke(p))
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None); pg = br.new_page(viewport={"width": 1280, "height": 1000})
        pg.goto("http://127.0.0.1:%d/index.html?sprache=de&seite=WahlkampfKommunal" % sv.server_address[1]); pg.wait_for_function("document.body.dataset.fertig")
        oben = "[data-stadtwerbung] select[name=region] >> nth=0"; unten = "[data-merk=agentur] select[name=region]"
        staedte = pg.eval_on_selector("[data-stadtwerbung] select[name=region]", "e => [...e.options].map(o => o.value)"); assert len(staedte) >= 2, staedte
        A, B = staedte[0], staedte[1]; frei = lambda st: s.wk_kommunal[(st, "Otzma")]["budget"]
        for ziel, andere in ((B, A), (A, B)):
            pg.locator(oben).select_option(ziel); pg.locator(unten).select_option(andere); pg.locator("[data-stadtwerbung] select[name=art]").select_option("flyer"); pg.wait_for_timeout(500)
            va, vb = frei(ziel), frei(andere); n = len(s.buchungen); pg.click("[data-akt=werbung_kommunal]"); pg.wait_for_timeout(900)
            neu = s.buchungen[n:]; assert len(neu) == 1 and neu[0]["ziel"] == ziel, (ziel, neu); assert frei(ziel) < va and frei(andere) == vb, (ziel, va, frei(ziel), vb, frei(andere))
        pg.locator(oben).select_option(A); pg.locator(unten).select_option(B); pg.wait_for_timeout(500); pg.click("[data-akt=agentur_buchen]"); pg.wait_for_timeout(900)
        ag = {x: s.wk_kommunal[(x, "Otzma")]["agentur"] for x in (A, B)}; assert ag[A] != ag[B], ag
        br.close()
    sv.shutdown(); print("ok", A, B)
if __name__ == "__main__": test_stadt()
