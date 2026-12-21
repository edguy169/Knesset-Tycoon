"""Folgeauftrag zu v22, BK mit BM. Neue Eichung der Startbindung je Milieu und Partei. Ziel: das Modell erklärt 2015 selbst, der
Ausgangswert je Partei wird klein. Unterschied zum alten Werkzeug (bind_fluegel_eich.py):
1. Gemessen wird das Startbild OHNE Ausgangswert und ohne Versatz auf der Liste gegen das echte Ergebnis im Land, dazu wie bisher
   10 Städte und 5 Sektoren. Vorher glich der Ausgangswert in jedem Schritt alles aus, die Bindung musste nichts erklären.
2. Die Verteilung auf die Flügel bleibt (Hauptpartei je Zelle, feste Prüfung test_richtung verlangt Yesh Atid vorn in der Liberalen
   Mitte und Otzma vorn bei den kompromisslosen Kahanisten). K ist wählbar, kleiner heißt flacher verteilt.
   Geprüft und verworfen: Hauptpartei des Milieus in jeder Zelle auf der Obergrenze und keine Hauptpartei je Zelle. Erklärt mehr
   (Union ohne Ausgangswert 15,6 statt 8,3 %), macht aber drei feste Prüfungen rot (Arbeitspartei vor Yesh Atid in der Liberalen Mitte).
3. Alter der Partei (Doc, Bindung wächst ein Viertel je Wahl). Höchstwert 1 minus 0,75 hoch Zahl der Wahlen vor 2015, Yesh Atid 0,25,
   Kulanu 0 (waehler.WAHLEN_VOR_2015, Ü).
Wie bisher: die übrigen Werte höchstens ein Viertel neben der Wahlgeschichte (Drusen die Hälfte), Verteilung auf die Flügel nach Nähe
mit K (S). 5. Gemessen wird im Spiel am Starttag mit dem Bonus für das Amt (strategisches Wählen), denn die Startwahl enthält ihn.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/eich_bindung.py [K=8] [schreiben]"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import numpy as np
from scipy.optimize import least_squares
from kern import waehler as W, modell as MM
sys.path.insert(0, os.path.dirname(__file__))
from hauptpartei_zelle import naehe
# Gemessen wird im Spiel am Starttag, mit dem Bonus für das Amt wie im Wahlkampf (er gehört zum Modell, die Startwahl enthält ihn)
from kern import spiel as _spiel
_s = _spiel.neues_spiel(0); W.AMT_AKTIV[0] = True
if "beta_fest" in sys.argv: pass
K = float(next((a.split("=")[1] for a in sys.argv if a.startswith("K=")), 8.0))   # (S) gemessen 2 bis 10, ab 7 bleibt die feste Prüfung der Richtung grün, siehe Bericht v23
D = W.M.D; LN = list(W.LN); MIL = list(MM.MIL); ANT = list(MM.ANT)
NAE = naehe(); GESCH = W.E["vg"]; VG0 = {m: dict(v) for m, v in W.X["vg"].items()}
GEGEN = {k for k in json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "daten", "fluegel_gegen.json"), encoding="utf-8")) if not k.startswith("_")}
FEST = ("Ultraorthodoxe",)   # dort gilt 161 (Rat nach Flügel) mit eigener Regel, bleibt wie es ist
def alter(p): return 1.0 - 0.75 ** W.WAHLEN_VOR_2015[p] if p in W.WAHLEN_VOR_2015 else 1.0
def gebunden(m, p):
    for L0, ps in W._START_LISTEN.items():
        if p in ps and len(ps) > 1:
            mit = [q for q in ps if m in MM.ZIELMILIEUS.get(q, []) and (m, q) in W.PAARE]
            if p in mit and len(mit) > 1 and p != W.ANKER.get(m): return True
    return False
def roh(m, p, werte):
    """Wert vor der Altersgrenze. Bei einer jungen Partei die Wahlgeschichte selbst (sie bestimmt, in welcher Zelle die Partei vorn
    liegt), der geeichte Wert liegt unter der Altersgrenze und trüge das nicht."""
    return max(werte[m].get(p, 0.0), GESCH.get(m, {}).get(p, 0.0)) if alter(p) < 1.0 else werte[m].get(p, 0.0)
def verteilen(werte):
    """Wert des Milieus je Partei auf die Zellen (Anteil mal Flügel). Je Anteil sammelt er sich im Flügel, dem die Partei am nächsten
    steht (Faktor exp(K mal Nähe), geteilt durch das gewogene Mittel). In jeder Zelle steht die Partei mit dem höchsten Wert auf der
    Obergrenze (Hauptpartei je Zelle, feste Prüfung test_richtung), aber nie über dem Höchstwert aus ihrem Alter."""
    out = {}
    for m in MIL:
        if m in FEST: continue
        nf = len(D["fluegel"][m]); g = W.fl_gewicht(m); gf = g / g.sum(1, keepdims=True); w = {}
        # 173, ein Gegenflügel (letzter Flügel des Entwurfs) ändert die Verteilung auf die alten Flügel nicht. Das Mittel, an dem die
        # Nähe gemessen wird, bleibt das der alten Flügel, die alten Zellen und ihre Prüfung bleiben damit gleich
        # Folgeauftrag zu v60, Punkt 2. 223 hängt den Flügel Nationalliberale hinten an. Er ist kein Gegenflügel, der Gegenflügel bleibt der
        # Flügel davor, wie beim Flügel Mitte (376). Sonst bekam der Gegenflügel eine Hauptpartei auf der Obergrenze, bei den
        # Nationalreligiösen die Moderaten Likud 1,0 statt 0,03, und test_richtung wurde rot (wie 223 im Dezember)
        neu_f = nf - 1 if (W.FLUEGEL_GEGEN and m in GEGEN) else None
        if neu_f is not None and D["fluegel"][m][neu_f]["name"] == "Nationalliberale": neu_f -= 1
        if neu_f is not None and getattr(W, "FLUEGEL_MITTE", False) and D["fluegel"][m][neu_f]["name"] == "Mitte": neu_f -= 1
        if neu_f is not None and D["fluegel"][m][neu_f]["name"] == "Nationalliberale": neu_f -= 1   # Folgeauftrag zu v60, wie oben
        if neu_f is not None and getattr(W, "FLUEGEL_QUELLEN", False) and m == "Säkulares Zentrum": neu_f = None   # 378, die Falken sind die rechte Seite der Säkularen, kein Gegenflügel   # 376, der Flügel Mitte ist kein Gegenflügel, die Regel bleibt beim Flügel davor wie bisher
        # Vorschlag zu Frage FDR (Folgeauftrag zu v60, Punkt 2, Schalter KT_AN=nl_ohne_haupt). Der Flügel Nationalliberale (223) bekommt
        # keine Hauptpartei, wie ein Gegenflügel (173). Seine Wähler hingen echt an Feiglin, nicht an einer Partei von 2015
        nl_f = next((k for k, f_ in enumerate(D["fluegel"][m]) if f_.get("name") == "Nationalliberale"), None) if "nl_ohne_haupt" in os.environ.get("KT_AN", "").split(",") else None
        if neu_f is not None:
            gf = gf.copy(); gf[:, neu_f] = 0.0; gf = gf / gf.sum(1, keepdims=True)
        for p in W.KAND[m]:
            e = np.exp(K * np.array([[NAE[(m, f, a)][p] for f in range(nf)] for a in ANT])) if nf > 1 else np.ones((len(ANT), 1))
            w[p] = np.minimum(1.0, roh(m, p, werte) * e / (gf * e).sum(1, keepdims=True))
        if nf > 1:
            for ai in range(len(ANT)):
                for f in range(nf):
                    if f == neu_f or f == nl_f: continue   # 173, ein Gegenflügel hat keine Hauptpartei, seine Wähler sind im Milieu die Minderheit ohne Heimat (FDR auch die Nationalliberalen)
                    top = max(W.KAND[m], key=lambda p: w[p][ai, f])   # Hauptpartei der Zelle nach dem Wert ohne Altersgrenze
                    if w[top][ai, f] > 0: w[top][ai, f] = 1.0
        if neu_f is not None:   # 173, im Gegenflügel liegt keine Bindung über dem, was die Wahlgeschichte des Milieus hergibt (plus ein Viertel)
            for p in W.KAND[m]:
                if p != W.ANKER.get(m): w[p][:, neu_f] = np.minimum(w[p][:, neu_f], grenzen(m, p)[1])
        if nl_f is not None:   # FDR, wie im Gegenflügel keine Bindung über dem, was die Wahlgeschichte hergibt
            for p in W.KAND[m]:
                if p != W.ANKER.get(m): w[p][:, nl_f] = np.minimum(w[p][:, nl_f], grenzen(m, p)[1])
        # 403 (Folgeauftrag zu v61, Punkt 2 c, Schalter KT_AN=nl_likud). Startbindung des Flügels Nationalliberale nach dem Doc. 223 sagt,
        # der Flügel bekommt je Partei den kleinsten Wert der vorhandenen Flügel (173). Die Eichung verteilte die Bindung stattdessen nach
        # der Nähe, und die nächste Partei von 2015 wurde Hauptpartei, in Peripherie und bei den Russischsprachigen Yisrael Beiteinu (1,0).
        # Nach der Entscheidung Pascals zu v60 wählt der Flügel 2015 Likud (Feiglin führte bis Januar 2015 Manhigut Yehudit im Likud),
        # der Likud ist deshalb seine Hauptpartei auf der Obergrenze, alle übrigen Parteien bekommen den kleinsten Wert der übrigen Flügel
        nl_k = next((k for k, f_ in enumerate(D["fluegel"][m]) if f_.get("name") == "Nationalliberale"), None) if "nl_likud" in os.environ.get("KT_AN", "").split(",") else None
        if nl_k is not None and nf > 1:
            andere = [k for k in range(nf) if k != nl_k]
            for p in W.KAND[m]:
                w[p][:, nl_k] = 1.0 if p == "Likud" else w[p][:, andere].min(axis=1)
        for p in W.KAND[m]: out[(m, p)] = np.minimum(alter(p), w[p])
    return out
FREI = [(m, p) for m in MIL if m not in FEST for p in W.KAND[m] if p != W.ANKER.get(m) and not gebunden(m, p)]
def grenzen(m, p):
    h = GESCH.get(m, {}).get(p, 0.0); s = 0.5 if m == "Drusen" else 0.25
    hi = max(2e-3, min(1.0, h + s, alter(p)))   # das Alter geht vor der Wahlgeschichte
    return min(max(0.0, h - s), hi - 1e-3), hi
LO = np.array([grenzen(m, p)[0] for m, p in FREI]); HI = np.array([grenzen(m, p)[1] for m, p in FREI])
# 173, mit den Gegenflügeln bleibt Meretz im Säkularen Zentrum mindestens auf dem Wert der Wahlgeschichte (0,7), sonst fällt die Partei
# ohne Ausgangswert unter die Hürde (feste Prüfung test_richtung)
if W.FLUEGEL_GEGEN:
    for _i, (_m, _p) in enumerate(FREI):
        if (_m, _p) == ("Säkulares Zentrum", "Meretz"): LO[_i] = max(LO[_i], GESCH[_m][_p] + 0.2); HI[_i] = max(HI[_i], LO[_i] + 0.05)   # 0,9, noch im Viertel neben der Wahlgeschichte
_t = sum(MM.ECHT_STIMMEN[L] for L in LN); ZIEL = {L: MM.ECHT_STIMMEN[L] / _t for L in LN}
NULL = {L: 0.0 for L in LN}
def setzen(x):
    werte = {m: dict(VG0[m]) for m in MIL}
    for (m, p), v in zip(FREI, x): werte[m][p] = float(v)
    w = verteilen(werte)
    for (m, p), v in w.items(): W.fl_setzen(m, p, v)
    W._partner_binden()
    return werte, w
# Wahlabsicht ohne strategisches Wählen (S aus Ü). Schnitt der 11 Umfragen der letzten Woche (6. bis 12. März 2015, Tabelle bei
# Wikipedia, Opinion polling for the 2015 Israeli legislative election), berichtigt um die Wirkung der gemeinsamen Liste vom
# 10. Dezember 2014, die dieselben Umfragen mit und ohne Liste zeigen (Panels 8. Dezember, Times of Israel 9. Dezember): Union plus 6,
# davon etwa 2,5 Stimmen von Hatnua unter der Hürde, Yesh Atid minus 3, Meretz minus 1. Also Union 23,7 minus 3,5, Yesh Atid 12,5
# plus 2,5, Meretz 5,2 plus 1. Sitze von 120
AUFR = {"Likud": 21.9, "Zionistische Union": 20.2, "Vereinte Liste": 12.6, "Yesh Atid": 15.0, "Kulanu": 8.6, "Jüdisches Heim": 12.2,
        "Shas": 7.3, "Yisrael Beiteinu": 5.5, "UTJ": 6.5, "Meretz": 6.2, "Yachad": 3.9}
_ta = sum(AUFR.values()); AUFR = {L: v / _ta for L, v in AUFR.items()}
from kern import wahl as _wahl
def bild():
    """Zwei Bilder ohne Ausgangswert. Erst die Wahlabsicht ohne Bonus für das Amt gegen AUFR, dann mit dem Bonus (Chance aus der
    Wahlabsicht ohne Bonus) gegen das Ergebnis im Land, in 10 Städten und 5 Sektoren."""
    alt = dict(W.ASC_VERSATZ); akt = W.AMT_AKTIV[0]
    for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = 0.0
    try:
        W.AMT_AKTIV[0] = 0; a0, _ = W.anteile_land(asc=NULL)
        r = [3.0 * np.array([float(a0[L]) - AUFR[L] for L in LN])]; t = {"Wahlabsicht": float(sum((float(a0[L]) - AUFR[L]) ** 2 for L in LN))}
        # feste Prüfung test_richtung: Meretz bleibt ohne Ausgangswert über der Hürde (hier mit Abstand, 5,5 % der Listenstimmen)
        r.append(np.array([20.0 * max(0.0, 0.055 - float(a0["Meretz"]))]))
        W.amt_setzen(_wahl.knessetwahl({L: float(a0[L]) for L in LN}, W.ANDERE_ANTEIL, []), W._START_LISTEN)
        W.AMT_AKTIV[0] = True
        a, _ = W.anteile_land(asc=NULL); r.append(3.0 * np.array([float(a[L]) - ZIEL[L] for L in LN])); t["Land"] = float(sum((float(a[L]) - ZIEL[L]) ** 2 for L in LN))
        for c, R in MM.STAEDTE.items():
            mix = {m: R["wb"] * D["regionen"][c]["anteile"][m] for m in MIL}
            s, _ = W.M.region(mix, ort=c); d = MM.anteile(s) - MM.anteile(np.array([R[L] for L in LN], float)); r.append(d); t["Stadt " + c] = float((d ** 2).sum())
        for k, R in MM.SEKTOREN.items():
            mix = {m: R["wb"] * f for m, f in MM.SEKTOR_MIX[k].items()}
            s, _ = W.M.region(mix, ort=k); d = MM.anteile(s) - MM.anteile(np.array([R[L] for L in LN], float)); r.append(d); t["Sektor " + k] = float((d ** 2).sum())
        return a, r, t, a0
    finally:
        W.ASC_VERSATZ.clear(); W.ASC_VERSATZ.update(alt); W.AMT_AKTIV[0] = akt
def residuen(x): setzen(x[:-1]); W.AMT_BETA = float(x[-1]); return np.concatenate(bild()[1])
def zeige(n, a): print(f"{n:24}", " ".join(f"{L[:6]} {100 * float(a[L]):4.1f}" for L in LN), flush=True)
zeige("echt", ZIEL); zeige("Wahlabsicht echt", AUFR); a0, r0, t0, w0 = bild(); zeige("heute Wahlabsicht", w0); zeige("heute mit Bonus", a0)
BETA0 = float(W.AMT_BETA)
x0 = np.concatenate([np.clip(np.array([VG0[m].get(p, 0.0) for m, p in FREI]), LO, HI), [BETA0]])
if "beta_fest" in sys.argv: LO = np.concatenate([LO, [BETA0 - 1e-6]]); HI = np.concatenate([HI, [BETA0 + 1e-6]])   # Stärke der Sammlung bleibt, wie sie im Code steht
else: LO = np.concatenate([LO, [0.5]]); HI = np.concatenate([HI, [4.0]])
# 409 (Folgeauftrag zu v63, Punkt 2, Berichtigung). Vorher lag der Startfehler vor dem Setzen in die Grenzen (Startwerte außerhalb, etwa
# Yesh Atid im Zentrum nach 398), die Rechnung hörte nach wenigen Schritten auf und behielt ein schlechteres Ergebnis. Jetzt Start in den
# Grenzen mit eigenem Fehler, Rechnung in Runden, bis der Fehler nicht mehr fällt, und das Bessere von Start und Ergebnis bleibt
_r_in = residuen(x0); f_in = float((_r_in ** 2).sum()); a1_, r1_, t1, w1_ = bild()
r1 = np.concatenate(r1_)
print(f"Startfehler vor den Grenzen {sum(float((q ** 2).sum()) for q in r0):.4f}, in den Grenzen {f_in:.4f}", flush=True)
z0 = time.time(); xb = x0.copy(); fb = f_in; nfev = 0
for _runde in range(8):
    res = least_squares(residuen, xb, bounds=(LO, HI), method="trf", diff_step=0.03, max_nfev=200, xtol=1e-6, ftol=1e-7)
    f_ = float((residuen(res.x) ** 2).sum()); nfev += res.nfev
    print(f"  Runde {_runde + 1}, Fehler {f_:.4f}, {res.nfev} Schritte", flush=True)
    if f_ < fb - 1e-5: xb, fb = res.x.copy(), f_
    else: break
if fb >= f_in: xb = x0.copy(); print("  kein Gewinn, der Start in den Grenzen bleibt", flush=True)
class _R: pass
res = _R(); res.nfev = nfev
x = xb[:-1]; W.AMT_BETA = float(xb[-1]); werte, w = setzen(x); a2, r2, t2, w2 = bild(); zeige("geeicht Wahlabsicht", w2); zeige("geeicht mit Bonus", a2)
r0 = [np.concatenate(r0)]; r1 = [r1]
print("Stärke des strategischen Wählens", BETA0, "->", round(float(xb[-1]), 2))
print(f"K {K}, {len(FREI)} freie Werte, Fehler {sum(float((q ** 2).sum()) for q in r0):.4f} -> {sum(float((q ** 2).sum()) for q in r1):.4f} -> {sum(float((q ** 2).sum()) for q in r2):.4f}, {res.nfev} Schritte, {time.time() - z0:.0f} s")
for k in t0: print(f"  {k:28s} {t0[k]:.5f} -> {t2[k]:.5f}")
print("Wert je Milieu und Partei (Wahlgeschichte, vorher, nachher, Grenzen)")
for (m, p), v, lo, hi in zip(FREI, x, LO, HI): print(f"  {m[:20]:20} {p[:16]:16} {GESCH.get(m, {}).get(p, 0.0):4.2f} {VG0[m].get(p, 0.0):5.2f} {v:5.2f}  [{lo:.2f}, {hi:.2f}]" + (" an der Grenze" if min(v - lo, hi - v) < 0.005 else ""))
# Ausgangswert danach, wie beim Import geeicht
for L in LN: W.ASC_START[L] = 0.0
W._partner_binden(); W._partner_eichen(ZIEL, runden=0)
for _ in range(60):
    if W.eich_schritt(ZIEL, lambda: W.anteile_land(asc=W.ASC_START)) <= W.EICH_TOLERANZ: break
print("Ausgangswert je Partei nach der Eichung (Liste plus Versatz):", {p: round(W.ASC_START[L] + W.START_VERSATZ.get(p, 0.0), 2) for L in LN for p in MM.LISTEN[L]})
if "schreiben" in sys.argv:
    fl = {}
    for (m, p), v in w.items():
        if len(D["fluegel"][m]) > 1: fl.setdefault(m, {})[p] = [[round(float(y), 3) for y in z] for z in v]
    if W.FLUEGEL_GEGEN:   # 173, der Entwurf der Gegenflügel hat eine eigene Datei, die Daten des Spiels bleiben
        pf = os.path.join(os.path.dirname(__file__), "..", "..", "daten", "vg_fluegel_gegen.json" if W.BIND_FAKTOR == W.BIND_STANDARD else f"vg_fluegel_gegen_bf{W.BIND_FAKTOR:g}.json")   # 352
        alt_fl = dict(W.X.get("vg_fluegel", {})); alt_fl.update(fl)
        vg = {}
        for (m, p), v in zip(FREI, x): vg.setdefault(m, {})[p] = round(float(v), 3)
        json.dump({"vg": vg, "vg_fluegel": alt_fl, "beta": round(float(W.AMT_BETA), 3)}, open(pf, "w", encoding="utf-8"), ensure_ascii=False); print("geschrieben", pf)
    else:
        pf = os.path.join(os.path.dirname(__file__), "..", "..", "daten", "exakt_ar2.json"); X = json.load(open(pf, encoding="utf-8"))
        for (m, p), v in zip(FREI, x): X["vg"].setdefault(m, {})[p] = round(float(v), 3)
        f0 = X.get("vg_fluegel", {}); f0.update(fl); X["vg_fluegel"] = f0
        json.dump(X, open(pf, "w", encoding="utf-8"), ensure_ascii=False); print("geschrieben")
