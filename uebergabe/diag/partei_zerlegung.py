"""Folgeauftrag zu v27. Zerlegung einer Partei kurz vor der ersten Knessetwahl ab 2019 (Wahlabsicht wie im Verlaufstest, eine Woche vor
dem Wahltag). Je Milieu und Entwicklungsstädte, dazu je Mechanismus einzeln zurückgesetzt und danach wieder hergestellt.
  Ausgangswert 0     Ausgangswert der Partei (bei neuen Parteien der Neuheitsbonus) auf 0
  Chef neutral       Beliebtheit des Spitzenkandidaten 50 (Kandidat ohne Wirkung über das Ansehen)
  ohne Amt           Bonus für das Amt des Regierungschefs aus
  Zusatz 0           Zusatz im Nutzen der Partei 0 (Laune, Themen, Ärger)
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/partei_zerlegung.py PARTEI Startwert ..."""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
import kern.modell as MM
D = datetime.date
partei = sys.argv[1]
def anteil(s):
    a, _ = W.anteile_land(); f = 100 * (1 - W.ANDERE_ANTEIL)
    ls = getattr(s, "listen", None) or W._START_LISTEN
    L = next((L for L, ps in ls.items() if partei in ps), None)
    if L is None: return None
    R = W.M.R; j = W.PARTEIEN.index(partei) if partei in W.PARTEIEN else None; l = W.LN.index(L); mil = {}
    for g, (m, an) in enumerate(MM.GRUPPEN):
        gew = W.M.D["anteile"][m][an] * W.M.D["beteiligung"][m][an] * sum(Rg["wb"] * Rg["anteile"][m] for Rg in W.M.D["regionen"].values())
        x = mil.setdefault(m, [0.0, 0.0]); x[0] += gew * float(R["share_P"][g, j]); x[1] += gew
    out = {m: 100 * x[0] / x[1] for m, x in mil.items() if x[1] > 0}
    try:
        mix = {m: 1000.0 * x for m, x in MM.SEKTOR_MIX["Entwicklungsstädte"].items()}
        st_, t_ = W.M.region(mix); v_ = st_ / st_.sum(); out["Entwicklungsstädte"] = 100 * float(v_[l])
    except Exception: pass
    return L, f * a.get(L, 0.0), out
for sw in sys.argv[2:]:
    s = spiel.neues_spiel(int(sw)); erst = None
    _ab = D(*map(int, os.environ.get("ZERLEG_AB", "2019-01-01").split("-")))   # Bericht v33, erste Wahl ab diesem Tag
    while s.datum < D(2027, 1, 1):
        t = s.termine.get("knesset")
        if t and t >= _ab and (t - s.datum).days <= 7: break
        spiel.woche(s)
    ls = getattr(s, "listen", None) or W._START_LISTEN
    if not any(partei in ps for ps in ls.values()): print(sw, s.datum, partei, "nicht da"); continue
    W.setze_listen(ls); basis = anteil(s); out = {"Stand": basis}
    alt = W.PARTEI_ASC.get(partei, 0.0); W.PARTEI_ASC[partei] = 0.0; W.setze_listen(ls); out["Ausgangswert 0"] = anteil(s); W.PARTEI_ASC[partei] = alt; W.setze_listen(ls)
    L = basis[0]; kalt = dict(MM.KANDIDATEN); k = MM.KANDIDATEN.get(L)
    if k: MM.KANDIDATEN[L] = (k[0], k[1], 50.0, k[3]); W.setze_listen(ls); out["Chef neutral (Ansehen 50)"] = anteil(s); MM.KANDIDATEN.clear(); MM.KANDIDATEN.update(kalt); W.setze_listen(ls)
    a0 = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0; out["ohne Amt"] = anteil(s); W.AMT_AKTIV[0] = a0
    if W.ZUSATZ is not None and partei in W.PARTEIEN:
        j = W.PARTEIEN.index(partei); z = W.ZUSATZ[:, j].copy(); W.ZUSATZ[:, j] = 0.0; out["Zusatz 0"] = anteil(s); W.ZUSATZ[:, j] = z
    # woher die Stimmen kommen, die Partei praktisch aus der Wahl genommen (Ausgangswert −20), Änderung der übrigen Listen im Land
    a0_, _ = W.anteile_land(); f0_ = 100 * (1 - W.ANDERE_ANTEIL)
    W.PARTEI_ASC[partei] = -20.0; W.setze_listen(ls); a1_, _ = W.anteile_land(); f1_ = 100 * (1 - W.ANDERE_ANTEIL)
    W.PARTEI_ASC[partei] = alt; W.setze_listen(ls)
    woher = sorted(((L_, f1_ * a1_.get(L_, 0) - f0_ * a0_.get(L_, 0)) for L_ in a0_ if L_ != basis[0]), key=lambda x: -x[1])
    print(f"Lauf {sw} {s.datum} woher (Gewinn der anderen ohne die Partei, Punkte):", ", ".join(f"{L_} {x:+.2f}" for L_, x in woher if abs(x) >= 0.1))
    print(f"Lauf {sw} {s.datum} Wahl {s.termine.get('knesset')} Liste {L} Ausgangswert {alt:+.2f} Kandidat {k} Ziel {MM.ZIELMILIEUS.get(partei)} Position {W.M.D['positionen'].get(partei)}")
    b = basis[1]
    for t_, x in out.items():
        if x is None: continue
        print(f"   {t_:26s} {x[1]:5.2f} % ({x[1] - b:+5.2f}) | " + " ".join(f"{m.split()[-1][:6]} {v:4.1f}" for m, v in x[2].items()), flush=True)
