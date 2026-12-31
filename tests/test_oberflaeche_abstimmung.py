"""493 bis 495. Eine Liste ohne Fraktion zum Start bekommt nach der Wahl eine, wird nach ihrer Stimme gefragt, das Fenster kommt auch nach dem
Laden eines anderen Spielstands und noch einmal vor der Abstimmung, und das Haftalter heißt richtig herum."""
import os, sys, tempfile
os.environ["KNESSET_ORDNER"] = tempfile.mkdtemp(); sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.path.dirname(os.path.abspath(__file__))]
import random, spieler_bot as SB
from kern import api, wahl, koalition as KO, spieler as SP
from oberflaeche import verbindung as VB, betraege as B
from oberflaeche.bruecke import Bruecke, mitschrift
from oberflaeche.server import starte
from playwright.sync_api import sync_playwright

SB.GESETZE[:] = sorted(sys.modules["abgeleitet"].G); r = random.Random(2)
def pflicht(p):
    for _ in range(60):
        f = [x for x in p.fragen() if x["pflicht"] or str(x["id"]).startswith("j")]
        if not f: return
        a, q = SB.antwort(r, f[0]); e = p.antworten(f[0]["id"], a, **q)
        if not e["ok"]: p.antworten(f[0]["id"], f[0]["antworten"][-1])
echt = wahl.knessetwahl
def mit_yachad(*a, **k):
    x = dict(echt(*a, **k)); L = next((L for L in x if L == "Yachad"), "Yachad")
    if not x.get(L): x["Likud"] -= 4; x[L] = 4
    return x
p = api.Partie.neu(5, [{"partei": "Otzma"}], {"kommunal": "bezirk"}); wahl.knessetwahl = mit_yachad
while p.s.datum.isoformat() < "2015-06-01": pflicht(p); p.zug_beenden(); pflicht(p)
wahl.knessetwahl = echt
sz = KO.sitze_f(p.s); assert sum(sz.values()) == 120, sz
assert SP.fraktion("Otzma"), "keine Fraktion"
assert B.steigt("Mindestalter für Haft", 1) is False and B.steigt("Altersrente", 1) is True
b = Bruecke(p); mitschrift(p); p.optionen.pop("wahl_neu", None); VB.sichern(p, os.path.join(os.environ["KNESSET_ORDNER"], "x.ktspiel"), "x"); sv = starte(b)
with sync_playwright() as pw:
    pg = pw.chromium.launch(executable_path="/usr/bin/google-chrome").new_page(viewport={"width": 1280, "height": 900})
    pg.goto("http://127.0.0.1:%d/index.html?sprache=de&seite=Main" % sv.server_address[1]); pg.wait_for_function("document.body.dataset.fertig")
    def bis_fenster():
        for _ in range(40):
            pg.wait_for_timeout(200); f = pg.query_selector(".fragefenster")
            if f and "Fraktion" in f.query_selector("h1").inner_text(): return f, b._p.s.datum
            if f: f.query_selector("[data-spaeter]").click(); pg.wait_for_timeout(250); continue
            pflicht(b._p); pg.evaluate("zeige('Main')"); pg.wait_for_timeout(900)
            for _ in range(8):
                x = pg.query_selector(".pfenster:not(.fragefenster) [data-schluss]")
                if not x: break
                pg.evaluate("x => x.click()", x); pg.wait_for_timeout(100)
            pg.click("[data-woche]"); pg.wait_for_timeout(1500)
            for _ in range(8):   # mehrere Meldefenster kommen nacheinander
                x = pg.query_selector(".pfenster:not(.fragefenster) [data-schluss]")
                if not x: break
                pg.evaluate("x => x.click()", x); pg.wait_for_timeout(100)
        raise AssertionError(f"kein Fenster zur Abstimmung, {b._p.s.datum} {b._p.s.laufend} {b._p.fragen()[:2]} {pg.evaluate('Z.seite')}")
    def runde(name):
        f, d1 = bis_fenster(); nr = [x["id"] for x in b._p.fragen() if x["art"] == "abstimmung"]; f.query_selector("[data-spaeter]").click(); pg.wait_for_timeout(300)
        f, d2 = bis_fenster(); assert "Letzte Gelegenheit" in f.inner_text(), f.inner_text()[:300]
        assert [x["id"] for x in b._p.fragen() if x["art"] == "abstimmung"] == nr, "die Abstimmung war schon"
        pg.evaluate("document.querySelector('.fragefenster [data-antwort=nein]').click()"); pg.wait_for_timeout(1500); print(name, "gefragt", d1, "noch einmal", d2, "danach", b._p.s.datum); return nr
    a = runde("erstes Spiel")
    pg.evaluate("zeige('Speichern')"); pg.wait_for_timeout(500)
    if not pg.query_selector("[data-laden='x.ktspiel']"): pg.evaluate("zeige('Speichern', {art: 'laden'})"); pg.wait_for_timeout(500)
    pg.click("[data-laden='x.ktspiel']"); pg.wait_for_timeout(2500)
    c = runde("nach dem Laden"); assert a == c, (a, c)
print("gut"); sys.stdout.flush(); os._exit(0)
