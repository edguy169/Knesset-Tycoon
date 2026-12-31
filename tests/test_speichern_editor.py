"""Editor. Lesen, ändern, prüfen, ablegen, wieder lesen und mit dem Szenario spielen. Jede Änderung muss im Spiel ankommen, daten/ bleibt
unverändert, danach geht das Szenario 2015 wieder genau wie vorher. Etwa 2 Minuten."""
import sys, os, hashlib, json, tempfile, warnings
warnings.filterwarnings("ignore"); HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HIER)
from kern import editor as ED, spiel, speichern as SP, anzeige as AZ
class Partie: pass
SP.erlaube(Partie); SP.urzustand_merken()
def dateien(): return {n: hashlib.sha256(open(os.path.join(HIER, "daten", n), "rb").read()).hexdigest() for n in os.listdir(os.path.join(HIER, "daten"))}
def druck(s): return hashlib.sha256(repr((s.chronik, sorted(s.sitze.items()), s.zufall.getstate())).encode()).hexdigest()
def lauf(s, n):
    for _ in range(n): spiel.woche(s)
def bauen():
    import kern.spiel as S
    p = Partie(); p.s = S.neues_spiel(1); p.spieler = []; p.am_zug = None; return p
vor = dateien(); s = spiel.neues_spiel(1); lauf(s, 20); soll = druck(s)
E = ED.neu("Mein Szenario"); assert ED.pruefen(E) == [] and ED.daten(E)["parteien"] == ED.basis()["parteien"]
b = ED.basis(); assert len(b["parteien"]) == 18 and len(b["milieus"]) == 8 and b["parteien"]["Likud"]["chef"] == "Benjamin Netanyahu" and b["sperrklausel"] == {"knesset": 3, "stadtraete": 0.75}

# falsche Werte kommen nicht hinein
for a, g in ((("parteien", "Likud", "typ", "Quatsch"), "auswahl"), (("parteien", "Gibt es nicht", "typ", "Programm"), "unbekannt"), (("parteien", "Likud", "position.S", 120), "zu_gross"), (("parteien", "Likud", "position.S", "viel"), "keine_zahl"),
             (("parteien", "Likud", "position.Q", 1), "unbekannt"), (("politiker", "Yair Lapid", "jahrgang", 2010), "zu_gross"), (("politiker", "Yair Lapid", "name", "  "), "leer"), (("milieus", "Drusen", "spannen.S", [50, 10]), "spanne"),
             (("milieus", "Drusen", "kerninteressen", [["Zivilehe", -1]]), "richtung_vergeben"), (("gesetze", "Zivilehe", "stufe", 7), "zu_gross"), (("beziehungen", "milieus", "Drusen|Drusen", 1), "unbekannt"), (("sperrklausel", "knesset", None, 9), "zu_gross")):
    assert ED.aendern(E, *a) == {"ok": False, "grund": g}, (a, ED.aendern(E, *a))
assert E["aenderungen"] == {}

# Widersprüche meldet erst die Prüfung im Ganzen
W = ED.neu("Widerspruch")
for a in (("politiker", "Yair Lapid", "partei", "Likud"), ("milieus", "Drusen", "gewichte.S", 60), ("parteien", "Kulanu", "typ", "Brücke"), ("parteien", "Kulanu", "zielmilieus", ["Säkulares Zentrum", "Arabische Bürger"]), ("politiker", "Ofer Shelah", "name", "Boaz Nachmani"),
          ("milieus", "Russischsprachige", "kerninteressen", [["Zivilehe", 1]])): assert ED.aendern(W, *a)["ok"], a
g = {x["grund"] for x in ED.pruefen(W)}; assert g == {"chef_fehlt", "summe_100", "ziele_verfeindet", "doppelt", "ohne_milieu"}, g
try: ED.starten(W, bauen); raise SystemExit("unspielbar und doch gestartet")
except ED.SzenarioFehler as e: assert e.grund == "nicht_spielbar" and e.probleme and e.text("en")

# alles einmal ändern
for a in (("parteien", "Yesh Atid", "typ", "Programm"), ("parteien", "Yesh Atid", "chef", "Yael German"), ("parteien", "Yesh Atid", "position.S", -20), ("parteien", "Yesh Atid", "stufen.S", 3), ("parteien", "Yesh Atid", "zielmilieus", ["Säkulares Zentrum", "Russischsprachige"]),
          ("parteien", "Yesh Atid", "mitglieder", 20000), ("parteien", "Yesh Atid", "wunschressort", "Justiz"), ("parteien", "Yesh Atid", "name", "Atid Acher"), ("parteien", "Ra'am", "rat", True), ("parteien", "UTJ", "rat", False), ("parteien", "Awoda", "chef", "Shelly Yachimovich"),
          ("politiker", "Ofer Shelah", "partei", "Awoda"), ("politiker", "Yael German", "name", "Tamar Weiss"), ("politiker", "Yael German", "bek", 88), ("politiker", "Yael German", "heimat", "Haifa"), ("politiker", "Yael German", "jahrgang", 1970), ("politiker", "Isaac Herzog", "bel", 30),
          ("politiker", "Yael German", "milieu", "Russischsprachige"), ("politiker", "Yael German", "typ", "Volkstribun"), ("politiker", "Yael German", "anteil", "kompromisslos"), ("politiker", "Yael German", "position.W", 40),
          ("milieus", "Drusen", "spannen.S", [0, 50]), ("milieus", "Drusen", "gewichte.S", 30), ("milieus", "Drusen", "gewichte.N", 20), ("milieus", "Traditionelle", "anteile.prag", 0.5), ("milieus", "Traditionelle", "anteile.prinz", 0.37),
          ("milieus", "Säkulares Zentrum", "kerninteressen", [["Zivilehe", 1], ["Öffentlicher Verkehr am Schabbat", 1], ["Richterwahl und Gerichte", -1]]), ("milieus", "Säkulare Peripherie", "kerninteressen", [["Wohnungsbau", 1], ["Kindergeld", 1]]), ("gesetze", "Zivilehe", "stufe", 0), ("gesetze", "Mindestlohn", "stufe", 3), ("gesetze", "Zuweisungen an die Städte", "stufe", 2),
          ("beziehungen", "milieus", "Säkulares Zentrum|Ultraorthodoxe", 1), ("beziehungen", "parteien", "Yesh Atid|Likud", -90), ("sperrklausel", "knesset", None, 1), ("sperrklausel", "stadtraete", None, 0.5)):
    r = ED.aendern(E, *a); assert r["ok"], (a, r)
pr = [x for x in ED.pruefen(E) if x["grund"] == "ohne_milieu"]   # Aufsicht über die Medien hat jetzt kein Milieu mehr
assert [x["feld"] for x in pr] == ["Staatliche Aufsicht über öffentliche Medien"], ED.pruefen(E)
assert ED.aendern(E, "milieus", "Drusen", "kerninteressen", [["Staatliche Aufsicht über öffentliche Medien", -1], ["Nationalstaatsgesetz", -1], ["Bebauungspläne für arabische und drusische Orte", 1]])["ok"] and ED.pruefen(E) == [], ED.pruefen(E)
with tempfile.TemporaryDirectory() as o:
    p = ED.ablegen(E, o); assert ED.lesen(p)["aenderungen"] == json.loads(json.dumps(E["aenderungen"])); E = ED.lesen(p)
    for n in ("2015", "Szenario 2015"):
        try: ED.ablegen(ED.neu(n), o); raise SystemExit("2015 überschrieben")
        except ED.SzenarioFehler as e: assert e.grund == "geschuetzt"
    open(os.path.join(o, "kaputt" + ED.ENDUNG), "w").write("{"); l = {x["name"]: x["fehler"] for x in ED.liste(o)}; assert l == {"2015": None, "Mein Szenario": None, "kaputt": "kaputt"}, l
    ED.loeschen(p); assert len(ED.liste(o)) == 2
    spielstand = os.path.join(o, "a.ktspiel")
    lage = druck(s); assert lage == soll   # das laufende Spiel ist noch unberührt
    q = ED.starten(E, bauen); s2 = q.s
    m = sys.modules; A, V, MM, WM = m["abgeleitet"], m["vtest"], m["kern.modell"], m["kern.waehler"]; from kern import sitze, kommunal, politiker as PO
    c = PO.chef(s2, "Yesh Atid"); assert c["name"] == "Yael German" and c["bek"] == 88 and c["heimat"] == "Haifa" and c["typ"] == "Volkstribun" and c["pos"]["W"] == 40 and not PO.person(s2, "Yair Lapid")["chef"]
    assert PO.chef(s2, "Awoda")["name"] == "Shelly Yachimovich" and PO.person(s2, "Isaac Herzog")["bel_m"]["Drusen"] < -20 and PO.person(s2, "Ofer Shelah")["partei"] == "Awoda" and V.CH["YA"]["name"] == "Yael German"
    assert A.POS["Yesh Atid"]["S"] == -20 and WM.M.D["positionen"]["Yesh Atid"]["S"] == -20 and A.TYP["Yesh Atid"] == "Programm" and A.ST["Yesh Atid"]["S"] == 3 and MM.ZIELMILIEUS["Yesh Atid"] == ["Säkulares Zentrum", "Russischsprachige"] == A.ZIEL["Yesh Atid"]
    assert abs(sum(s2.fin["Yesh Atid"]["mitglieder"].values()) - 20000) < 50 and A.wunschressorts("Yesh Atid")[0][0] == "Justiz" and s2.rat == {"Shas", "Ra'am"}
    assert WM.M.D["spannen"]["Drusen"]["S"][:2] == [0, 50] and WM.M.D["anteile"]["Traditionelle"]["prag"] == 0.5 and "Säkulares Zentrum" in A.KI_MIL["Zivilehe"][0] and A.KI_MIL["Kindergeld"][0] == ["Ultraorthodoxe", "Säkulare Peripherie"]
    assert A.G["Zivilehe"]["achsen"]["R"]["start"] == 0 and m["kern.land"].stufen(s2, "Mindestlohn") == 3 and m["kern.land"].stufen(s2, "Zuweisungen an die Städte") == 2 and sitze.HUERDE == 0.015 == m["block3"].HUERDE / 100 and kommunal.HUERDE_RAT == 0.5
    assert MM.VERHAELTNIS[("Säkulares Zentrum", "Ultraorthodoxe")] == 1 and abs(V.BW[("YA", "Likud")] + 90) < 1e-6
    assert AZ.partei("Yesh Atid") == "Atid Acher" and AZ.politiker("Yael German") == "Tamar Weiss" and AZ.politiker("Yair Lapid") == "Yoav Linder" and s2.szenario == "Mein Szenario"
    lauf(s2, 12); erg = {L: n for L, n in s2.sitze.items() if n}; assert sum(erg.values()) == 120
    SP.sichern(q, spielstand); lauf(s2, 60); d2 = druck(s2)
    q = SP.laden(spielstand); lauf(q.s, 60); assert druck(q.s) == d2 and AZ.partei("Yesh Atid") == "Atid Acher"
# das Dict der Oberfläche, Pfad und Wert
with tempfile.TemporaryDirectory() as o:
    r = ED.sichern_pfade({"gesetz/Sperrklausel": "2", "gesetz/Berufsarmee": "1", "gesetz/Zivilehe": "1", "partei/Yesh Atid/pos/S": 30, "partei/Yesh Atid/stufe/N": "3", "partei/Yesh Atid/ziel1": "Russischsprachige", "partei/Likud/wunsch0": "Justiz",
                          "politiker/Yair Lapid/heimat": "Restregion Haifa", "politiker/Benny Gantz/partei": "Likud", "politiker/Yael German/partei": "", "milieu/Drusen/von/S": -10, "milieu/Drusen/gewicht/S": 20, "milieu/Drusen/gewicht/N": 30,
                          "milieu/Traditionelle/ki/Zivilehe": "-1", "milieu/Drusen/anteil/prag": 50, "milieu/Drusen/anteil/prinz": 40, "rel/Drusen/Ultraorthodoxe": "-1", "beziehung/Yesh Atid/Likud": 40, "rat/huerde": 60}, o)
    assert r["ok"], r; x = ED.lesen(r["pfad"])["aenderungen"]
    assert x["sperrklausel"] == {"knesset": 2, "stadtraete": 0.6} and x["gesetze"] == {"Berufsarmee": {"stufe": 0}, "Zivilehe": {"stufe": 1}} and x["politiker"]["Yair Lapid"]["heimat"] == "Karmel" and x["politiker"]["Yael German"]["partei"] is None
    assert x["parteien"]["Yesh Atid"]["zielmilieus"] == ["Säkulares Zentrum", "Russischsprachige"] and x["milieus"]["Drusen"]["spannen"]["S"] == [-10, 90] and ["Zivilehe", 1] in x["milieus"]["Traditionelle"]["kerninteressen"] and x["milieus"]["Drusen"]["anteile"] == {"prag": 0.5, "prinz": 0.4}
    r = ED.sichern_pfade({"partei/Likud/wunsch1": "Justiz", "partei/Nix/typ": "Programm", "politiker/Yair Lapid/bek": 400}, o); assert not r["ok"] and [p["grund"] for p in r["probleme"]] == ["nur_ein_wunschressort", "unbekannt", "zu_gross"], r
# danach wieder 2015
SP.frisch(); s = spiel.neues_spiel(1); lauf(s, 20); assert druck(s) == soll, "nach dem Szenario geht 2015 nicht mehr wie vorher"
assert AZ.partei("Yesh Atid") == "Yesh Machar" and dateien() == vor
print("ok", erg)
