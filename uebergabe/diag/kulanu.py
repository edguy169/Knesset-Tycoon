"""Woher kommen Kulanus Wähler und warum bleiben sie. Ein Lauf bis April 2019, je Halbjahr Anteil im Land, in der Regierung oder nicht,
Druck Wohnen, dazu am Ende die Stimmen je Milieu und die Teile des Nutzens gegen den Likud.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/kulanu.py Startwert"""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, land as LD
import kern.modell as MM
D = datetime.date
s = spiel.neues_spiel(int(sys.argv[1])); n = 0
def stand(titel):
    a, _ = W.anteile_land(); f = 100 * (1 - W.ANDERE_ANTEIL); R = W.M.R; j = W.PARTEIEN.index("Kulanu"); jl = W.PARTEIEN.index("Likud")
    L = next(L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if "Kulanu" in ps)
    koal = s.regierung.get("koalition") or ()
    fin = next((p.get("partei") for p in s.politiker if p.get("amt") == "Finanzen"), None)
    print(titel, s.datum, f"Kulanu {f * a.get(L, 0):.1f} % (Liste {L}) | in der Regierung {'KU' in koal or 'Kulanu' in koal} {koal[:1]} | Finanzen {fin} | Ausgangswert {W.PARTEI_ASC.get('Kulanu', 0):+.2f} | Druck Wohnen {max(LD.druck_milieu(s, m).get('wohnen', 0) for m in LD.MIL):.2f}")
    return R, j, jl
R, j, jl = stand("Start")
def je_milieu(R, j):
    st = {}
    for g, (m, a) in enumerate(MM.GRUPPEN):
        gew = W.M.D["anteile"][m][a] * W.M.D["beteiligung"][m][a] * sum(Rg["wb"] * Rg["anteile"][m] for Rg in W.M.D["regionen"].values())
        st[m] = st.get(m, 0.0) + gew * float(R["share_P"][g, j])
    tot = sum(st.values()); return {m[:14]: round(100 * v / tot) for m, v in st.items() if v / tot > 0.02}
print("   Stimmen von Kulanu nach Milieu in %:", je_milieu(R, j), "| Likud:", je_milieu(R, jl))
while s.datum < D(2019, 4, 8):
    spiel.woche(s); n += 1
    if n % 26 == 0: stand("  ")
R, j, jl = stand("Ende")
print("   Stimmen von Kulanu nach Milieu in %:", je_milieu(R, j))
V = W.V; P = W.P; Z = W.ZUSATZ
for m in ("Säkulare Peripherie", "Traditionelle", "Säkulares Zentrum"):
    for an in ("prag", "prinz"):
        g = MM.GRUPPEN.index((m, an)); out = []
        for p in ("Kulanu", "Likud", "Yesh Atid"):
            jj = W.PARTEIEN.index(p); l = MM.P_LISTE[jj]
            out.append(f"{p[:6]} Nähe {float((V['issue'][g, jj] * V['wts'][g]).sum()):+.2f} Bindung {W.bindung_menge(m, p):.2f} Kandidat {float(V['cand'][g, l]) + float(np.asarray(V['cand_p'])[g, jj]):+.2f} Laune und Themen {float(Z[g, jj]) if Z is not None else 0:+.2f} Anteil {100 * float(R['share_P'][g, jj]):.0f} %")
        print("  ", m[:12], an, " | ".join(out))
