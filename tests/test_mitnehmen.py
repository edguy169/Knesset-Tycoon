"""Spielstände exportieren und importieren, auch zwischen Browser (rechnet ohne C) und Windows."""
import base64, os, subprocess, sys, tempfile, warnings
warnings.filterwarnings("ignore"); WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, WURZEL)
BROWSER = """import sys, warnings; warnings.filterwarnings("ignore"); sys.path.insert(0, ".")
from oberflaeche.bruecke import Bruecke
b = Bruecke(); b.neu([{"partei": "Likud"}], {"startwert": 3}); assert b.sichern("Likud, Browser")["ok"]
r = b.exportieren(b.liste()[0]["pfad"]); assert r["ok"] and r["name"].endswith(".ktspiel"); open(sys.argv[1], "w").write(r["daten"])"""
with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, "x.b64"); u = {k: v for k, v in os.environ.items() if not k.startswith("KT_")}
    subprocess.run([sys.executable, "-c", BROWSER, d], cwd=WURZEL, env=dict(u, KT_AUS="bchance_c", KNESSET_ORDNER=os.path.join(t, "a")), check=True, stdin=subprocess.DEVNULL)
    os.environ.pop("KT_AUS", None); os.environ["KNESSET_ORDNER"] = os.path.join(t, "b"); os.environ["HOME"] = os.environ["USERPROFILE"] = t
    from oberflaeche.bruecke import Bruecke
    b = Bruecke(); x = open(d).read()
    r = b.importieren("C:\\Downloads\\Mein Spiel.ktspiel", x); assert r == {"ok": True, "pfad": "Mein Spiel.ktspiel"}, r
    assert b.importieren("Mein Spiel.ktspiel", x)["pfad"] == "Mein Spiel 2.ktspiel" and len(b.liste()) == 2   # überschreibt nie
    r = b.laden("Mein Spiel.ktspiel"); assert r["ok"], r
    tag = b._p.s.datum; b.zug_beenden(); assert b._p.s.datum >= tag
    # falsche und beschädigte Dateien kommen nicht in die Liste
    roh = bytearray(base64.b64decode(x)); roh[len(roh) // 2] ^= 255
    assert b.importieren("bild.png", base64.b64encode(b"\x89PNG" * 50).decode())["grund"] == "kein_spielstand"
    assert b.importieren("a.ktspiel", "kein base64 !")["grund"] == "kein_spielstand" and b.importieren("a.ktspiel", base64.b64encode(bytes(roh)).decode())["grund"] == "datei_kaputt"
    assert b.importieren("../../boese.ktspiel", x)["pfad"] == "boese.ktspiel" and len(b.liste()) == 3 and not os.path.exists(os.path.join(t, "boese.ktspiel"))
    # im Fenster unter Windows liegt die Datei danach im Ordner Downloads
    b._fenster = object(); r = b.exportieren("Mein Spiel.ktspiel"); assert r["ok"] and "daten" not in r and os.path.isfile(os.path.join(t, "Downloads", r["name"]))
    assert b.exportieren("Mein Spiel.ktspiel")["name"] != r["name"]
    print("ok", len(x) * 3 // 4 // 1000, "kB")
