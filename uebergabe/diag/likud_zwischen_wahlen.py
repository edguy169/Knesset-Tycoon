"""Messskript aus dem Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/likud_zwischen_wahlen.py LAUF [weitere Angaben wie im Kopf der Schleife]"""
import sys, datetime, numpy as np; sys.path.insert(0, ".")
from kern import spiel, waehler as W
seed = int(sys.argv[1]); von = int(sys.argv[2]) if len(sys.argv) > 2 else 2019; bis = int(sys.argv[3]) if len(sys.argv) > 3 else 2023
s = spiel.neues_spiel(seed); vg0 = {pa: float(v) for pa, v in zip(W.PAARE, W.VG)}; asc0 = dict(W.ASC_VERSATZ); letzte = None
def lik(a): 
    L = next((L for L, ps in W.LISTEN.items() if "Likud" in ps), None); return 100 * a.get(L, 0.0)
def rechne(**kw):
    R_alt = W.M.R; akt = W.AMT_AKTIV[0]; zus = W.ZUSATZ; vg = np.array(W.VG, float); ver = dict(W.ASC_VERSATZ)
    try:
        if kw.get("amt") == 0: W.AMT_AKTIV[0] = 0
        if kw.get("laune") == 0: W.ZUSATZ = None
        if kw.get("bind") == 0:
            x = np.array(W.VG, float)
            for i, pa in enumerate(W.PAARE):
                if pa in vg0: x[i] = vg0[pa]
            W.VG = x
        if kw.get("asc") == 0:
            for p in list(W.ASC_VERSATZ): W.ASC_VERSATZ[p] = asc0.get(p, W.ASC_VERSATZ[p])
        a, _ = W.anteile_land()
        return lik(a)
    finally:
        W.AMT_AKTIV[0] = akt; W.ZUSATZ = zus; W.VG = vg; W.ASC_VERSATZ.clear(); W.ASC_VERSATZ.update(ver); W.M.R = R_alt
print("Datum       Likud   ohneAmt ohneLaune BindStart VersatzStart | Amt  Ansehen bek  Versatz  Bindung Likud (Trad, Periph, NatRel, Russ) | MP, Lage")
while s.datum < datetime.date(bis, 1, 1):
    spiel.woche(s)
    if s.datum.year < von: continue
    q = (s.datum.year, (s.datum.month - 1) // 3)
    if q == letzte: continue
    letzte = q
    n = next((p for p in s.politiker if p["name"] == "Benjamin Netanyahu"), None)
    bd = [W.VG[W.PAARE.index((m, "Likud"))] if (m, "Likud") in W.PAARE else -1 for m in ("Traditionelle", "Säkulare Peripherie", "Nationalreligiöse", "Russischsprachige")]
    print(s.datum, f"{rechne():6.1f} {rechne(amt=0):8.1f} {rechne(laune=0):8.1f} {rechne(bind=0):9.1f} {rechne(asc=0):9.1f}    | {W.AMT_AKTIV[0]} {n and round(n['bel']):5} {n and round(n['bek']):4} {W.ASC_VERSATZ.get('Likud', 0):7.2f}  ", " ".join(f"{x:.2f}" for x in bd), "|", (s.regierung.get("koalition") or ["-"])[0], n and n.get("partei"), n and n.get("chef"), flush=True)
