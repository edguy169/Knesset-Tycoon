"""Feste Prüfungen zu den Doc-Änderungen 468, 469, 473, 474 und 476, alles an einer Partie."""
import datetime, re, sys, os, warnings, tempfile
warnings.filterwarnings("ignore"); os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp())
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kern import api, politiker as PO, waehler as W
from oberflaeche.bruecke import Bruecke
from oberflaeche import ansichten as AN, namen as N
import spieler_bot as SB, random
A = PO.A

def test_sitze_teilen():
    r = random.Random(1)
    for _ in range(3000):
        g = {f"p{i}": r.random() * 20 for i in range(r.randint(1, 5))}; n = r.randint(0, 45); t = AN.sitze_teilen(n, g); assert sum(t.values()) == n and min(t.values()) >= 0, (n, g, t)

def test_partie():
    p = api.Partie.neu(2, [{"partei": "Yesh Atid"}]); s = p.s; b = Bruecke(p); r = random.Random(4); rampe = []
    personen = lambda q: A.TYP.get(q) == "Personen" or q in PO.rat(s)
    for w in range(250):
        for _ in range(100):
            if not p.fragen(): break
            f = p.fragen()[0]; a, par = SB.antwort(r, f); p.antworten(f["id"], a, **par)
        if getattr(s, "wk", None) and s.wk["wahltag"] < datetime.date(2015, 6, 1): assert W.AMT_AKTIV[0] == 1   # 468 wie bei der Eichung
        elif getattr(s, "wk", None) and s.datum > s.wk["wahltag"] - datetime.timedelta(weeks=14): rampe.append(((s.wk["wahltag"] - s.datum).days // 7, W.AMT_AKTIV[0]))
        n = len(s.chronik); per = {q for q in A.TYP if personen(q)}; chefs = {q['name']: q['partei'] for q in s.politiker if q.get('chef')}; p.zug_beenden()
        for _, x in s.chronik[n:]:   # 469 in Personenparteien und Parteien mit Rat fordert niemand den Chef heraus
            m = re.search(r"stürzt .* als Chef von (.+?)(?: \(|, Grund|$)", x); h = re.search(r"fordert (.+?) heraus", x)
            q = m and m[1] or h and chefs.get(h[1]); assert q not in per, x
        if w % 20 == 19:   # 473, 476
            k = [f_ for L, f_ in sorted((getattr(p, "optionen", {}) or {}).get("farben", {}).items())]; assert len(k) == len(set(k)), k
    x = [v for w_, v in sorted(rampe) if w_ >= 0]; assert x and x[-1] < .2 and all(a >= b_ - 1e-9 for a, b_ in zip(x, x[1:])) , rampe[:20]   # 468 je näher am Wahltag, desto größer

if __name__ == "__main__":
    for n in [n for n in dir() if n.startswith("test_")]: globals()[n](); print("ok", n)
