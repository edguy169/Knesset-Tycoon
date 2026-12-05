"""Warum sind neue Parteien schwach. Stand Ende 2018, Probepartei eines bekannten Gründers (wie die Probeumfrage), mit einzeln
geänderten Größen. Ausgangswert wie eine alte Partei, ohne Abzug an der Hürde, volle Sichtbarkeit, Bindung wie eine Abspaltung.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/neue_partei_nutzen.py Startwert [Name des Gründers]"""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, politiker as PO, listenereignis as LE
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1])); wer = sys.argv[2] if len(sys.argv) > 2 else "Gideon Sa'ar"
while s.datum < datetime.date(2018, 12, 3): spiel.woche(s)
p = next(x for x in s.politiker if x["name"] == wer)
listen = {L: list(ps) for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items()}
mils = PO.ziele_aus_chef(p)
def probe(asc=0.0, wirk=None, sicht=None, mutter=None, gm=(), bek=None, bel=None):
    name = "__probe__"
    alt = dict(PAARE=list(W.PAARE), VG=np.array(W.VG, float), ZUSATZ=W.ZUSATZ, ASC=W.ASC_AKTUELL, R=getattr(W.M, "R", None), WIRK=dict(W.WIRK), SICHT=dict(W.SICHT))
    try:
        W.neue_partei(name, p["pos"], mils, mutter=mutter, gruppen_milieus=gm, asc=asc)
        MM.KANDIDATEN[name] = (p["name"], bek or p["bek"], bel or p["bel"], p["milieu"]); MM.KAND_POS[name] = dict(p["pos"])
        W.CHEF_AKTUELL[name] = MM.KANDIDATEN[name]
        if wirk is not None: W.WIRK[name] = wirk
        if sicht is not None: W.SICHT[name] = sicht
        L2 = dict(listen); L2[name] = [name]
        a, _ = W.anteile_land(asc=W.setze_listen(L2))
        return 100 * a.get(name, 0.0) * (1 - W.ANDERE_ANTEIL)
    finally:
        if name in W.PARTEIEN: W.PARTEIEN.remove(name)
        W.M.D["positionen"].pop(name, None); MM.ZIELMILIEUS.pop(name, None); MM.KURZ.pop(name, None)
        for k in W.M.D["kerninteressen"]: k["parteien"].pop(name, None)
        MM.KLIENTEL.discard(name); MM.NEUE_PARTEIEN.discard(name); W.PARTEI_ASC.pop(name, None)
        MM.KANDIDATEN.pop(name, None); MM.KAND_POS.pop(name, None); MM.LISTEN_KOPF.pop(name, None)
        W.CHEF_AKTUELL.pop(name, None); W.CHEF_BEIM_START.pop(name, None)
        W.PAARE = alt["PAARE"]; W.VG = alt["VG"]; MM.P_LISTE = np.zeros(len(W.PARTEIEN), int); W.P_LISTE = MM.P_LISTE
        W.setze_listen(listen); W.ZUSATZ = alt["ZUSATZ"]; W.ASC_AKTUELL = alt["ASC"]; W.M.R = alt["R"]
        W.WIRK.clear(); W.WIRK.update(alt["WIRK"]); W.SICHT.clear(); W.SICHT.update(alt["SICHT"])
V = LE.partei_anteile(s)
print(s.datum, wer, "Partei", p["partei"], "Bekanntheit", p["bek"], "Ansehen", round(p["bel"]), "Zielmilieus", mils)
print("Ausgangswert der alten Parteien (halbiert je Wahl):", {k: round(v, 2) for k, v in sorted(W.PARTEI_ASC.items(), key=lambda z: -z[1]) if abs(v) > 0.01})
print("Sichtbarkeit (Parteien ohne Sitz):", {k: round(v, 2) for k, v in W.SICHT.items()}, "| Abzug an der Hürde:", {k: round(v, 2) for k, v in W.WIRK.items() if v < -0.02})
print("Stärke der alten Parteien %:", {k: round(v, 1) for k, v in sorted(V.items(), key=lambda z: -z[1])[:9]})
print(f"neue Partei wie im Spiel (Ausgangswert 0, keine Bindung)        {probe():5.2f} %")
print(f"  mit Abzug an der Hürde 0,4 (voll)                             {probe(wirk=-0.4):5.2f} %")
print(f"  mit Abzug 0,2                                                 {probe(wirk=-0.2):5.2f} %")
for a in (0.5, 1.0, 1.5, 2.0): print(f"  Ausgangswert {a:3.1f}                                              {probe(asc=a):5.2f} %")
print(f"  Sichtbarkeit 0,5                                              {probe(sicht=0.5):5.2f} %")
print(f"  Bekanntheit 95, Ansehen 75                                    {probe(bek=95, bel=75):5.2f} %")
mu = p["partei"] or p.get("ex_partei")
if mu: print(f"  als Abspaltung von {mu} mit halber Bindung in den Zielmilieus  {probe(mutter=mu, gm=tuple(mils)):5.2f} %")
print("Kandidat geprüft:", [(b, e, round(probe(bek=b, bel=e), 2)) for b, e in ((30, 30), (65, 30), (65, 55), (65, 90), (99, 90))], "eta", W.PP.get("eta") if hasattr(W, "PP") else None)
