"""Wie sieht Ta'al Anfang 2019 die Hürde (Folgeauftrag zu v8, Punkt 7). Anteile im Land in % für Ta'al allein, Hadash mit Ta'al,
Ra'am mit Balad und die Liste zu viert, dazu die Chance zu scheitern, wie das Ereignis Listen sie rechnet (block3.pfall), und die
Wohnpreise und Kahlons Ansehen für Punkt 3. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/tibi_huerde.py Startwert [...]"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, land as LD
B = sys.modules.get("block3") or __import__("kern.vt.block3", fromlist=["x"])
AR = ["Hadash", "Ta'al", "Ra'am", "Balad"]
for sw in sys.argv[1:]:
    s = spiel.neues_spiel(int(sw))
    while s.datum < datetime.date(2019, 1, 7): spiel.woche(s)
    ls = {L: list(ps) for L, ps in s.listen.items()}; rest = {L: ps for L, ps in ls.items() if not set(ps) & set(AR)}
    da = [p for p in AR if any(p in ps for ps in ls.values())]
    def bild(teile):
        l2 = dict(rest); l2.update({"+".join(t): list(t) for t in teile})
        a, _ = W.anteile_land(asc=W.setze_listen(l2)); return {"+".join(t): 100 * a["+".join(t)] * (1 - W.ANDERE_ANTEIL) for t in teile}
    try:
        vier = bild([da]); einzeln = bild([[p] for p in da])
        paar = bild([["Hadash", "Ta'al"], ["Ra'am", "Balad"]]) if len(da) == 4 else {}
    finally: W.anteile_land(asc=W.setze_listen(ls))
    f = lambda d: {k: f"{v:.1f} % (scheitert {100 * B.pfall(v):.0f} %)" for k, v in d.items()}
    k = next(p for p in s.politiker if "Kahlon" in p["name"]); wp = sum(s.wohnpreis[r] / LD.WOHNPREIS0[r] for r in s.wohnpreis) / len(s.wohnpreis)
    print(f"## Lauf {sw}, Listen jetzt {[L for L in ls if set(ls[L]) & set(AR)]}"); print("   zu viert", f(vier)); print("   einzeln", f(einzeln)); print("   zwei Paare", f(paar))
    print(f"   Wohnpreise gegen 2015 im Mittel der Regionen {wp:.2f}, Kahlon Amt {k.get('amt')}, Ansehen {k['bel']:.0f}, Kulanu Haftung {dict((a, b) for a, b in (getattr(s, 'haftung_stand', {}) or {}).items() if 'Kulanu' in a)}")
