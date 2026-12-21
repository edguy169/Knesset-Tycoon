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
    print("SITZE", {f: n for f, n in V.SITZE.items() if n}, flush=True)
    for c, mk in m.items():
        if V.HAUPT.get(c[0]) != "Likud": continue
        for f in c:
            if f.startswith("~"): continue
            mg = V.MITGLIEDER.get(f, [V.HAUPT[f]])
            if "Hadash" not in mg: continue
            V.SOND[0] = True   # wie in der Sondierung (ohne Wünsche)
            P_, T_ = V.teile(c)
            if f not in P_: V.SOND[0] = False; continue
            ang = V.standardangebot(c[0], P_, mit_gesetz=False); werte = {}
            for p in mg:
                if p == V.HAUPT[f]: werte[p] = round(V.summe(f, c[0], P_, ang["halter"], None, tolq=T_)[0], 1)
                else:
                    with V.als_mitglied(f, p):
                        sw_ = V.summe(f, c[0], P_, ang["halter"], None, tolq=T_); werte[p] = round(sw_[0], 1)
                        if P_ == ("Likud", "Kulanu", "Shas", "UTJ", "Ra'am+Hadash"):
                            ch_ = V.CH[f]
                            print("   TEILE", p, ch_.get("name"), "typ", ch_.get("typ"), "anteil", ch_.get("anteil"), "TYP", V.TYP.get(p), "Summe", round(sw_[0], 1),
                                  "BW", {q: round(V.BW[(f, q)], 1) for q in P_ if q != f}, "Groll", {q: round(V.groll(f, q), 1) for q in P_ if q != f},
                                  "PRIO", (V.PRIO_MITGL.get(f) or V.PRIO.get(f)), "Partner PRIO", {q: V.PRIO.get(q) for q in P_ if q != f}, flush=True)
                            _ch0 = dict(ch_)
                            for k_, v_ in (("typ", "Überzeugter"), ("anteil", "kompromisslos")):
                                ch_[k_] = v_; print("      mit", k_, v_, round(V.summe(f, c[0], P_, ang["halter"], None, tolq=T_)[0], 1), flush=True); ch_.clear(); ch_.update(_ch0)
                        if len(P_) <= 5 and sw_[0] > -60:
                            ch_ = V.D["CHEFS"][p]
                            print("   CHEF", p, {k: ch_.get(k) for k in ("name", "typ", "anteil", "pos", "achsen", "lage")}, "TYP", V.TYP.get(p), "BW zum Kopf", round(V.BW.get((f, c[0]), 0), 1),
                                  "Groll", round(V.groll(f, c[0]), 1), "Lager", V.LAGER.get((f, c[0])), "Unmut", V.UNMUT.get(f), "Umfrage", V.UMFRAGE_SITZE.get(f), flush=True)
            print("SOND", c, {k: v for k, v in mk.items()}, "Fraktion", f, "Kopf", V.HAUPT[f], "Mitglieder", werte,
                  "Grenzen", {p: V.GRENZE[V.D["CHEFS"][p]["anteil"]] for p in mg}, "rote Linie", V.rote_linie(P_), flush=True)
            V.SOND[0] = False
    return m
V.sondierung = sond
os.environ.setdefault("VERLAUF_ORDNER", "/tmp/probe_hadash"); os.makedirs(os.environ["VERLAUF_ORDNER"], exist_ok=True)
os.environ["VERLAUF_BIS"] = bis
import lauf
lauf.main(sw)
