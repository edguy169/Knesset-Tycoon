"""Datei der Spielstände. Fehler bei fremden, kaputten und zu neuen Dateien, kein fremder Code, das laufende Spiel bleibt bei einem
Fehler heil, Liste, Löschen, gemeinsame Objekte, Funktionen im Spielstand, zweites Spiel im selben Prozess. Etwa 1 Minute."""
import sys, os, json, zipfile, tempfile, hashlib, datetime, pickle, warnings
warnings.filterwarnings("ignore"); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kern import spiel, speichern as SP, ereignisse, waehler
from test_speichern_weiter import stand
class Partie: pass
SP.erlaube(Partie)
def partie(k):
    p = Partie(); p.s = spiel.neues_spiel(k); p.spieler = [{"nr": 0, "partei": "Likud", "name": "A"}, {"nr": 1, "partei": "Meretz", "name": "B"}]; p.am_zug = 1; p.optionen = {}; return p
def fehler(pfad):
    try: SP.laden(pfad)
    except SP.SpielstandFehler as e: assert e.text("de") and e.text("en") != e.text("de"); return e.grund
    return None
def umbauen(alt, neu, aendern):
    with zipfile.ZipFile(alt) as z: d = {n: z.read(n) for n in z.namelist()}
    k = json.loads(d["kopf.json"]); n = json.loads(d["netz.json"]); aendern(k, n)
    d["netz.json"] = SP._json(n); k["pruefsumme"]["netz"] = hashlib.sha256(d["netz.json"]).hexdigest(); d["kopf.json"] = SP._json(k)
    with zipfile.ZipFile(neu, "w") as z:
        for a, b in d.items(): z.writestr(a, b)

with tempfile.TemporaryDirectory() as o:
    a = os.path.join(o, "a.ktspiel"); b = os.path.join(o, "b.ktspiel"); w = os.path.join(o, "x.ktspiel")
    # ein neues Spiel in einem Prozess, in dem schon gespielt wurde, geht nach dem Laden so weiter wie ohne
    p = partie(1)
    for _ in range(12): spiel.woche(p.s)
    p.s.__dict__.setdefault("extra_ereignisse", []).append((datetime.date(2030, 1, 1), next(c for c in [lambda s: True]), ereignisse.oktober7))
    try: SP.sichern(p, a); raise SystemExit("eine Funktion aus dem Test darf nicht mitgesichert werden")
    except SP.SpielstandFehler as e: assert e.grund == "nicht_sicherbar" and not os.path.exists(a)
    # die echte Stelle, ein innerer Ausdruck in ereignisse.oktober7
    import types
    innen = next(c for c in ereignisse.oktober7.__code__.co_consts if isinstance(c, types.CodeType) and c.co_name == "<lambda>")
    f = types.FunctionType(innen, vars(ereignisse)); p.s.extra_ereignisse[-1] = (datetime.date(2030, 1, 1), f, ereignisse.oktober7)
    p.gleich = p.s.politiker[3]; vor = stand(p.s); parteien = waehler.PARTEIEN
    SP.sichern(p, a, "Mein Spiel"); assert stand(p.s) == vor
    for _ in range(8): spiel.woche(p.s)
    soll = stand(p.s)
    q = partie(2)
    for _ in range(12): spiel.woche(q.s)
    SP.sichern(q, b, "Zweites"); heil = stand(q.s)
    # Fehler, das laufende Spiel q bleibt heil
    assert fehler(os.path.join(o, "gibtsnicht.ktspiel")) == "fehlt"
    open(w, "wb").write(b""); assert fehler(w) == "kein_spielstand"
    open(w, "wb").write(pickle.dumps({"a": 1})); assert fehler(w) == "kein_spielstand"
    with zipfile.ZipFile(w, "w") as z: z.writestr("foto.txt", "x")
    assert fehler(w) == "kein_spielstand"
    r = open(a, "rb").read()
    open(w, "wb").write(r[:len(r) // 2]); assert fehler(w) == "kaputt"
    for ort in (len(r) // 3, len(r) // 2, len(r) * 3 // 4):
        x = bytearray(r); x[ort] ^= 0xFF; open(w, "wb").write(x); assert fehler(w) == "kaputt", ort
    umbauen(a, w, lambda k, n: k.update(version=SP.VERSION + 1)); assert fehler(w) == "zu_neu"
    umbauen(a, w, lambda k, n: k.update(schalter={"KT_AN": "etwas"})); assert fehler(w) == "schalter"
    # fremder Code, Klassen und Funktionen außerhalb des Spiels werden nicht einmal geladen
    for boese in (["I", "subprocess", "Popen", [0]], ["I", "kern.spiel", "os", [0]], ["FN", "os", "system", [], "x", [], None], ["DD", ["fn", "os", "system"]]):
        umbauen(a, w, lambda k, n: n["objekte"].__setitem__(n["partie"][0], boese)); assert fehler(w) == "kaputt", boese
    umbauen(a, w, lambda k, n: n["objekte"].__setitem__(5, ["D", 1])); assert fehler(w) == "kaputt"
    assert stand(q.s) == heil, "ein Fehler beim Laden hat das laufende Spiel verändert"
    # Liste und Löschen
    l = SP.liste(o); d = {os.path.basename(x["pfad"]): x for x in l}
    assert d["a.ktspiel"]["titel"] == "Mein Spiel" and d["a.ktspiel"]["partei"] == "Meretz" and d["a.ktspiel"]["datum"] == "2015-03-30" and d["a.ktspiel"]["fehler"] is None, d["a.ktspiel"]
    open(w, "wb").write(b"PKkaputt"); assert {os.path.basename(x["pfad"]): x for x in SP.liste(o)}["x.ktspiel"]["fehler"] == "kaputt"
    SP.loeschen(w); assert len(SP.liste(o)) == 2
    # Laden in einem Prozess, in dem inzwischen ein anderes Spiel läuft
    n = SP.laden(a)
    assert n.gleich is n.s.politiker[3] and n.s.extra_ereignisse[-1][2] is ereignisse.oktober7 and n.s.extra_ereignisse[-1][1](None) is True
    assert waehler.PARTEIEN is parteien and sys.modules["kern.modell"].PARTEIEN is parteien and spiel._S_AKT[0] is n.s
    for _ in range(8): spiel.woche(n.s)
    ist = stand(n.s); assert ist == soll, [k for k in soll if soll[k] != ist.get(k)]
    # Bündel im Arbeitsspeicher
    m = SP.merken(n); v = stand(n.s); spiel.woche(n.s); assert stand(n.s) != v
    n = SP.zurueck(m); assert stand(n.s) == v
print("ok")
