"""Folgeauftrag zu v63, Punkt 1 e. Hadash als Partner des Likud. Protokolliert in der Sondierung jede Option mit dem Likud als Kopf,
in der eine Fraktion mit Hadash als Mitglied sitzt, mit der Markierung und der Summe jedes Mitglieds gegen seine Grenze.
Aufruf (im Ordner des Spiels) python hadash_probe64.py STARTWERT BIS"""
import sys, os
sys.path.insert(0, os.getcwd()); sys.path.insert(0, os.path.join(os.getcwd(), "tests", "verlauf"))
sw, bis = int(sys.argv[1]), sys.argv[2]
import kern.regierung as RG
V = RG._V
_s = V.sondierung
def sond():
    m = _s()
    for c, mk in m.items():
        if V.HAUPT.get(c[0]) != "Likud": continue
        for f in c:
            mg = V.MITGLIEDER.get(f, [V.HAUPT[f]])
            if "Hadash" not in mg: continue
            ang = V.standardangebot(c[0], c, mit_gesetz=False); werte = {}
            for p in mg:
                if p == V.HAUPT[f]: werte[p] = round(V.summe(f, c[0], c, ang["halter"], None)[0], 1)
                else:
                    with V.als_mitglied(f, p): werte[p] = round(V.summe(f, c[0], c, ang["halter"], None)[0], 1)
            print("SOND", c, {k: v for k, v in mk.items()}, "Fraktion", f, "Kopf", V.HAUPT[f], "Mitglieder", werte,
                  "Grenzen", {p: V.GRENZE[V.D["CHEFS"][p]["anteil"]] for p in mg}, "rote Linie", V.rote_linie(c), flush=True)
    return m
V.sondierung = sond
os.environ.setdefault("VERLAUF_ORDNER", "/tmp/probe_hadash"); os.makedirs(os.environ["VERLAUF_ORDNER"], exist_ok=True)
os.environ["VERLAUF_BIS"] = bis
import lauf
lauf.main(sw)
