"""Folgeauftrag zu v26, Punkt 2 b. Zerlegung von Kulanu an einem Stichtag (Wahlabsicht, als wäre Wahl, wie im Verlaufstest).
Ein Lauf bis zum Stichtag, dann je Mechanismus einzeln zurückgesetzt und neu gerechnet, danach wieder hergestellt.
  Ausgangswert   Ausgangswert von Kulanu wie am Start (vor dem Abklingen)
  Kahlon         Bekanntheit und Ansehen von Kahlon wie am Start
  Laune          Zusatz im Nutzen von Kulanu (Laune mit der Regierung, Haftung für Ressorts, Reize) 0
  Amt            Bonus für das Amt des Regierungschefs aus
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/kulanu_zerlegung.py STICHTAG Startwert ..."""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
import kern.modell as MM
D = datetime.date
stich = D(*map(int, sys.argv[1].split("-")))
MIL = ["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Russischsprachige", "Drusen"]
def kulanu(s):
    a, _ = W.anteile_land(); f = 100 * (1 - W.ANDERE_ANTEIL)
    L = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if "Kulanu" in ps), None)
    lik = next((L for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items() if "Likud" in ps), None)
    R = W.M.R; j = W.PARTEIEN.index("Kulanu"); mil = {}
    for g, (m, an) in enumerate(MM.GRUPPEN):
        if m not in MIL: continue
        gew = W.M.D["anteile"][m][an] * W.M.D["beteiligung"][m][an] * sum(Rg["wb"] * Rg["anteile"][m] for Rg in W.M.D["regionen"].values())
        x = mil.setdefault(m, [0.0, 0.0]); x[0] += gew * float(R["share_P"][g, j]); x[1] += gew
    out_m = {m: 100 * x[0] / x[1] for m, x in mil.items()}
    try:
        mix = {m: 1000.0 * x for m, x in MM.SEKTOR_MIX["Entwicklungsstädte"].items()}
        st_, t_ = W.M.region(mix); v_ = st_ / st_.sum(); out_m["Entwicklungsstädte"] = 100 * float(v_[W.LN.index(L)])
    except Exception: pass
    return f * a.get(L, 0.0), f * a.get(lik, 0.0), out_m
for sw in sys.argv[2:]:
    s = spiel.neues_spiel(int(sw))
    k0 = next(p for p in s.politiker if p["name"] == "Moshe Kahlon"); start_kahlon = (k0["bek"], k0["bel"])
    asc0 = W.PARTEI_ASC.get("Kulanu", 0.0)
    while s.datum < stich: spiel.woche(s)
    ls = getattr(s, "listen", None) or W._START_LISTEN
    if not any("Kulanu" in ps for ps in ls.values()): print(sw, "Kulanu nicht mehr da"); continue
    W.setze_listen(ls)
    basis = kulanu(s); out = {"Stand": basis}
    # Ausgangswert
    alt = (W.PARTEI_ASC.get("Kulanu"), W.ASC_VERSATZ.get("Kulanu"))
    W.PARTEI_ASC["Kulanu"] = asc0; W.setze_listen(ls); out["Ausgangswert wie am Start"] = kulanu(s)
    W.PARTEI_ASC["Kulanu"] = alt[0]; W.setze_listen(ls)
    # Kahlon
    k = next((p for p in s.politiker if p["name"] == "Moshe Kahlon"), None)
    if k:
        ka = (k["bek"], k["bel"], dict(k.get("bel_m") or {})); k["bek"], k["bel"] = start_kahlon; k["bel_m"] = {}
        from kern import beliebtheit as BE
        try: BE._bel_off_setzen(s)
        except Exception: pass
        kand_alt = dict(MM.KANDIDATEN)
        for L_, t_ in list(MM.KANDIDATEN.items()):
            if t_ and t_[0] == "Moshe Kahlon": MM.KANDIDATEN[L_] = (t_[0], start_kahlon[0], start_kahlon[1], t_[3])
        W.setze_listen(ls)
        out["Kahlon wie am Start"] = kulanu(s)
        MM.KANDIDATEN.clear(); MM.KANDIDATEN.update(kand_alt)
        k["bek"], k["bel"], k["bel_m"] = ka
        try: BE._bel_off_setzen(s)
        except Exception: pass
        W.setze_listen(ls)
    # Laune und Haftung
    if W.ZUSATZ is not None:
        j = W.PARTEIEN.index("Kulanu"); z = W.ZUSATZ[:, j].copy(); W.ZUSATZ[:, j] = 0.0; out["Zusatz 0 (Laune, Haftung)"] = kulanu(s); W.ZUSATZ[:, j] = z
    # Teile des Zusatzes für Kulanu, Mittel über die Gruppen je Milieu (Nutzen)
    from kern import milieus as MI, themen as TH
    j = W.PARTEIEN.index("Kulanu"); jl = W.PARTEIEN.index("Likud")
    def mz(Z, jj):
        return {m.split()[-1][:6]: round(float(np.mean([Z[g, jj] for g, (mm, an) in enumerate(MM.GRUPPEN) if mm == m])), 3) for m in MIL[:4]}
    teile = {}
    for nm_, fn_ in (("Haftung", MI.ressort_haftung), ("Koalitionsärger", MI.koalitionsaerger), ("Gespräche", MI.gespraech_aerger), ("Koalitionserwartung", MI.koalitionserwartung), ("Themen", TH.nutzen), ("Personal regional", MI.regionales_personal)):
        try: teile[nm_] = fn_(s)
        except Exception as e: teile[nm_] = None; print("   Fehler", nm_, repr(e)[:80])
    if W.ZUSATZ is not None:
        rest = W.ZUSATZ.copy()
        for x in teile.values():
            if x is not None: rest = rest - x
        teile["Laune, Reize, Erstwähler (Rest)"] = rest
        teile["Zusatz gesamt"] = W.ZUSATZ
    a0 = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0; out["ohne Bonus für das Amt"] = kulanu(s); W.AMT_AKTIV[0] = a0
    b = basis[0]
    print(f"Lauf {sw} {s.datum} Kahlon Start bek {start_kahlon[0]:.0f} bel {start_kahlon[1]:.0f}, jetzt", (k["bek"], round(k["bel"]), {m[:6]: round(v) for m, v in (k.get("bel_m") or {}).items() if abs(v) >= 1}) if k else "-")
    for t, (ku, li, mil) in out.items():
        print(f"   {t:28s} Kulanu {ku:5.2f} % ({ku - b:+5.2f}) Likud {li:5.2f} | " + " ".join(f"{m.split()[-1][:6]} {v:4.1f}" for m, v in mil.items()), flush=True)
    for nm_, Z_ in teile.items():
        if Z_ is not None: print(f"   Nutzen {nm_:32s} Kulanu {mz(Z_, j)} Likud {mz(Z_, jl)}")
