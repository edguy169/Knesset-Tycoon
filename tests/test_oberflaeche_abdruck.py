"""Ansehen darf die Rechnung nicht ändern. Rechnet wie tests/abdruck.py, ruft unterwegs aber alle Ansichten für wechselnde Parteien auf,
prüft dazu Knöpfe und schreibt die Verläufe mit. Der Fingerabdruck muss gleich bleiben. python3 tests/test_oberflaeche_abdruck.py [Wochen]
Danach die Sprachdateien, jeder Schlüssel steht auf Deutsch und Englisch mit denselben Platzhaltern da."""
import hashlib, json, os, re, sys, tempfile, time, warnings
if __name__ == "__main__" and os.environ.get("PYTHONHASHSEED") != "0":
    os.environ["PYTHONHASHSEED"] = "0"; os.execv(sys.executable, [sys.executable] + sys.argv)
warnings.filterwarnings("ignore"); HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HIER))
os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp(prefix="knesset_"))
ROLLEN = [None, "Likud", "Yesh Atid", "Kulanu", "Awoda", "Shas", "Hadash", "Meretz"]
def rechne(start, wochen, alle=5):
    from kern import spiel, speichern
    speichern.frisch()   # wie Partie.neu, ohne das startet das zweite Spiel eines Prozesses nicht wie das erste
    from oberflaeche import ansichten as X, attrappe
    from oberflaeche.bruecke import Bruecke, mitschrift
    b = Bruecke(attrappe.Partie()); p = b._p; p.optionen = {"ereignisse": "historisch", "kommunal": "ein_tag", "sprache": "de"}; p.s = s = spiel.neues_spiel(start); fehler = []
    def schau(w):
        for i, r in enumerate(ROLLEN if w in (0, wochen) else [ROLLEN[(w // alle) % len(ROLLEN)], ROLLEN[(w // alle + 3) % len(ROLLEN)]]):
            p.spieler = [{"nr": 0, "partei": r, "name": "Spieler 1"}] if r else []; p.am_zug = 0 if r else None; p.optionen["sprache"] = b._e["sprache"] = "en" if (w // alle + i) % 2 else "de"
            for n in X.SEITEN:
                try: json.dumps(b.ansicht(n, {}), allow_nan=False)
                except Exception as e: fehler.append((w, r, n, repr(e)))
    schau(0)
    for w in range(1, wochen + 1):
        spiel.woche(s); mitschrift(p)
        if w % alle == 0 or w == wochen: schau(w)
    x = repr((s.chronik, sorted(s.sitze.items()), s.regierung.get("kopf"), s.regierung.get("koalition"), s.zufall.random()))
    return hashlib.sha256(x.encode()).hexdigest()[:16], fehler
def test_ansehen_aendert_nichts(wochen=60):
    import subprocess
    if os.environ.get("PYTHONHASHSEED") != "0":   # unter pytest in einem eigenen Prozess mit fester Reihenfolge
        r = subprocess.run([sys.executable, os.path.abspath(__file__), str(wochen)], env={**os.environ, "PYTHONHASHSEED": "0"}, capture_output=True, text=True); assert r.returncode == 0, r.stdout[-3000:] + r.stderr[-2000:]; return
    soll = json.load(open(os.path.join(HIER, "abdruck.json")))
    for k in (1, 2):
        t = time.time(); h, f = rechne(k, wochen); key = f"{k}/{wochen}"; print(key, h, "gleich" if soll.get(key) == h else "ANDERS", f"{time.time() - t:.0f} s", *f[:10], sep="  ", flush=True)
        assert not f, f[:10]; assert soll.get(key) == h, key
def test_sprachen():
    O = os.path.join(os.path.dirname(HIER), "oberflaeche", "sprache"); de, en = (json.load(open(os.path.join(O, n + ".json"), encoding="utf-8")) for n in ("de", "en")); ph = lambda x: sorted(set(re.findall(r"\{\w+\}", x)))
    assert set(de) == set(en), sorted(set(de) ^ set(en))[:20]
    anders = [k for k in de if ph(de[k]) != ph(en[k])]; assert not anders, anders[:20]
    strich = [k for k in de if re.search(r" [–—-] ", de[k]) or re.search(r": \S", de[k])]; assert not strich, strich[:20]
if __name__ == "__main__":
    test_sprachen(); print("Sprachdateien gut"); test_ansehen_aendert_nichts(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
