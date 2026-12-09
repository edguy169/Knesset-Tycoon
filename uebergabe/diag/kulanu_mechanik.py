"""Folgeauftrag zu v26, Punkt 2 b. Was jeder Mechanismus Kulanu von 2015 bis April 2019 bringt oder kostet, ein Lauf.
Je Halbjahr: Anteil von Kulanu im Land und je Milieu, Ausgangswert, Bindung, Beliebtheit und Versatz von Kahlon, Ressorts von Kulanu,
Druck Wohnen und Haftung von Kulanu für die Wohnkosten (Zusatz im Nutzen je Gruppe), Laune je Milieu, Neuheitsbonus, Amt.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/kulanu_mechanik.py Startwert [BIS=2019-04-08]"""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, land as LD, milieus as MI
import kern.modell as MM
D = datetime.date
s = spiel.neues_spiel(int(sys.argv[1])); A = sys.modules["abgeleitet"]
bis = D(*map(int, (sys.argv[2] if len(sys.argv) > 2 else "2019-04-08").split("-")))
M7 = ["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Russischsprachige"]
print("Gesetze, die Wohnen verbessern, und ihr Ressort:", [(g, A.G[g]["ressort"]) for g, _ in LD.VERBESSERT.get("wohnen", []) if g in A.G])
def je_milieu(j):
    R = W.M.R; st = {}
    for g, (m, a) in enumerate(MM.GRUPPEN):
        gew = W.M.D["anteile"][m][a] * W.M.D["beteiligung"][m][a] * sum(Rg["wb"] * Rg["anteile"][m] for Rg in W.M.D["regionen"].values())
        st.setdefault(m, [0.0, 0.0]); st[m][0] += gew * float(R["share_P"][g, j]); st[m][1] += gew
    return {m: 100 * a / b for m, (a, b) in st.items() if b > 0}
def stand():
    a, _ = W.anteile_land(); f = 100 * (1 - W.ANDERE_ANTEIL); j = W.PARTEIEN.index("Kulanu")
    L = next(L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if "Kulanu" in ps)
    k = next((p for p in s.politiker if p["name"] == "Moshe Kahlon"), None)
    ress = sorted(r for r, f_ in (s.regierung.get("ressorts") or {}).items() if f_ in ("KU", "Kulanu"))
    kul_min = [(p["name"], p.get("amt"), round(p["bel"])) for p in s.politiker if p.get("partei") == "Kulanu" and p.get("amt")]
    dw = {m: round(LD.druck_milieu(s, m).get("wohnen", 0), 2) for m in ("Säkulare Peripherie", "Säkulares Zentrum")}
    Z = MI.ressort_haftung(s); zk = {m[:6]: round(float(np.mean([Z[g, j] for g, (mm, an) in enumerate(MM.GRUPPEN) if mm == m])), 3) for m in M7}
    jm = je_milieu(j)
    print(s.datum, f"Kulanu {f * a.get(L, 0):.1f} %", "| je Milieu", {m[:6]: round(jm[m], 1) for m in M7},
          f"| Ausgangswert {W.PARTEI_ASC.get('Kulanu', 0):+.2f}", f"| Kahlon bel {k['bel']:.0f} bek {k['bek']:.0f} amt {k.get('amt')} Versatz {({m[:6]: round(v, 1) for m, v in (k.get('bel_m') or {}).items() if abs(v) > 0.5})}" if k else "| Kahlon weg",
          "| Ressorts", ress, "| Minister", kul_min, "| Druck Wohnen", dw, "| Haftung Kulanu", zk,
          "| Laune", {m[:6]: round(s.laune.get(m, 0) if isinstance(getattr(s, "laune", None), dict) else 0, 1) for m in M7},
          "| Bindung", {m[:6]: round(W.bindung_menge(m, "Kulanu"), 2) for m in M7}, flush=True)
stand(); n = 0
while s.datum < bis:
    spiel.woche(s); n += 1
    if n % 26 == 0: stand()
stand()
