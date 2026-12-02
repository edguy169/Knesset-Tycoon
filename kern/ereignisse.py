"""Historische Ereignisse 2015 bis 2019 im Modus historisch (Liste 2015 bis 2026). Innenpolitik ist nicht vorgegeben.
Stärken wie bei den roten Linien, 1 bewegt einen Wert um 5 Punkte, 2 um 15, 3 um 30."""
import datetime
from . import land as LD
D = datetime.date

def _gesetz_stufe(g):
    A = LD.A
    if g not in A.G or not A.G[g]["achsen"]: return None
    e = next(iter(A.G[g]["achsen"].values())); return e["start"]

def _republikaner(s): return s.status["washington"] == "Republikaner"
def _kein_frieden(s): return _gesetz_stufe("Friedensverhandlungen mit der Autonomiebehörde") != 0   # Option 0 ist ja

def atomabkommen(s):
    s.status["atomabkommen"] = True
    # schaltet das Gesetz Haltung zum Atomabkommen frei, der Computer nimmt die Option nächst am Ministerpräsidenten (Ü)
    import json, os, copy
    g = "Haltung zum Atomabkommen"
    if g not in LD.A.G:
        e = copy.deepcopy(json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "gesetze.json"), encoding="utf-8"))[g])
        kopf = (s.regierung.get("koalition") or ("Likud",))[0]
        ps = LD.A.POS[LD._V.HAUPT[kopf]]["S"]
        e["achsen"]["S"]["start"] = min(range(2), key=lambda i: abs(e["achsen"]["S"]["opts"][i][1] - ps))
        LD.A.G[g] = e; s.start_achsen[g] = {"S": e["achsen"]["S"]["start"]}
        s.melde(f"Haltung zum Atomabkommen: {e['achsen']['S']['opts'][e['achsen']['S']['start']][0]}")
    s.melde("Atomabkommen mit dem Iran")

def messerwelle(s):
    LD.reiz_bedrohung(s, "Judäa und Samaria", 25); s.melde("Welle von Messer- und Autoangriffen, Thema Todesstrafe für Terroristen")

def eu_kennzeichnung(s): LD.reiz_beziehung(s, "EU", -1); s.melde("EU kennzeichnet Siedlungswaren")

def us_wahl(s, sieger):
    s.status["washington_neu"] = sieger; s.melde(f"Wahl in den USA, Sieger {sieger}")
def us_amtswechsel(s):
    s.status["washington_amt"] = s.status.get("washington_amt", 0) + 1     # jede Amtseinführung zählt als neue Regierung
    if "washington_neu" in s.status: s.status["washington"] = s.status.pop("washington_neu")

def res2334(s): LD.reiz_beziehung(s, "EU", -1); s.melde("Resolution 2334 im Sicherheitsrat, Thema Siedlungen")

def tempelberg(s):
    LD._anschlag_aerger(s, 20, "Judäa und Samaria"); LD.reiz_beziehung(s, "Ägypten und Jordanien", -1)
    s.melde("Krise um Metalldetektoren am Tempelberg")

def jerusalem(s, text):
    LD.reiz_beziehung(s, "USA", 1); LD.reiz_bedrohung(s, "Judäa und Samaria", 5); LD.reiz_beziehung(s, "Autonomiebehörde", -1)
    s.melde(text)

def marsch(s): LD.reiz_bedrohung(s, "Hamas", 15); s.melde("Marsch der Rückkehr an der Grenze zu Gaza")
def golan(s): LD.reiz_beziehung(s, "USA", 1); s.melde("USA erkennen den Golan als israelisch an")

LISTE = [
    (D(2015, 7, 14), lambda s: True, atomabkommen),
    (D(2015, 9, 30), lambda s: True, lambda s: s.melde("Russland greift in Syrien ein")),
    (D(2015, 10, 1), lambda s: LD.bedrohung(s, "Judäa und Samaria") >= 30, messerwelle),
    (D(2015, 11, 11), lambda s: True, eu_kennzeichnung),                       # Bedingung kein Baustopp, einen Baustopp gibt es im Spiel noch nicht
    (D(2016, 11, 8), lambda s: True, lambda s: us_wahl(s, "Republikaner")),
    (D(2016, 12, 23), lambda s: not _republikaner(s) and _kein_frieden(s), res2334),
    (D(2017, 1, 20), lambda s: True, us_amtswechsel),
    (D(2017, 7, 14), lambda s: LD.bedrohung(s, "Judäa und Samaria") >= 30, tempelberg),
    (D(2017, 12, 6), _republikaner, lambda s: jerusalem(s, "USA erkennen Jerusalem als Hauptstadt an")),
    (D(2018, 3, 30), lambda s: _gesetz_stufe("Abriegelung von Gaza") not in (None, 0), marsch),
    (D(2018, 5, 14), _republikaner, lambda s: jerusalem(s, "US-Botschaft zieht nach Jerusalem")),
    (D(2019, 3, 25), _republikaner, golan),
]

def woche(s, rnd):
    zufall(s, rnd)
    ende = s.datum + datetime.timedelta(days=6)
    for d, bed, wirk in LISTE:
        if s.datum <= d <= ende and bed(s): wirk(s)
    # Ausstieg der USA aus dem Atomabkommen über die Zufallsregel, nur unter Republikanern
    if s.status["atomabkommen"] and _republikaner(s):
        st = _gesetz_stufe("Haltung zum Atomabkommen")
        p = 0.6 if st == 0 else 0.3          # bekämpfen verdoppelt die Chance (S)
        if rnd.random() < 1 - (1 - p) ** (1 / 52):
            s.status["atomabkommen"] = False; s.melde("USA steigen aus dem Atomabkommen aus")


# ---- Zufallsereignisse (Strömungen und Ereignisse, Schritt 9c) ----
def zufall(s, rnd):
    L = s.land
    for name, wert in (("Weltwirtschaft Talfahrt", -0.5), ("Weltwirtschaft Aufwind", 0.5), ("Weltwirtschaft Krise", -4.0), ("Weltwirtschaft Boom", 2.0)):
        if rnd.random() < 1 / 400:
            L["welt"] += wert; s.melde(name)
    if rnd.random() < 1 / 180:
        koal = s.regierung.get("koalition") or ()
        if koal:
            p = LD._V.HAUPT[koal[0]]; g = "Friedensverhandlungen mit der Autonomiebehörde"
            will = LD.A.haltung(p, g)
            e = LD.A.G[g]["achsen"]["S"]
            if e["start"] == 1 and will == -1:           # die Partei des Ministerpräsidenten will Richtung ja (Option 0)
                e["start"] = 0; s.melde("Friedensinitiative von außen, die Regierung nimmt Verhandlungen auf")
            else:
                LD.reiz_beziehung(s, "USA", -1); s.melde("Friedensinitiative von außen, die Regierung lehnt ab")
    if rnd.random() < 1 / 400 and not getattr(s, "welle", None):
        x = rnd.random(); g = 250 if x < 0.6 else (800 if x < 0.9 else 2500)
        s.welle = {"bis": s.datum + datetime.timedelta(days=365), "monat": g}
        s.melde(f"Einwanderungswelle, {g} im Monat für ein Jahr")
    if getattr(s, "welle", None) and s.datum >= s.welle["bis"]: s.welle = None
    if rnd.random() < 1 / 26:
        from . import themen
        kand = [g for g in LD.A.G if LD.A.G[g]["achsen"] and next(iter(LD.A.G[g]["achsen"])) in ("R", "F")]
        g = "Wehrdienst für Ultraorthodoxe" if "Wehrdienst für Ultraorthodoxe" in kand and rnd.random() < 0.5 else rnd.choice(kand)
        s.melde("Urteil des Höchstgerichts"); themen.setze_thema(s, g, "Urteil", 4)
