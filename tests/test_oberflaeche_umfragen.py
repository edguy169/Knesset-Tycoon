"""Jede Art eigener Umfrage zeigt ein Ergebnis, Gruppen der Partei passen ab dem Start zu den Mitgliedern, Wahlkampf bis zum Wahltag"""
import os, sys, tempfile, warnings
warnings.filterwarnings("ignore"); os.environ.setdefault("KNESSET_ORDNER", tempfile.mkdtemp()); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from oberflaeche.bruecke import Bruecke
G = {"name": "Merkaz Chadash", "kurz": "MC", "farbe": "#0099CC", "logo": "welle", "typ": "Personen", "ziele": ["Nationalreligiöse", "Traditionelle", "Russischsprachige"], "aussehen": {"frau": True}, "pos": {"W": 20, "R": 20, "S": 40, "F": 10, "N": 55},
     "chef": {"name": "Dana Peretz", "alter": 46, "milieu": "Nationalreligiöse", "anteil": "pragmatisch", "heimat": "Tel Aviv-Jaffa", "typ": "Überzeugter", "bek": 50}, "stufen": {"W": 2, "R": 2, "S": 2, "F": 1, "N": 3}}
def test_alles():
    b = Bruecke(); assert b.neu([{"gruendung": G}], {"kommunal": "ein_tag", "startwert": 7})["ok"]
    assert [x[0] for x in b.ansicht("Parteizentrale")["gruppen"]] == [x[0] for x in b.ansicht("Mitglieder")["zeilen"]] == ["Nationalreligiöse"]
    d = b.ansicht("Wahlkampf"); g = d["grenze"]; assert d["wochen"] == 11 and round(g) == 13700000
    assert b.ausfuehren("werbung_buchen", {"art": "plakat", "region": None, "wochen": "11"})["ok"]; d = b.ansicht("Wahlkampf")
    assert d["grenze"] == g and d["frei"] < g and d["plan"]["zeilen"][0]["alle"] == 11 and len(d["plan"]["wochen"]) == 11
    b._p.s.fin["Merkaz Chadash"]["mitglieder"] = {"Traditionelle": 2170.4, "Nationalreligiöse": 519.4, "Drusen": 1.4, "Ultraorthodoxe": .8}; d = b.ansicht("Mitglieder")
    assert all(sum(x[1:4]) == x[4] for x in d["zeilen"]) and sum(x[4] for x in d["zeilen"]) == d["gesamt"] == 2692 and sum(x[1] for x in b.ansicht("Parteizentrale")["gruppen"]) == 100
    b.zug_beenden(); b._p.s.fin["Merkaz Chadash"]["konto"] = 5e6
    for p in ({"stufe": "Wahlabsicht"}, {"stufe": "Wahlabsicht", "region": "Haifa"}, {"stufe": "Milieu", "milieu": "Drusen"}, {"stufe": "Detail", "milieu": "Traditionelle", "region": "Haifa"}, {"stufe": "Gesetz", "gesetz": "Zivilehe"}):
        r = b.ausfuehren("umfrage_bestellen", p); assert r["ok"], (p, r)
        e = b.ansicht("Umfragen")["ergebnis"]; assert e["zeilen"] or len(e["gesetz_zeilen"]) == 8, p; assert (e["mehr"] is not None) == (p["stufe"] == "Detail"), p
    assert b.ansicht("Milieus", {"milieu": "Traditionelle"})["umfrage"]["mehr"]["anteile"] and len(b.ansicht("Umfragen")["meine"]) == 5
if __name__ == "__main__": test_alles(); print("ok")
