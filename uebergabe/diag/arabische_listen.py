"""Gegenproben DZ: wie laufen die arabischen Listen in den Verlaufsläufen.

Aufruf: python3 uebergabe/diag/arabische_listen.py ORDNER [ORDNER ...]
Liest anteile_wahl je Lauf. Zählt je Ordner
  zerfall       Läufe, in denen die arabischen Parteien nach einer gemeinsamen Liste getrennt antreten
  wieder        davon Läufe, in denen sie danach wieder gemeinsam antreten
  raam_2021     Läufe mit einer Wahl 2020 bis 2022, in der Ra'am ohne Hadash antritt
  raam_2026_weg Läufe, in denen Ra'am bei der letzten Wahl ab 2025 unter der Hürde bleibt
  raam_allein   Läufe, in denen Ra'am ab 2019 einmal allein antritt
  listen        mittlere Zahl arabischer Listen je Wahl ab 2019
"""
import glob, json, os, sys

ARAB = ("Hadash", "Balad", "Ra'am", "Ta'al")
HUERDE = 3.25


def teile(name):
    if name == "Vereinte Liste":
        return set(ARAB)
    return {t for t in name.split("+") if t in ARAB}


def auswerten(ordner):
    z = {"laeufe": 0, "zerfall": 0, "wieder": 0, "raam_2021": 0, "raam_2026_weg": 0, "raam_2026": 0, "raam_allein": 0}
    listen = []
    for f in sorted(glob.glob(os.path.join(ordner, "*.json"))):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        if "anteile_wahl" not in d:
            continue
        z["laeufe"] += 1
        vorher_gemeinsam = None
        zerfallen = False
        wieder = False
        r21 = False
        allein = False
        letzte = None
        for datum, ant in d["anteile_wahl"]:
            gruppen = [(n, teile(n), a) for n, a in ant.items() if teile(n)]
            gemeinsam = len(gruppen) == 1
            if datum >= "2019":
                listen.append(len(gruppen))
            if vorher_gemeinsam is True and not gemeinsam:
                zerfallen = True
            elif zerfallen and gemeinsam:
                wieder = True
            vorher_gemeinsam = gemeinsam
            for n, t, a in gruppen:
                if "Ra'am" in t and "Hadash" not in t and "2020" <= datum[:4] <= "2022":
                    r21 = True
                if t == {"Ra'am"} and datum >= "2019":
                    allein = True
            if datum[:4] >= "2025":
                letzte = gruppen
        z["zerfall"] += zerfallen
        z["wieder"] += wieder
        z["raam_2021"] += r21
        z["raam_allein"] += allein
        if letzte is not None:
            z["raam_2026"] += 1
            for n, t, a in letzte:
                if "Ra'am" in t and a < HUERDE:
                    z["raam_2026_weg"] += 1
    z["listen"] = round(sum(listen) / max(len(listen), 1), 2)
    return z


if __name__ == "__main__":
    for o in sys.argv[1:]:
        print(os.path.basename(o.rstrip("/")), auswerten(o))
