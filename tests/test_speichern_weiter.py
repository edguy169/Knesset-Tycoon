"""Sichern, in einem neuen Prozess laden, 60 Wochen weiterrechnen. Chronik, Sitze, Regierung, Zufallsstand und der übrige Spielstand
müssen gleich sein wie ohne Sichern. Gesichert wird je Startwert in Woche 40, 100 und 230, dazu mitten in einem Wahlkampf und gleich
nach einer Wahl, wenn die neue Regierung noch nicht im Amt ist.
Jeder Prozess hat seinen eigenen, zufälligen PYTHONHASHSEED, wie beim Spieler auch.
python3 tests/test_speichern_weiter.py [Startwerte, etwa 1,2,3]     etwa 8 Minuten"""
import sys, os, json, hashlib, subprocess, tempfile, time, warnings
warnings.filterwarnings("ignore"); HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HIER)
WEITER = 60

class Partie:
    """Klein, wie die Partie aus kern/api.py, nur zum Testen."""
    def __init__(self, s): self.s = s; self.spieler = [{"nr": 0, "partei": "Yesh Atid", "name": "Spieler 1"}]; self.am_zug = 0; self.optionen = {"sprache": "de"}; self.chef = s.politiker[0]

def stand(s):
    """Fingerabdruck des Spielstands. Mengen sortiert, Merker über Speicheradressen weggelassen."""
    import random, numpy as np
    def f(o, tief):
        if isinstance(o, (str, int, float, bool, type(None))): return repr(o)
        if isinstance(o, np.ndarray): return hashlib.sha256(o.tobytes()).hexdigest()
        if isinstance(o, random.Random): return repr(o.getstate())
        if id(o) in tief: return "Kreis"
        t = tief | {id(o)}
        if isinstance(o, dict): return "{" + ",".join(f(k, t) + ":" + f(v, t) for k, v in o.items()) + "}"
        if isinstance(o, (set, frozenset)): return "<" + ",".join(sorted(f(x, t) for x in o)) + ">"
        if isinstance(o, (list, tuple)): return "[" + ",".join(f(x, t) for x in o) + "]"
        if callable(o): return "Funktion " + o.__qualname__
        if hasattr(o, "__dict__"): return type(o).__name__ + f(vars(o), t)
        return repr(o)
    d = {k: hashlib.sha256(f(v, frozenset()).encode()).hexdigest()[:12] for k, v in vars(s).items() if k != "_reg_wk"}
    d["*"] = hashlib.sha256(repr((s.chronik, sorted(s.sitze.items()), s.regierung.get("kopf"), s.regierung.get("koalition"), s.zufall.getstate())).encode()).hexdigest()[:16]
    from kern import waehler as W
    d["*Wähler"] = hashlib.sha256(W.VG.tobytes() + repr(sorted(W.PARTEI_ASC.items())).encode()).hexdigest()[:16]
    return d

def druck(s): return hashlib.sha256(repr((s.chronik, sorted(s.sitze.items()), s.regierung.get("kopf"), s.regierung.get("koalition"), s.zufall.getstate())).encode()).hexdigest()[:16]
def ohne(k):
    from kern import spiel
    s = spiel.neues_spiel(k)
    for _ in range(260): spiel.woche(s)
    print(druck(s))

def lauf(k, ordner):
    from kern import spiel, speichern as SP
    SP.erlaube(Partie); s = spiel.neues_spiel(k); p = Partie(s); punkte = {}; soll = {}; wahlkampf = wahl = False; n = 0; abdruck = None
    def sichern(name):
        SP.sichern(p, os.path.join(ordner, f"{name}.ktspiel"), name); punkte[name] = n
    while n < 230 + WEITER or any(n < w + WEITER for w in punkte.values()):
        alt = sum(t.startswith("Knessetwahl") for _, t in s.chronik)
        spiel.woche(s); n += 1
        if n in (40, 100, 230): sichern(f"Woche {n}")
        if n == 6 and k == 1: sichern("Wahlkampf 6")
        tk = s.termine.get("knesset")
        if n > 20 and n <= 260 and not wahlkampf and getattr(s, "wk", None) and (tk - s.datum).days < 45: wahlkampf = True; sichern(f"Wahlkampf {n}")
        if n <= 270 and sum(t.startswith("Knessetwahl") for _, t in s.chronik) > alt and (n > 20 or not wahl) and s.regierung.get("ab") and s.regierung["ab"] > s.datum:
            if n > 20 or k == 1: wahl = n > 20; sichern(f"Regierungsbildung {n}")
        for name, w in punkte.items():
            if n == w + WEITER: soll[name] = stand(s)
        if n == 260: abdruck = druck(s)
    json.dump(dict(soll=soll, abdruck=abdruck), open(os.path.join(ordner, "soll.json"), "w"))

def weiter(ordner, name):
    from kern import spiel, speichern as SP
    SP.erlaube(Partie); p = SP.laden(os.path.join(ordner, f"{name}.ktspiel"))
    assert p.chef is p.s.politiker[0] and p.spieler[0]["partei"] == "Yesh Atid"
    for _ in range(WEITER): spiel.woche(p.s)
    ist = stand(p.s); soll = json.load(open(os.path.join(ordner, "soll.json")))["soll"][name]
    ab = [k for k in soll if soll[k] != ist.get(k)] + [k for k in ist if k not in soll]
    print("Abweichung " + ", ".join(ab) if ab else "gleich"); sys.exit(1 if ab else 0)

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "lauf": lauf(int(sys.argv[2]), sys.argv[3]); sys.exit(0)
    if len(sys.argv) > 2 and sys.argv[1] == "ohne": ohne(int(sys.argv[2])); sys.exit(0)
    if len(sys.argv) > 2 and sys.argv[1] == "weiter": weiter(sys.argv[2], sys.argv[3]); sys.exit(0)
    ok = True; UMG = {k: v for k, v in os.environ.items() if k != "PYTHONHASHSEED"}
    for k in [int(x) for x in (sys.argv[1] if len(sys.argv) > 1 else "1,2,3").split(",")]:
        with tempfile.TemporaryDirectory() as o:
            t = time.time(); subprocess.run([sys.executable, __file__, "lauf", str(k), o], check=True, env=UMG)
            d = json.load(open(os.path.join(o, "soll.json")))
            if k == 1:   # das Sichern selbst darf an der Rechnung nichts ändern, Vergleich mit einem Lauf ohne Sichern
                r = subprocess.run([sys.executable, __file__, "ohne", "1"], capture_output=True, text=True, env=UMG); g = r.stdout.strip() == d["abdruck"]; ok &= g
                print("Startwert 1, Rechnung mit Sichern dazwischen", "gleich wie ohne" if g else "ANDERS", flush=True)
            for name in d["soll"]:
                r = subprocess.run([sys.executable, __file__, "weiter", o, name], capture_output=True, text=True, env=UMG)
                ok &= r.returncode == 0; print("Startwert", k, name, r.stdout.strip() or r.stderr[-1500:], flush=True)
            print("Startwert", k, round(time.time() - t), "s", flush=True)
    print("bestanden" if ok else "NICHT bestanden"); sys.exit(0 if ok else 1)
