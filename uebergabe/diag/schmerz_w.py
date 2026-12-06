"""Schmerzgrenze der Wirtschaft für Gruppen in der Mitte der Spanne (Vorschlag). Welche Paare aus Gruppe und Partei kommen neu in Frage,
und wie stark ist Meretz im Land mit vollem, halbem, viertel und ohne Ausgangswert (die anderen Parteien behalten ihren).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/schmerz_w.py an|aus"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import kern.modell as MM
MM.W_SCHMERZ_MITTE[0] = sys.argv[1] == "an"   # im Spiel aus (Testschalter KT_W_SCHMERZ=1)
from kern import waehler as W, spiel
s = spiel.neues_spiel(0)
listen = {L: list(ps) for L, ps in W._START_LISTEN.items()}
W.anteile_land(asc=W.setze_listen(listen))
ok = {(m, a, p): round(float(W.V["ok"][g, j].mean()), 2) for g, (m, a) in enumerate(MM.GRUPPEN) for j, p in enumerate(W.PARTEIEN)}
import json; json.dump({"|".join(k): v for k, v in ok.items()}, open(f"/tmp/ok_{sys.argv[1]}.json", "w"), ensure_ascii=False)
f = 100 * (1 - W.ANDERE_ANTEIL); alt = W.PARTEI_ASC["Meretz"]
print("Schalter", sys.argv[1], "Ausgangswert Meretz", round(alt, 2))
for k in (1, 0.5, 0.25, 0):
    W.PARTEI_ASC["Meretz"] = alt * k
    a, _ = W.anteile_land(asc=W.setze_listen(listen))
    print(f"   Ausgangswert mal {k}: Meretz {f * a['Meretz']:.2f} %, Zionistische Union {f * a['Zionistische Union']:.2f}, Yesh Atid {f * a['Yesh Atid']:.2f}")
W.PARTEI_ASC["Meretz"] = alt
R = W.M.R
a, _ = W.anteile_land(asc=W.setze_listen(listen)); R = W.M.R
print("   Haredim je Gruppe (Shas, UTJ, Yachad, Likud, Jüdisches Heim) in %:")
for g, (m, a_) in enumerate(MM.GRUPPEN):
    if m == "Ultraorthodoxe": print("     ", a_, " ".join(f"{p[:6]} {100 * float(R['share_P'][g, W.PARTEIEN.index(p)]):4.1f}" for p in ("Shas", "UTJ", "Yachad", "Likud", "Jüdisches Heim", "Tkuma", "Otzma")))
print("   Startwahl:", {L: round(f * v, 2) for L, v in a.items() if L in ("Shas", "UTJ", "Yachad", "Meretz", "Likud")}, "Ausgangswerte", {p: round(W.PARTEI_ASC[p], 2) for p in ("Shas", "UTJ", "Yachad", "Otzma", "Likud", "Awoda")})
