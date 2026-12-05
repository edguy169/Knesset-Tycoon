"""Auswertung des Verlaufstests gegen die echten Werte. Bestanden heißt, der echte Wert liegt in den mittleren 80 % der Läufe."""
import json, glob, sys
ECHT = {"2015": dict(rechts=51, arabisch=13, likud=30, haredim=13), "2019a": dict(rechts=56, arabisch=10, likud=35, haredim=16),
        "2019b": dict(rechts=55, arabisch=13, likud=32, haredim=16), "2020": dict(rechts=58, arabisch=15, likud=36, haredim=16),
        "2021": dict(rechts=52, arabisch=10, likud=30, haredim=16), "2022": dict(rechts=64, arabisch=10, likud=32, haredim=18),
        "2026": dict(rechts=53, arabisch=19, likud=27)}
R = [json.load(open(f)) for f in sorted(glob.glob("/tmp/verlauf/*.json"))]
def q(v, p):
    v = sorted(v); i = (len(v) - 1) * p; lo = int(i); return v[lo] + (v[min(lo + 1, len(v) - 1)] - v[lo]) * (i - lo)
print(f"{len(R)} Läufe")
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
_TAG = {"2019a": "2019-04-09", "2022": "2022-11-01", "2026": "2026-10-27"}
def _auf(r, p, tag):
    return any(z[11:].startswith(p + " ") and z[:10] <= tag and "löst sich auf" not in z for z in r.get("schicksal", []))
for t in ("2019a", "2022", "2026"):
    ohne = {p: [r for r in R if t in r and not any(p in k.split("+") for k in r[t].get("wahl", r[t])["listen"])] for p in FEHLT}
    f = {p: sum(1 for r in rs if not _auf(r, p, _TAG[t])) for p, rs in ohne.items()}
    a = {p: sum(1 for r in rs if _auf(r, p, _TAG[t])) for p, rs in ohne.items()}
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
