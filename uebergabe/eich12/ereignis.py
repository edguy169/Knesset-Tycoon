"""Eichrunde 1.2, Ziel 11. Wie stark bewegt ein Ereignis Parteien, Beteiligung und Wichtigkeit. Derselbe Lauf mit und ohne Ereignis, verglichen
4, 13 und 26 Wochen danach. python ereignis.py <Startwert> <anschlag|ueberfall|unruhen|protest> [Datum]"""
import os, sys, datetime, warnings, random
warnings.filterwarnings("ignore")
WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, WURZEL); os.chdir(WURZEL)
from kern import spiel, waehler as W, land as LD, themen as TH, umfragen as U
saat, was = int(sys.argv[1]), sys.argv[2]; tag = datetime.date.fromisoformat(sys.argv[3] if len(sys.argv) > 3 else "2016-10-03")
def stand(s):
    a, bet = W.anteile_land(asc=W.setze_listen(getattr(s, "listen", None) or W._START_LISTEN)); g = {m: dict(W.M.D["gewichte"][m]) for m in W.MIL}
    return {L: 100 * float(x) for L, x in a.items()}, {m: 100 * float(b) for m, (_, b) in U._anteile_milieu().items()}, g, [t[0] for t in s.themen]
def lauf(mit):
    s = spiel.neues_spiel(saat); aus = []; n = None
    while n is None or n < 26:
        spiel.woche(s)
        if n is not None:
            n += 1
            if n in (4, 13, 26): aus.append(stand(s))
        elif s.datum >= tag:
            n = 0
            if mit:
                if was == "anschlag": LD._anschlag_aerger(s, 80, "Judäa und Samaria")
                if was == "ueberfall": LD._anschlag_aerger(s, 100, "Hamas")
                if was == "unruhen": LD.unruhen_beginnen(s, "Arabische Bürger", random.Random(1))
                if was == "protest": s.reize.append(["Säkulares Zentrum", -30.0, "regierung", 0.0, None, "beschluss"]); s.empoerung["Säkulares Zentrum"] = min(100, s.empoerung["Säkulares Zentrum"] + 40)
    return aus
A, B = lauf(False), lauf(True)
for w, a, b in zip((4, 13, 26), A, B):
    d = sorted(((b[0].get(L, 0) - a[0].get(L, 0), L) for L in a[0]), key=lambda x: -abs(x[0]))[:6]
    print(was, saat, f"{w} Wochen | Parteien", " ".join(f"{L} {x:+.1f}" for x, L in d), "| Beteiligung", " ".join(f"{m[:10]} {b[1][m] - a[1][m]:+.1f}" for m in W.MIL), "| Sicherheit", " ".join(f"{m[:6]} {b[2][m]['S'] - a[2][m]['S']:+.0f}" for m in W.MIL), "| Themen", a[3], b[3])
