"""Zustand der Module. 1. Einfache Werte, die sich im Spiel ändern, stehen alle in speichern.IM_SPIEL. 2. Was nicht gesichert wird
(speichern.LASSEN), ändert sich nicht. 3. Ein Spielstand von einem anderen Stand des Programms lässt sich laden und spielen, die Regelwerte
kommen dann aus dem Programm. 4. Ein neues Spiel nach dem Laden (mit speichern.frisch davor) ist dasselbe wie in einem frischen Prozess. Etwa 1 Minute."""
import sys, os, json, zipfile, hashlib, tempfile, types, subprocess, warnings
warnings.filterwarnings("ignore"); HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HIER)
from kern import spiel, speichern as SP
class Partie: pass
SP.erlaube(Partie)
def druck(s): return hashlib.sha256(repr((s.chronik, sorted(s.sitze.items()), s.zufall.getstate())).encode()).hexdigest()
if len(sys.argv) > 1:
    if sys.argv[1] != "-":
        p = SP.laden(sys.argv[1])
        for _ in range(3): spiel.woche(p.s)
        SP.frisch()
    s = spiel.neues_spiel(4)
    for _ in range(40): spiel.woche(s)
    print(druck(s)); sys.exit(0)
def einfach():
    d = {}
    for n, m in SP.module().items():
        for k, v in vars(m).items():
            if not k.startswith("__") and isinstance(v, (int, float, str, bool, type(None), tuple)): d[(n, k)] = repr(v)
    return d
def fest(): return {x: repr(sorted(map(str, vars(sys.modules[x[0]])[x[1]])))[:4000] for x in SP.LASSEN if x[1] in ("LISTE", "AUSLOESER")}
p = Partie(); p.s = spiel.neues_spiel(2); p.spieler = []; p.am_zug = None; a = einfach(); f = fest()
for _ in range(230): spiel.woche(p.s)
b = einfach(); anders = {x for x in b if x in a and a[x] != b[x]} - SP.IM_SPIEL
assert not anders, f"ändert sich im Spiel, fehlt in IM_SPIEL {anders}"
assert fest() == f
with tempfile.TemporaryDirectory() as o:
    d = os.path.join(o, "a.ktspiel"); SP.sichern(p, d)
    with zipfile.ZipFile(d) as z: x = {n: z.read(n) for n in z.namelist()}
    k = json.loads(x["kopf.json"]); n = json.loads(x["netz.json"]); k["programm"] = "anders"
    n["module"]["kern.waehler"]["AMT_BETA_START"] = 99.0; n["module"]["kern.waehler"]["GIBT_ES_NICHT_MEHR"] = 1; n["module"]["kern.frueher"] = {"X": 1}
    n["module"]["kern.waehler"]["AMT_BETA"] = 1.25
    x["netz.json"] = SP._json(n); k["pruefsumme"]["netz"] = hashlib.sha256(x["netz.json"]).hexdigest(); x["kopf.json"] = SP._json(k)
    alt = os.path.join(o, "alt.ktspiel")
    with zipfile.ZipFile(alt, "w") as z:
        for y, w in x.items(): z.writestr(y, w)
    q = SP.laden(alt); from kern import waehler as W
    assert W.AMT_BETA_START != 99.0 and W.AMT_BETA == 1.25
    for _ in range(5): spiel.woche(q.s)
    r = [subprocess.run([sys.executable, __file__, y], capture_output=True, text=True, check=True).stdout.strip() for y in ("-", d)]
    assert r[0] == r[1], "neues Spiel nach dem Laden weicht vom frischen Prozess ab"
print("ok")
