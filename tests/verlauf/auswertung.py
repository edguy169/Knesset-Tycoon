"""Auswertung des Verlaufstests gegen die echten Werte. Bestanden heißt, der echte Wert liegt in den mittleren 80 % der Läufe."""
import json, glob, sys
ECHT = {"2015": dict(rechts=51, arabisch=13, likud=30, haredim=13), "2019a": dict(rechts=56, arabisch=10, likud=35, haredim=16),
        "2019b": dict(rechts=55, arabisch=13, likud=32, haredim=16), "2020": dict(rechts=58, arabisch=15, likud=36, haredim=16),
        "2021": dict(rechts=52, arabisch=10, likud=30, haredim=16), "2022": dict(rechts=64, arabisch=10, likud=32, haredim=18),
        "2026": dict(rechts=53, arabisch=19, likud=27)}
import os
ORDNER = os.environ.get("VERLAUF_ORDNER", "/tmp/verlauf")   # Folgeauftrag zu v36, Punkt 7, wie in lauf.py (Großlauf auf Windows)
_DATEIEN = sorted(glob.glob(os.path.join(ORDNER, "*.json")))
# Nachtrag 1 zu v37, Punkt 7. Läuft mit 300 Läufen und Lücken. Fehlende Läufe fallen weg, unlesbare werden gemeldet und übersprungen
R = []; LAUF = []; _kaputt = []
for _f in sorted(_DATEIEN, key=lambda x: (len(os.path.basename(x)), os.path.basename(x))):
    try: R.append(json.load(open(_f, encoding="utf-8"))); LAUF.append(os.path.splitext(os.path.basename(_f))[0])
    except Exception as _e: _kaputt.append((os.path.basename(_f), repr(_e)[:60]))
if _kaputt: print("nicht lesbar, übersprungen:", _kaputt)
_num = sorted(int(x) for x in LAUF if x.isdigit())
if _num and len(_num) < _num[-1] - _num[0] + 1: print("fehlende Läufe:", sorted(set(range(_num[0], _num[-1] + 1)) - set(_num))[:50])
if not R: print("keine Läufe"); sys.exit(0)
def q(v, p):
    v = sorted(v); i = (len(v) - 1) * p; lo = int(i); return v[lo] + (v[min(lo + 1, len(v) - 1)] - v[lo]) * (i - lo)
print(f"{len(R)} Läufe")
if all("rechenzeit" in r for r in R):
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
w = [r.get("wahlen_2019_2022", 0) for r in R]
print("Wahlen 2019 bis 2022, echt 5:", sorted(w), "ok" if q(w, .1) <= 5 <= q(w, .9) else "NEIN")
w = [r.get("wahlen_2016_2018", 0) for r in R]
print("Wahlen 2016 bis 2018, echt 0:", sorted(w), "ok" if q(w, .1) <= 0 else "NEIN")
# Feste Prüfung (Folgeauftrag zu v9, Punkt 2, Grenze S). Zwischen der Wahl am 17. März 2015 und dem 30. Juni 2018 gab es echt keine
# Knessetwahl. Grün, wenn höchstens ein Viertel der Läufe dort eine hat. Eine zweite Wahl im Jahr 2015 ist absurd
n = sum(1 for r in R if any("2015-03-24" <= str(d)[:10] <= "2018-06-30" for d in r.get("wahlen", [])))
n15 = sum(1 for r in R if any("2015-03-24" <= str(d)[:10] <= "2015-12-31" for d in r.get("wahlen", [])))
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
w = [len(r.get("wahlen", [])) for r in R]
print("Wahlen 2015 bis 2026, echt 7:", sorted(w), "ok" if q(w, .1) <= 7 <= q(w, .9) else "NEIN")
for k, txt in (("rotation", "Rotation"), ("ohne_likud", "Regierung ohne Likud")):
    n = sum(1 for r in R if r.get(k)); print(f"{txt}: {n} von {len(R)}", "ok" if n >= 0.1 * len(R) else "NEIN")
n = sum(1 for r in R if any(r[t].get("mitte_max", 0) > 30 for t in ("2019a", "2019b", "2020") if t in r)); print(f"Mittepartei über 30 Sitze 2019 bis 2020: {n} von {len(R)}", "ok" if n >= 0.1 * len(R) else "NEIN")
print("Abspaltungen je Lauf:", sorted(r.get("abspaltungen", 0) for r in R))
import re as _re
def _vom_likud(r):
    return sum(int(_re.search(r", (\d+) Sitze", x).group(1)) for x in r.get("spaltungen", []) if "spaltet sich ab von Likud" in x and x[:4] < "2027")
print("Sitze, die sich bis 2026 vom Likud abspalten, je Lauf (echt 2020 Sa'ar mit 5 Abgeordneten):", sorted(_vom_likud(r) for r in R))
print("Ministerpräsident 2022:", sorted(str(r["2022"].get("mp")) for r in R if "2022" in r))
print("Unruhen je Lauf 2015 bis 2026:", sorted(r.get("unruhen", 0) for r in R))
um = {}
for r in R:
    for m, n in r.get("unruhen_milieu", {}).items(): um[m] = um.get(m, 0) + n
print("Unruhen je Milieu, Summe aller Läufe:", dict(sorted(um.items(), key=lambda x: -x[1])))
w = [len(r.get("stuerze", [])) for r in R]
print("Stürze von Parteichefs je Lauf:", sorted(w))
n = sum(1 for r in R if any("stürzt Benjamin Netanyahu" in x for x in r.get("stuerze", [])))
print(f"Netanyahu gestürzt: {n} von {len(R)}", "ok" if n <= 0.25 * len(R) else "NEIN")
import re as _re_m; _re_aw = _re_m.compile(r"\s*([^,]+?) (\d+)(?:,|$)")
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
    # Folgeauftrag zu v62 v2 (Problemliste 214). Das Feld verzicht am Stichtag ist leer, wenn der Stichtag nach der Wahl liegt. Berichtigt
    # zählt ein Verzicht aus schicksal (nach der Wahl davor bis zum Wahltag) wie eine gemeinsame Liste, die Zeile oben bleibt zum Vergleich
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import zielrahmen as _zr0
    fb = {p: sum(1 for r in rs if not _auf(r, p, r[t].get("wahltag") or _TAG[t]) and not (r[t].get("wahltag") and _zr0.verzicht_vor(r, p, r[t]["wahltag"]))) for p, rs in ohne.items()}
    print(f"   berichtigt, Verzicht vor der Wahl als Liste {t}:", " ".join(f"{p} {n}{'' if n <= 0.25 * len(R) else '!'}" for p, n in fb.items()))
    # Entscheidung Pascal zu v63 (FDT, zweiter Teil). An Stichtagen ohne Wahl zählen nur Jahre mit Wahl. Gemessen am Ergebnis der letzten
    # Wahl im Jahr des Stichtags, nur Läufe mit einer Wahl in diesem Jahr, Verzicht vor der Wahl und Aufgehen davor wie oben als Liste
    if t != "2019a":
        _jw = []
        for r in R:
            _w = [w for w in (r.get("wahl_ergebnisse") or []) if w[:4] == t[:4]]
            if _w: _jw.append((r, _w[-1]))
        def _sitz(w, p):
            _al = {"Vereinte Liste": ("Hadash", "Ra'am", "Balad", "Ta'al"), "Zionistische Union": ("Awoda", "Hatnua")}
            return any((p in m.group(1).strip().split("+") or any(p in _al.get(x, ()) for x in m.group(1).strip().split("+"))) and int(m.group(2)) > 0
                       for m in _re_aw.finditer(w.split("Knessetwahl ", 1)[-1]))
        fj = {p: sum(1 for r, w in _jw if not _sitz(w, p) and not _auf(r, p, w[:10]) and not _zr0.verzicht_vor(r, p, w[:10])) for p in FEHLT}
        print(f"   nur Jahre mit Wahl {t} ({len(_jw)} Läufe mit Wahl im Jahr, höchstens ein Viertel davon):", " ".join(f"{p} {n}{'' if n <= 0.25 * len(_jw) else '!'}" for p, n in fj.items()))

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
                         "Partei Netanyahu mit Hadash oder Balad in einer Regierung", "keine Regierung aus der Wahl 2015 bei Block ab 61", "Likud unter 10 Sitzen bei einer Wahl vor 2019")}
_k = list(_fall); _keine60 = []
for lauf, r in zip(LAUF, R):
    for e in r.get("regierung_bw") or []:
        d, P, T = e[0], list(e[1]), list(e[2])
        if any(_ist(a, _ARAB) for a in P) and any(any(x in b for x in _RECHTS) for b in P if not _ist(b, _ARAB)): _fall[_k[0]].append((lauf, d))
        if any(_ist(a, _ARAB_R) for a in P) and any(any(x in t for x in _RADIKAL) for t in T): _fall[_k[1]].append((lauf, d))
        if any("Partei Netanyahu" in a for a in P + T) and any(("Hadash" in a or "Balad" in a or a == "VL") for a in P + T): _fall[_k[2]].append((lauf, d))
    _rg = r.get("regierungen") or []
    # Nachtrag 1 zu v37, Punkt 5. Nur bei einem Block ab 61. Bei 60 Auskunft, geprüft über die Grenze ein Drittel (Block 60 oben)
    if not _rg or ("Regierung keine" in _rg[0][:40] and _rg[0][:4] == "2015"):
        (_fall[_k[3]] if r.get("block_2015", 61) >= 61 else _keine60).append((lauf, _rg[0][:10] if _rg else "2015"))
    for w in r.get("wahl_ergebnisse") or []:
        if w[:4] >= "2019": continue
        m = _re.search(r"(?:Knessetwahl |, )(?:[^,]*\+)?Likud(?:\+[^,]*)? (\d+)", w)
        if m is None or int(m.group(1)) < 10: _fall[_k[4]].append((lauf, w[:10]))
# Folgeauftrag zu v38, Punkt 4 a. Anschluss und Fusion. Der Likud schließt sich einer Partei außerhalb des rechten Lagers an, YB geht in
# einer religiösen Partei auf (Jüdisches Heim, Tkuma, Shas, UTJ). Das Lager kommt aus dem Protokoll buendnis_log (lauf.py, politisches
# Lager nach 198 zum Zeitpunkt), in älteren Läufen ohne Protokoll aus der Liste der Parteien außerhalb des rechten Lagers
_NICHT_RECHTS = ("Yesh Atid", "Awoda", "Meretz", "Hatnua", "Zionistische Union", "Partei Gantz", "Partei Barak", "Vereinte Liste", "Hadash",
                 "Balad", "Ta'al", "Ra'am", "Demokraten", "Partei Lapid", "Partei Herzog", "Partei Livni", "Partei Yachimovich", "Partei Peretz")
_RELIGIOES = ("Jüdisches Heim", "Tkuma", "Shas", "UTJ")
_k2 = ["Likud schließt sich einer Partei außerhalb des rechten Lagers an", "Yisrael Beiteinu geht in einer religiösen Partei auf"]
for k in _k2: _fall[k] = []
_aus_likud = _co.Counter(); _aus_yb = _co.Counter(); _likud_ohne = _co.Counter(); _unbek = []
_rx = _re.compile(r"^(\d{4}-\d\d-\d\d) (.+?) (schließt sich|fusioniert mit) (.+?)( an)?$")
for lauf, r in zip(LAUF, R):
    log = {(e[0], e[1], e[2]): e for e in (r.get("buendnis_log") or []) if isinstance(e, list) and len(e) >= 6}
    for z in r.get("schicksal") or []:
        m = _rx.match(z)
        if not m: continue
        d, a, art, b = m.group(1), m.group(2), m.group(3), m.group(4)
        if a == "Likud" and art == "schließt sich":
            _aus_likud[b] += 1
            e = log.get((d, a, b))
            # bekannte Parteien nach der Liste (Befund Großlauf 1), neue Parteien nach dem politischen Lager im Protokoll
            if any(b == x or b.startswith(x + " ") for x in _NICHT_RECHTS): aussen = True
            elif e is not None and e[5] is not None and not any(b.startswith(x) for x in ("Kulanu", "Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Shas", "UTJ", "Yisrael Beiteinu", "Partei Bennett", "Partei Regev", "Partei Netanyahu", "Partei Sa'ar")): aussen = e[5] is False
            else: aussen = False
            if e is None and b.startswith("Partei ") and b not in _NICHT_RECHTS: _unbek.append((lauf, d, b))
            if aussen: _fall[_k2[0]].append((lauf, d))
        if "Yisrael Beiteinu" in (a, b) and (a in _RELIGIOES or b in _RELIGIOES): _fall[_k2[1]].append((lauf, d))
        if a == "Yisrael Beiteinu": _aus_yb[b] += 1
    for w in r.get("wahl_ergebnisse") or []:
        if not _re.search(r"(?:Knessetwahl |, )(?:[^,]*\+)?Likud(?:\+[^,]*)? \d+", w): _likud_ohne[w[:4]] += 1
# Folgeauftrag zu v43, Punkt 2 a. Netanyahu verlässt den Likud (Austritt, Wechsel, eigene Partei), echt nie. Weg aus likud_weg
_k4 = "Netanyahu verlässt den Likud"
_fall[_k4] = []; _net_weg = []
for lauf, r in zip(LAUF, R):
    for e in r.get("likud_weg") or []:
        if isinstance(e, list) and len(e) > 7 and e[1] == "Benjamin Netanyahu":
            _fall[_k4].append((lauf, e[0])); _net_weg.append((lauf, e[0], (e[7] or ["ohne Meldung"])[0][:80], e[5]))
# Folgeauftrag zu v44, Punkt 4 (FBN). Der Likud geht in einer anderen Partei auf (Anschluss, Fusion als kleinere Partei, Auflösung), echt nie
_k5 = "Likud geht in einer anderen Partei auf"
_fall[_k5] = []
for lauf, r in zip(LAUF, R):
    for x in r.get("likud_struktur") or []:
        if x[11:].startswith("Likud schließt sich") or x[11:].startswith("Likud fusioniert mit") or x[11:].startswith("Likud löst sich auf"):
            _fall[_k5].append((lauf, x[:10])); break
# Nachtrag 1 zu Folgeauftrag zu v42, Punkt 2 a. Arabische Liste (ohne Ra'am allein) als Tolerierer mit Ja oder Enthaltung einer Regierung
# mit YB oder Bennett ist absurd, wenn der Unmut über die alte Regierung (Doc Koalitionen, Empörung über 50, je Punkt +1, höchstens 30)
# bei der arabischen Liste oder bei YB oder Bennett nicht gegriffen hat (Bonus 0). Mit Bonus erlaubt, als Auskunft gezählt
_k3 = "arabische Liste toleriert eine Regierung mit YB oder Bennett ohne Unmut über die alte Regierung"
_fall[_k3] = []; _vl_lage = []
_YBB = lambda x: any(y in x for y in ("YB", "Yisrael Beiteinu", "Bennett"))
for lauf, r in zip(LAUF, R):
    for e in r.get("bildung_lage") or []:
        d, P, T, unm = e[0], list(e[1]), list(e[2]), e[3] or {}
        ar = [t_ for t_ in T if _ist(t_, _ARAB)]; yb = [p_ for p_ in P if _YBB(p_)]
        if not ar or not yb: continue
        bon = {x: unm.get(x, 0.0) for x in ar + yb}
        if any(v == 0 for v in bon.values()): _fall[_k3].append((lauf, d))
        else: _vl_lage.append((lauf, d, bon, {m: v for m, v in (e[4] or {}).items() if v > 50}))
# Folgeauftrag zu v63, Punkt 1 a, b und d. Gesperrter Politiker als Chef (Doc Sperre, 330, 406), gemeinsamer Staat angenommen, arabische
# Listen über 20 Sitze, Knessetwahl ohne Liste mit dem Likud. Ältere Läufe ohne die Felder chef_gesperrt und gemeinsamer_staat zählen dort 0
_k6 = ["gesperrter Politiker als Chef", "gemeinsamer Staat angenommen", "arabische Listen zusammen über 20 Sitze", "Knessetwahl ohne Liste mit dem Likud"]
for k in _k6: _fall[k] = []
_AR6 = ("Hadash", "Ra'am", "Balad", "Ta'al", "Vereinte Liste")
for lauf, r in zip(LAUF, R):
    for e in r.get("chef_gesperrt") or []: _fall[_k6[0]].append((lauf, e[0]))
    for e in r.get("gemeinsamer_staat") or []: _fall[_k6[1]].append((lauf, e))
    for w in r.get("wahl_ergebnisse") or []:
        _S6 = {m.group(1).strip(): int(m.group(2)) for m in _re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
        if sum(k_ for n_, k_ in _S6.items() if set(n_.split("+")) & set(_AR6)) > 20: _fall[_k6[2]].append((lauf, w[:10]))
        if not any("Likud" in n_.split("+") for n_ in _S6) and not _re.search(r"Likud", w):
            # Auskunft zum Fall, ob der Likud angetreten und an der Hürde gescheitert ist (Anteil am Wahltag) oder nicht angetreten ist
            _aw6 = next((x[1] for x in (r.get("anteile_wahl") or []) if x[0] >= w[:10]), {})
            _li6 = next((v_ for k_, v_ in _aw6.items() if "Likud" in k_.split("+")), None)
            _fall[_k6[3]].append((lauf, w[:10], f"angetreten {_li6} %" if _li6 else "nicht angetreten"))
print("Prüfung auf Absurdes (Fälle aus Berichten und Problemlisten, je Fall Zahl der Läufe und Lauf mit Datum). Folgeauftrag zu v38, Punkt 4 b,")
print("jeder Fall ist ein Prüfpunkt mit Grenze 0, NEIN, sobald er in einem Lauf auftritt:")
_pn = 0
for k, v in _fall.items():
    n_ = len({x[0] for x in v}); _pn += n_ > 0
    print(f"   {k}: {n_} Läufe", sorted(set(v), key=lambda x: (len(x[0]), x))[:20], "ok" if n_ == 0 else "NEIN")
print("Prüfpunkte Absurdes:", "ok" if _pn == 0 else f"NEIN ({_pn} von {len(_fall)})")
print("   Auskunft, Likud schließt sich an (je Partei):", dict(_aus_likud.most_common()), "| ohne Protokoll, Lager unbekannt:", _unbek[:10])
print("   Auskunft, Wahlen ohne Liste mit dem Likud je Jahr:", dict(sorted(_likud_ohne.items())), f"| Läufe mit Likud ohne eigene Liste bei der Wahl 2026: {sum(1 for r in R if '2026' in r and not any('Likud' in k.split('+') for k in r['2026'].get('wahl', r['2026']).get('listen', {})))}")
print("   Auskunft, Weg von Netanyahu aus dem Likud (Lauf, Datum, Meldung, neue Partei):", _net_weg[:12])
print(f"   Auskunft, arabische Liste toleriert YB oder Bennett mit Unmut-Bonus (erlaubt): {len({x[0] for x in _vl_lage})} Läufe", _vl_lage[:6])
_hart = [(l_, e[0]) for l_, r in zip(LAUF, R) for e in (r.get("regierung_bw") or []) if isinstance(e, list) and len(e) >= 3 and isinstance(e[1], list)
         and any("Likud" in y.split("+") for y in e[1]) and any(any(x in y for x in ("Otzma", "Tkuma")) for y in e[1])]
_bon = [(l_, e[0], {k: v for k, v in (e[3] or {}).items()}) for l_, r in zip(LAUF, R) for e in (r.get("bildung_lage") or []) if e[3]]
print(f"   Auskunft, harte rechte Regierung (Likud mit Otzma oder Tkuma): {len({x[0] for x in _hart})} Läufe, Bildungen mit Unmut-Bonus bei irgendeiner Partei: {len(_bon)} in {len({x[0] for x in _bon})} Läufen", _bon[:6])
# Folgeauftrag zu v38, Punkt 3 c, Gegenprobe. Ra'am allein als Partner bleibt möglich (echt 2021 mit Bennett, Yesh Atid, YB)
_raam = [(l_, e[0]) for l_, r in zip(LAUF, R) for e in (r.get("regierung_bw") or []) if isinstance(e, list) and len(e) >= 3 and isinstance(e[1], list)
         and "Ra'am" in e[1] and any(any(x in y.split("+") for x in ("Partei Bennett", "Yesh Atid", "YA", "YB", "Yisrael Beiteinu")) for y in e[1])]
_raam_r = [(l_, e[0]) for l_, r in zip(LAUF, R) for e in (r.get("regierung_bw") or []) if isinstance(e, list) and len(e) >= 3 and isinstance(e[1], list)
           and "Ra'am" in e[1] and any(any(x in y for x in _RADIKAL) for y in e[1])]
print(f"   Auskunft, Ra'am allein als Partner mit Bennett, Yesh Atid oder YB: {len({x[0] for x in _raam})} Läufe", sorted(set(_raam), key=lambda x: (len(x[0]), x))[:10])
print(f"   Auskunft, Ra'am als Partner mit Tkuma, Religiösem Zionismus oder Otzma: {len({x[0] for x in _raam_r})} Läufe", sorted(set(_raam_r), key=lambda x: (len(x[0]), x))[:10])
print("   Auskunft, Yisrael Beiteinu geht auf in (je Partei):", dict(_aus_yb.most_common()), f"| in {sum(1 for r in R if any(z[11:].startswith('Yisrael Beiteinu ') and ('schließt sich' in z or 'fusioniert' in z) for z in r.get('schicksal') or []))} von {len(R)} Läufen")
print(f"   Auskunft, keine Regierung aus der Wahl 2015 bei Block 60: {len(_keine60)} Läufe", sorted(set(_keine60))[:20])

# Folgeauftrag zu v40, Punkt 7. Auskunft ohne Grenze zu Yisrael Beiteinu. Besteht bis Ende 2022 als eigene Partei (nicht in einer anderen
# aufgegangen), eigene Liste mit Sitzen im Parlament je Wahl (auch gemeinsame Listen zählen nicht als eigene), Anteil von YB (auch in
# gemeinsamen Listen) in der Säkularen Peripherie und bei den Russischsprachigen je Wahl, Mitte der Läufe
_YB = "Yisrael Beiteinu"
_auf22 = sum(1 for r in R if not any(z[11:].startswith(_YB + " schließt sich") or (z[11:].startswith(_YB + " fusioniert") ) for z in (r.get("schicksal") or []) if z[:10] <= "2022-12-31"))
_eig = {}
for _k in ("2019a", "2019b", "2020", "2021", "2022"):
    _eig[_k] = sum(1 for r in R if _k in r and (r[_k].get("wahl") or r[_k]).get("listen", {}).get(_YB, 0) > 0)
print(f"Auskunft YB. Eigene Partei bis Ende 2022 in {_auf22} von {len(R)} Läufen. Eigene Liste im Parlament", ", ".join(f"{k} {v}" for k, v in _eig.items()))
_ant = _co.defaultdict(lambda: _co.defaultdict(list))
for r in R:
    for _d, _mw in r.get("milieu_wahl") or []:
        _j = {"2015-03": "2015"}.get(_d[:7]) or ({"2019": "2019a" if _d[5:7] < "07" else "2019b"}.get(_d[:4]) or _d[:4])
        for _m in ("Säkulare Peripherie", "Russischsprachige"):
            _ant[_m][_j].append(sum(v for L, v in (_mw.get(_m) or {}).items() if _YB in L.split("+")))
for _m in ("Säkulare Peripherie", "Russischsprachige"):
    print(f"   Anteil von YB, {_m}, Mitte je Wahljahr:", ", ".join(f"{j} {q(sorted(v), .5):.1f}" for j, v in sorted(_ant[_m].items()) if v))
# Nachtrag 1 zu v37, Punkt 6. Minderheiten als Auskunft, kein Prüfpunkt. Eine Regierung ohne eigene Mehrheit hat im Spiel Tolerierer
# (regierung_bw, je Wechsel von Koalition oder Tolerierern ein Eintrag), Ende ist der nächste Eintrag oder Ende 2026. Echter Vergleich
# Rabin, Shas verließ die Regierung am 14. September 1993, Arbeitspartei und Meretz mit 56 Sitzen, geduldet von Hadash und der Arabischen
# Demokratischen Partei (5 Sitze), ab Januar 1995 mit Yiud 59, bis zum Tod Rabins am 4. November 1995, 781 Tage (IDI, Wikipedia
# Twenty-fifth government of Israel). Mehrere Einträge hintereinander mit derselben Koalition zählen als eine Minderheit
import datetime as _dt
_D = lambda x: _dt.date.fromisoformat(str(x)[:10])
_mind = []
for lauf, r in zip(LAUF, R):
    rb = [e for e in (r.get("regierung_bw") or []) if isinstance(e, list) and len(e) >= 3 and isinstance(e[1], list)]
    i = 0
    while i < len(rb):
        if not rb[i][2]: i += 1; continue
        j = i
        while j + 1 < len(rb) and rb[j + 1][2] and rb[j + 1][1] == rb[i][1]: j += 1
        ende = rb[j + 1][0] if j + 1 < len(rb) else "2026-12-31"
        _mind.append((lauf, rb[i][0], ende, (_D(ende) - _D(rb[i][0])).days, "+".join(rb[i][1]), "+".join(rb[j][2]))); i = j + 1
if _mind:
    _t = sorted(x[3] for x in _mind); _l = max(_mind, key=lambda x: x[3])
    print(f"Minderheiten (Auskunft): {len(_mind)} in {len({x[0] for x in _mind})} von {len(R)} Läufen, Dauer Mitte {q(_t, .5):.0f} Tage, über 1 Jahr {sum(1 for x in _t if x > 365) / len(_t):.0%}, "
          f"über 2 Jahre {sum(1 for x in _t if x > 730) / len(_t):.0%}, längste {_l[3]} Tage (Lauf {_l[0]}, ab {_l[1]}, {_l[4]} ~ {_l[5]}). Echt Rabin 1993 bis 1995, 781 Tage")
    if os.environ.get("VERLAUF_MINDERHEITEN"):
        for x in sorted(_mind, key=lambda x: (len(x[0]), x[0], x[1])): print("   Lauf", x[0], x[1], "bis", x[2], x[3], "Tage", x[4], "~", x[5])
else: print("Minderheiten (Auskunft): keine")

# Folgeauftrag zu v62 v2, Punkt 1. Zielrahmen wie die Zieltabelle der Berichte, je Wert mit dem Anteil der Läufe außerhalb, und je Lauf eine Zeile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zielrahmen as _zr
print()
_zr.ausgabe(R, LAUF, absurd={x[0] for v in _fall.values() for x in v})
