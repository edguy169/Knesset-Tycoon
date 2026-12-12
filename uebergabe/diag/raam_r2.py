"""R2 (Folgeauftrag zu v34). Ra'am im Verlauf bis 2021, auf der Liste und allein. Je Stichtag Chef von Ra'am, Anteile der vier arabischen
Parteien getrennt gefragt (listenereignis.partei_anteile), Anteil an den vier, und die Zerlegung des Nutzens der Islamisch-Konservativen
bei getrennten Listen (wie arab_nutzen.py). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/raam_r2.py Startwert"""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, politiker as PO, listenereignis as LE
import kern.modell as MM
D = datetime.date
fang = {}; alt = W.M.gleichgewicht
def gl(Q, V, *a, **k):
    r = alt(Q, V, *a, **k)
    if "Q" not in fang and V.get("konz_f") is not None: fang.update(Q=dict(Q), V=dict(V), R=r, P=list(W.PARTEIEN), PL=np.array(MM.P_LISTE))
    return r
W.M.gleichgewicht = gl
AR = ("Hadash", "Ta'al", "Ra'am", "Balad")
def zeige(fl_namen):
    Q, V, R, PP = fang["Q"], fang["V"], fang["R"], fang["P"]; G = len(MM.GRUPPEN)
    def feld(k):
        x = Q.get(k); return np.zeros((G, len(PP))) if x is None else (lambda y: y if y.ndim == 2 else np.repeat(y[None, :], G, 0))(np.array(x, float))
    B = np.array(Q["fix_B"]); kf = V["konz_f"]; tf = Q.get("teilung_f"); m = "Arabische Bürger"
    FL = W.M.D["fluegel"][m]
    for f in range(len(FL)):
        if not any(n in FL[f]["name"] for n in fl_namen): continue
        for an in MM.ANT:
            g = MM.GRUPPEN.index((m, an)); tau = float(V["tau"][g]); w = V["wts"][g, 243 * f:243 * (f + 1)]
            zeile = []
            for p in AR:
                if p not in PP: continue
                j = PP.index(p); l = int(fang["PL"][j])
                nae = float((V["issue"][g, j, 243 * f:243 * (f + 1)] * w).sum() / w.sum()); bind = Q["delta"] * min(V["cap"][g], B[g, j] * kf[g, j, f]) / 100
                kand = float(V["cand"][g, l]) + float(np.asarray(V["cand_p"])[g, j]); wirk = feld("wirk")[g, j]
                teil = (tf[g, j, f] if tf is not None else feld("teilung")[g, j]) / tau
                zeile.append(f"{p} {100 * float(R['share_PF'][g, f, j]):.1f} % (Nähe {nae:.2f}, Bind {bind:.2f}, Kand {kand:.2f}, Wirk {wirk:.2f}, Teil {teil:.2f})")
            print(f"   {FL[f]['name'][:22]} {an}: " + " | ".join(zeile))
s = spiel.neues_spiel(int(sys.argv[1]))
for J, M_, T in ((2015, 12, 7), (2017, 12, 4), (2019, 12, 2), (2021, 1, 4)):
    while s.datum < D(J, M_, T): spiel.woche(s)
    ch = PO.chef(s, "Ra'am"); ab = next((x for x in s.politiker if x["name"] == "Mansour Abbas"), None)
    a = LE.partei_anteile(s); sa = sum(a.get(p, 0) for p in AR) or 1
    L = next((ps for ps in s.listen.values() if "Ra'am" in ps), None)
    print(s.datum, "Liste", L, "Chef Ra'am", ch and (ch["name"], round(ch["bek"]), round(ch["bel"])), "Abbas", ab and (ab.get("partei"), round(ab["bek"]), round(ab["bel"]), bool(ab.get("chef"))))
    print("   allein in %", {p: round(a.get(p, 0), 2) for p in AR}, "Anteil an den vier", {p: round(100 * a.get(p, 0) / sa) for p in AR})
    alt_l = {k: list(v) for k, v in s.listen.items()}
    fang.clear(); W.setze_listen({p: [p] for p in W.PARTEIEN}); W.anteile_land(); zeige(("Islam",)); W.setze_listen(alt_l)
