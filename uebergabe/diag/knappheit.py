"""Folgeauftrag zu v21, Punkt 2 a. Strategisches Wählen am Stichtag April 2019 je Lauf des Verlaufstests. Knappheit, Chance der
beiden stärksten Bewerber, Lager, Sitze des Likud und der kleinen Rechten ohne und mit dem Bonus für das Amt.
Aufruf nach dem Verlaufstest: python3 uebergabe/diag/knappheit.py [Stichtag, sonst 2019a] [Ordner, sonst /tmp/verlauf]"""
import json, glob, sys
tag = sys.argv[1] if len(sys.argv) > 1 else "2019a"
R = [json.load(open(f)) for f in sorted(glob.glob((sys.argv[2] if len(sys.argv) > 2 else "/tmp/verlauf") + "/*.json"), key=lambda x: int(x.split("/")[-1][:-5]))]
RE = ("Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Zehut", "Partei Bennett", "Partei Ben-Gvir", "Partei Smotrich")
def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))] if v else None
def band(v): return f"{q(v, .1)}, {q(v, .5)}, {q(v, .9)}"
def kl(L): return sum(n for k, n in L.items() if any(x in k for x in RE) and "Likud" not in k)
Z = []
print("Lauf Knappheit  Bewerber 1 und 2 (Chance)                  Lager A / B Sitze   Likud ohne / mit Bonus   kleine Rechte ohne / mit   rechts unter der Hürde ohne / mit   größte Mitte")
for i, r in enumerate(R):
    st = r.get(tag) or {}; am = st.get("amt"); w = st.get("wahl") or {}
    if not am: continue
    o = am["ohne"]; Lw = w.get("listen") or {}; Lo = o.get("listen") or {}
    lg = am.get("lager") or {}
    sa = sum(n for k, n in Lw.items() if lg.get(k) == "A"); sb = sum(n for k, n in Lw.items() if lg.get(k) == "B")
    kand = am["kand"][:2]
    Z.append(dict(knapp=am["knapp"], bonus=w.get("likud", 0) - o.get("likud", 0), lo=o.get("likud", 0), lw=w.get("likud", 0), ko=kl(Lo), kw=kl(Lw),
                  uo=o["unter"]["rechts"], uw=w["unter"]["rechts"], sa=sa, sb=sb, mm=w.get("mitte_max", 0), c1=kand[0][1] if kand else 0))
    print(f"{i:3}   {am['knapp']:5.2f}    {', '.join(f'{p[:14]} {c:.2f}' for p, c in kand):44} {sa:4.0f} / {sb:<4.0f}        {o.get('likud', 0):5.1f} / {w.get('likud', 0):<5.1f}           {kl(Lo):3.0f} / {kl(Lw):<3.0f}               {o['unter']['rechts']:4.1f} / {w['unter']['rechts']:<4.1f}                  {w.get('mitte_max', 0):3.0f}")
if Z:
    print(f"\n{len(Z)} Läufe, unten, Mitte, oben. Knappheit {band([z['knapp'] for z in Z])} | Chance des Ersten {band([z['c1'] for z in Z])} | Lager A {band([z['sa'] for z in Z])} | Lager B {band([z['sb'] for z in Z])}")
    print(f"Likud ohne Bonus {band([z['lo'] for z in Z])} | mit Bonus {band([z['lw'] for z in Z])} | Bonus in Sitzen {band([round(z['bonus'], 1) for z in Z])}")
    print(f"kleine Rechte ohne Bonus {band([z['ko'] for z in Z])} | mit Bonus {band([z['kw'] for z in Z])} | rechts unter der Hürde in % ohne {band([z['uo'] for z in Z])} | mit {band([z['uw'] for z in Z])}")
    for lo, hi in ((0, .5), (.5, .8), (.8, 1.01)):
        zz = [z for z in Z if lo <= z["knapp"] < hi]
        if zz: print(f"   Knappheit {lo} bis {hi}: {len(zz)} Läufe, Bonus des Likud Mitte {q([round(z['bonus'], 1) for z in zz], .5)}, Likud mit Bonus Mitte {q([z['lw'] for z in zz], .5)}, größte Liste der Mitte {q([z['mm'] for z in zz], .5)}")
