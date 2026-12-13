"""Auswertung des Verlaufstests gegen die echten Werte. Bestanden heißt, der echte Wert liegt in den mittleren 80 % der Läufe."""
import json, glob, sys
ECHT = {"2015": dict(rechts=51, arabisch=13, likud=30, haredim=13), "2019a": dict(rechts=56, arabisch=10, likud=35, haredim=16),
        "2019b": dict(rechts=55, arabisch=13, likud=32, haredim=16), "2020": dict(rechts=58, arabisch=15, likud=36, haredim=16),
        "2021": dict(rechts=52, arabisch=10, likud=30, haredim=16), "2022": dict(rechts=64, arabisch=10, likud=32, haredim=18),
        "2026": dict(rechts=53, arabisch=19, likud=27)}
import os
ORDNER = os.environ.get("VERLAUF_ORDNER", "/tmp/verlauf")   # Folgeauftrag zu v36, Punkt 7, wie in lauf.py (Großlauf auf Windows)
_DATEIEN = sorted(glob.glob(os.path.join(ORDNER, "*.json")))
R = [json.load(open(f, encoding="utf-8")) for f in _DATEIEN]
LAUF = [os.path.splitext(os.path.basename(f))[0] for f in _DATEIEN]
def q(v, p):
    v = sorted(v); i = (len(v) - 1) * p; lo = int(i); return v[lo] + (v[min(lo + 1, len(v) - 1)] - v[lo]) * (i - lo)
print(f"{len(R)} Läufe")
if all("rechenzeit" in r for r in R):
    import os
    _df = os.path.join(ORDNER, "dauer.txt")
    dauer = open(_df).read().strip() if os.path.exists(_df) else "?"
    print(f"Dauer {dauer} s auf der Uhr, Rechenzeit aller Läufe zusammen {sum(r['rechenzeit'] for r in R):.0f} s (bei 2 Prozessen ohne fremde Last etwa das Doppelte der Uhr), längster Lauf {max(r['rechenzeit'] for r in R):.0f} s")
# Verglichen wird die Wahlabsicht, als wäre am echten Wahltag Wahl (mit dem Bonus für das Amt des Regierungschefs). Die Spalte
# Umfrage zeigt daneben die Mitte der aufrichtigen Umfrage zwischen den Wahlen
nein = 0
for t, e in ECHT.items():
    for k, echt in e.items():
        v = [r[t].get("wahl", r[t])[k] for r in R if t in r]; u = [r[t][k] for r in R if t in r]
        if not v: continue
        lo, mi, hi = q(v, .1), q(v, .5), q(v, .9)
        ok = (abs(sum(v) / len(v) - echt) <= 2) if t == "2015" else (lo <= echt <= hi)
        nein += not ok
        print(f"{t:6} {k:9} echt {echt:3}  Lauf 10 % {lo:5.1f}  Mitte {mi:5.1f}  90 % {hi:5.1f}  {'ok' if ok else 'NEIN'}   Umfrage {q(u, .5):5.1f}")
print("nicht im Band:", nein)
w = [r["wahlen_2019_2022"] for r in R]
print("Wahlen 2019 bis 2022, echt 5:", sorted(w), "ok" if q(w, .1) <= 5 <= q(w, .9) else "NEIN")
w = [r.get("wahlen_2016_2018", 0) for r in R]
print("Wahlen 2016 bis 2018, echt 0:", sorted(w), "ok" if q(w, .1) <= 0 else "NEIN")
# Feste Prüfung (Folgeauftrag zu v9, Punkt 2, Grenze S). Zwischen der Wahl am 17. März 2015 und dem 30. Juni 2018 gab es echt keine
# Knessetwahl. Grün, wenn höchstens ein Viertel der Läufe dort eine hat. Eine zweite Wahl im Jahr 2015 ist absurd
n = sum(1 for r in R if any("2015-03-24" <= str(d)[:10] <= "2018-06-30" for d in r["wahlen"]))
n15 = sum(1 for r in R if any("2015-03-24" <= str(d)[:10] <= "2015-12-31" for d in r["wahlen"]))
# Feste Prüfung zum Überfall (Folgeauftrag zu v20, Entscheidung AY). Ziel ist die Mehrheit der Läufe, etwa 2 von 3, und dann meist
# um Oktober 2023 (hier bis Ende 2023), nicht 2024 oder 2025
if all("okt7" in r for r in R):
    _k = [next((v["datum"] for v in r["okt7"] if v.get("kam")), None) for r in R]
    _n = sum(1 for x in _k if x and x[:4] <= "2025"); _fr = sum(1 for x in _k if x and x[:4] <= "2023")
    print(f"Überfall der Hamas bis Ende 2025: {_n} von {len(R)} Läufen (Ziel Mehrheit, etwa 2 von 3), davon bis Ende 2023: {_fr}", f"vereitelt: {sum(1 for r in R if any(v.get('aufgedeckt') for v in r['okt7']))}", "ok" if _n > len(R) / 2 and _fr > _n / 2 else "NEIN")
print(f"Läufe mit Knessetwahl zwischen 17.03.2015 und 30.06.2018, echt 0: {n} von {len(R)} (davon mit zweiter Wahl 2015: {n15})", "(nur zur Auskunft, geprüft wird getrennt nach Block)" if all("block_2015" in r for r in R) else ("ok" if n <= 0.25 * len(R) else "NEIN"))
# Entscheidung AQ von Pascal (7. Dezember 2026, Änderung 146). Anspruch an den Block der Startwahl 60 bis 62. Die Prüfung früher Wahlen
# wird getrennt ausgewiesen. Läufe mit Block ab 61, höchstens ein Viertel mit einer Wahl bis Mitte 2018. Läufe mit Block 60, eine
# zweite Wahl 2015 in höchstens einem Drittel (S), sonst soll eine Regierung entstehen, mit Yisrael Beiteinu oder breiter
if all("block_2015" in r for r in R):
    fr = lambda r: any("2015-03-24" <= str(d)[:10] <= "2018-06-30" for d in r["wahlen"])
    z15 = lambda r: any("2015-03-24" <= str(d)[:10] <= "2015-12-31" for d in r["wahlen"])
    bl = sorted(r["block_2015"] for r in R)
    print("Block der Startwahl (echt 61, Anspruch 60 bis 62):", {b: bl.count(b) for b in sorted(set(bl))}, "ok" if 60 <= q(bl, .1) and q(bl, .9) <= 62 else "NEIN")
    A61 = [r for r in R if r["block_2015"] >= 61]; A60 = [r for r in R if r["block_2015"] == 60]; A59 = [r for r in R if r["block_2015"] < 60]
    print(f"Block ab 61: Wahl bis Mitte 2018 in {sum(map(fr, A61))} von {len(A61)} Läufen (davon zweite Wahl 2015: {sum(map(z15, A61))})", "ok" if sum(map(fr, A61)) <= 0.25 * len(A61) else "NEIN")
    mit_yb = sum(1 for r in A60 if "YB" in r.get("regierung_2015", "").split(" (")[0].replace("Regierung ", "").split("+") and not z15(r))
    print(f"Block 60: zweite Wahl 2015 in {sum(map(z15, A60))} von {len(A60)} Läufen (Grenze ein Drittel), Wahl bis Mitte 2018 in {sum(map(fr, A60))}, erste Regierung mit Yisrael Beiteinu in {mit_yb}", "ok" if sum(map(z15, A60)) <= len(A60) / 3 else "NEIN")
    if A59: print(f"Block unter 60: {len(A59)} Läufe, Wahl bis Mitte 2018 in {sum(map(fr, A59))}")
    for r in A60: print("   Block 60, erste Regierung:", r.get("regierung_2015", "")[:110], "| zweite Wahl 2015" if z15(r) else "")
w = [len(r["wahlen"]) for r in R]
print("Wahlen 2015 bis 2026, echt 7:", sorted(w), "ok" if q(w, .1) <= 7 <= q(w, .9) else "NEIN")
for k, txt in (("rotation", "Rotation"), ("ohne_likud", "Regierung ohne Likud")):
    n = sum(1 for r in R if r[k]); print(f"{txt}: {n} von {len(R)}", "ok" if n >= 0.1 * len(R) else "NEIN")
n = sum(1 for r in R if any(r[t]["mitte_max"] > 30 for t in ("2019a", "2019b", "2020") if t in r)); print(f"Mittepartei über 30 Sitze 2019 bis 2020: {n} von {len(R)}", "ok" if n >= 0.1 * len(R) else "NEIN")
print("Abspaltungen je Lauf:", sorted(r["abspaltungen"] for r in R))
import re as _re
def _vom_likud(r):
    return sum(int(_re.search(r", (\d+) Sitze", x).group(1)) for x in r.get("spaltungen", []) if "spaltet sich ab von Likud" in x and x[:4] < "2027")
print("Sitze, die sich bis 2026 vom Likud abspalten, je Lauf (echt 2020 Sa'ar mit 5 Abgeordneten):", sorted(_vom_likud(r) for r in R))
print("Ministerpräsident 2022:", sorted(r["2022"]["mp"] for r in R if "2022" in r))
print("Unruhen je Lauf 2015 bis 2026:", sorted(r.get("unruhen", 0) for r in R))
um = {}
for r in R:
    for m, n in r.get("unruhen_milieu", {}).items(): um[m] = um.get(m, 0) + n
print("Unruhen je Milieu, Summe aller Läufe:", dict(sorted(um.items(), key=lambda x: -x[1])))
w = [len(r.get("stuerze", [])) for r in R]
print("Stürze von Parteichefs je Lauf:", sorted(w))
n = sum(1 for r in R if any("stürzt Benjamin Netanyahu" in x for x in r.get("stuerze", [])))
print(f"Netanyahu gestürzt: {n} von {len(R)}", "ok" if n <= 0.25 * len(R) else "NEIN")
FEHLT = ("Likud", "Yesh Atid", "Awoda", "Shas", "UTJ", "Yisrael Beiteinu", "Meretz", "Tkuma", "Otzma", "Hadash", "Ra'am")
# Eine Partei, die sich einer anderen angeschlossen, mit ihr fusioniert oder gegen eine Zusage auf die Wahl verzichtet hat, ist nicht
# verschwunden, sie ist in der anderen aufgegangen (echt Kulanu 2019 im Likud, Meretz 2024 in den Demokraten). Sie zählt eigens
_TAG = {"2019a": "2019-12-31", "2022": "2022-11-01", "2026": "2026-10-27"}
def _auf(r, p, tag):
    # Ein Verzicht gilt nur für die eine Wahl, er steht am Stichtag im Feld verzicht und zählt dort wie eine gemeinsame Liste
    return any(z[11:].startswith(p + " ") and z[:10] <= tag and "löst sich auf" not in z and "verzichtet" not in z for z in r.get("schicksal", []))
for t in ("2019a", "2022", "2026"):
    ohne = {p: [r for r in R if t in r and not any(p in k.split("+") for k in r[t].get("wahl", r[t])["listen"]) and p not in r[t].get("verzicht", [])] for p in FEHLT}
    vz = {p: sum(1 for r in R if t in r and p in r[t].get("verzicht", [])) for p in FEHLT}
    if any(vz.values()): print(f"   Verzicht mit sicheren Plätzen am Stichtag {t} (zählt wie eine gemeinsame Liste):", " ".join(f"{p} {n}" for p, n in vz.items() if n))
    f = {p: sum(1 for r in rs if not _auf(r, p, r[t].get("wahltag") or _TAG[t])) for p, rs in ohne.items()}
    a = {p: sum(1 for r in rs if _auf(r, p, r[t].get("wahltag") or _TAG[t])) for p, rs in ohne.items()}
    print(f"ohne Sitz {t} (höchstens ein Viertel der Läufe):", " ".join(f"{p} {n}{'' if n <= 0.25 * len(R) else '!'}" for p, n in f.items()))
    print(f"   davor in einer anderen Partei aufgegangen {t}:", " ".join(f"{p} {n}" for p, n in a.items() if n))

# Was aus den Parteien wurde, die 2022 fehlen (erste Meldung je Partei bis Ende 2022)
import collections as _co
for _p in ("Meretz", "Yesh Atid", "Tkuma", "Otzma", "Kulanu", "Hatnua"):
    _c = _co.Counter()
    for r in R:
        _x = next((z for z in r.get("schicksal", []) if z[11:].startswith(_p + " ") and z[:4] < "2023"), None)
        _c["bleibt eigenständig" if _x is None else _x[11:].replace(_p + " ", "")[:44]] += 1
    print(f"Weg von {_p} bis 2022:", dict(_c.most_common(5)))

# Listen, die an der Hürde scheitern (1,5 bis 3,25 % der Stimmen), allein oder gemeinsam, 2016 bis 2026
_g = [x for r in R for x in r.get("gescheitert", []) if x[0] >= "2016"]
_w = sum(len([d for d in r.get("wahlen", []) if d >= "2016"]) for r in R)
_al = [x for x in _g if "+" not in x[1]]
print(f"An der Hürde gescheitert 2016 bis 2026: {len(_g)} Listen in {_w} Wahlen, davon allein angetreten {len(_al)}, darunter mit Umfrage über der Hürde beim Ereignis Listen {sum(1 for x in _al if x[3] >= 3.25)}")
print("   je Partei allein:", dict(_co.Counter(x[1] for x in _al).most_common(8)))

# Rotation je Regierung, Austritte, Proteste, Sicherheitslage (Messung, keine Prüfung)
_rg = sum(1 for r in R for x in r.get("regierungen", []) if "keine" not in x[11:27]); _ro = sum(len(r.get("rotationen", [])) for r in R)
print(f"Rotation vereinbart {_ro} mal in {_rg} Regierungen (echt 2 von 4 bis 2022), davon in der Startregierung 2015: {sum(1 for r in R for x in r.get('rotationen', []) if x[:7] <= '2015-06')} von {len(R)} Läufen (echt keine)")
print("Austritte und Rauswürfe von Partnern je Lauf:", round(sum(len(r.get("partner_weg", [])) for r in R) / max(1, len(R)), 1), "| Proteste wegen Kennzahlen je Lauf:", {k: round(sum(r.get("proteste_kennzahl", {}).get(k, 0) for r in R) / len(R), 1) for k in sorted({k for r in R for k in r.get("proteste_kennzahl", {})})}, "| wegen Beschlüssen:", round(sum(r.get("proteste_beschluss", 0) for r in R) / len(R), 1))
print("Sicherheitslage im Mittel der Regionen (0 ruhig, 100 Krieg), Mitte der Läufe:", {t: q([r[t]["lage"] for r in R if t in r and r[t].get("lage") is not None] or [0], .5) for t in ECHT})
for t in ("2019a", "2022"):
    rr = [r[t].get("wahl", r[t]) for r in R if t in r and "anteil" in r[t].get("wahl", r[t])]
    if rr: print(f"Stimmen {t}, Mitte der Läufe in %: rechts {q([x['anteil']['rechts'] for x in rr], .5):.1f}, Haredim {q([x['anteil']['haredim'] for x in rr], .5):.1f}, unter der Hürde rechts {q([x['unter']['rechts'] for x in rr], .5):.1f}, Mitte-links {q([x['unter']['mitte'] for x in rr], .5):.1f}, arabisch {q([x['unter']['arabisch'] for x in rr], .5):.1f}, übrige {rr[0]['unter']['andere']:.1f}")
# Folgeauftrag zu v22. Der Stichtag 2019a ist die erste Knessetwahl 2019 (gezähltes Ergebnis), ohne Wahl 2019 die Wahlabsicht am Jahresende
_wt = [r["2019a"].get("wahltag") for r in R if "2019a" in r]
print("Stichtag 2019a, erste Knessetwahl 2019 in", sum(1 for x in _wt if x), "von", len(R), "Läufen, davon vor dem 1. Juli:", sum(1 for x in _wt if x and x < "2019-07-01"), "(echt 9. April, vorgezogen)")

# Folgeauftrag zu v36, Punkt 8. Prüfung auf Fälle, die in Berichten und Problemlisten als absurd bewertet wurden (Liste mit Quellen im
# Bericht v37). Nur Zählung je Lauf mit Datum, kein fester Test
import re as _re
_ARAB = ("VL", "Vereinte", "Hadash", "Balad", "Ta'al")          # arabische Liste ohne Ra'am allein
_ARAB_R = _ARAB + ("Ra'am",)
_RECHTS = ("Likud", "JH", "Jüdisches Heim", "Bennett", "YB", "Yisrael Beiteinu")
_RADIKAL = ("Tkuma", "Otzma", "Religiöser Zionismus")
def _ist(f, teile): return f == "VL" or any(x in f for x in teile if x != "VL")
_fall = {k: [] for k in ("arabische Liste als Partner von Likud, JH, Bennett oder YB", "Tkuma, Religiöser Zionismus oder Otzma als Tolerierer einer Regierung mit arabischer Liste",
                         "Partei Netanyahu mit Hadash oder Balad in einer Regierung", "keine Regierung aus der Wahl 2015", "Likud unter 10 Sitzen bei einer Wahl vor 2019")}
_k = list(_fall)
for lauf, r in zip(LAUF, R):
    for e in r.get("regierung_bw") or []:
        d, P, T = e[0], list(e[1]), list(e[2])
        if any(_ist(a, _ARAB) for a in P) and any(any(x in b for x in _RECHTS) for b in P if not _ist(b, _ARAB)): _fall[_k[0]].append((lauf, d))
        if any(_ist(a, _ARAB_R) for a in P) and any(any(x in t for x in _RADIKAL) for t in T): _fall[_k[1]].append((lauf, d))
        if any("Partei Netanyahu" in a for a in P + T) and any(("Hadash" in a or "Balad" in a or a == "VL") for a in P + T): _fall[_k[2]].append((lauf, d))
    _rg = r.get("regierungen") or []
    if not _rg or ("Regierung keine" in _rg[0][:40] and _rg[0][:4] == "2015"): _fall[_k[3]].append((lauf, _rg[0][:10] if _rg else "2015"))
    for w in r.get("wahl_ergebnisse") or []:
        if w[:4] >= "2019": continue
        m = _re.search(r"(?:Knessetwahl |, )(?:[^,]*\+)?Likud(?:\+[^,]*)? (\d+)", w)
        if m is None or int(m.group(1)) < 10: _fall[_k[4]].append((lauf, w[:10]))
print("Prüfung auf Absurdes (Fälle aus Berichten und Problemlisten, je Fall Zahl der Läufe und Lauf mit Datum):")
for k, v in _fall.items():
    print(f"   {k}: {len({x[0] for x in v})} Läufe", sorted(set(v))[:20])
