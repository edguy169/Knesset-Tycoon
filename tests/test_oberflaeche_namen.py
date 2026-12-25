"""Hebräische Parteinamen im Gründungsfenster, Grammatik an festen Beispielen, der Würfel liefert nie einen vergebenen Namen"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from oberflaeche import hebraeisch as H, namen as N
SOLL = {"Neue Mitte": "Merkaz Chadash", "Die neue Mitte": "HaMerkaz HaChadash", "Friedenspartei": "Mifleget HaShalom", "Neue Bewegung der Hoffnung": "Tnuat HaTikva HaChadasha", "Unser Land": "Artzeinu",
        "Freiheit und Gerechtigkeit": "Cherut VeTzedek", "Starkes Israel": "Yisrael Chazak", "Voice of the People": "Kol HaAm", "Die Grünen": "HaYerukim", "Blau Weiß": "Kachol Lavan", "Partei der neuen Mitte": "Mifleget HaMerkaz HaChadash"}
def test_namen():
    for d, h in SOLL.items(): assert H.uebersetzen(d) == {"ok": True, "name": h, "fehlt": []}, (d, H.uebersetzen(d))
    assert H.uebersetzen("Pascal Partei") == {"ok": False, "name": "", "fehlt": ["pascal"]} and not H.uebersetzen("  ")["ok"]
    r = random.Random(1); weg = {x.lower() for x in N.PARTEI.values()}
    for _ in range(3000):
        x = H.wuerfeln(N.PARTEI.values(), r); assert x["name"].lower() not in weg and 2 <= len(x["name"]) <= 28 and x["bedeutung"]["en"], x
def test_personen():
    r = random.Random(2); L = N._AZ.N["personennamen"]
    for m, pool in L.items():
        for frau in (True, False):
            for _ in range(500):
                x = N.person_wuerfeln(m, frau, ["Dana Peretz"], r); v, n = x.split(" ", 1)
                assert n in pool["nach"] and v in (pool["f" if frau else "m"] or L["Traditionelle"]["f"]) and x.lower() not in N._start_namen() and x != "Dana Peretz"
if __name__ == "__main__": test_namen(); test_personen(); print("ok")
