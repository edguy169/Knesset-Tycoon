"""FAK (Folgeauftrag zu v35, Punkt 4). Anteile der arabischen Parteien allein (listenereignis.partei_anteile) und der Liste Ra'am mit
Balad (April 2019), mit dem Netz im Negev (299) bei verschiedenen Anteilen, am selben Spielstand. Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 KT_AN=netz_negev python3 uebergabe/diag/netz_eichung.py Startwert Jahr Monat Anteil1,Anteil2,..."""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, listenereignis as LE
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
while s.datum < datetime.date(int(sys.argv[2]), int(sys.argv[3]), 1): spiel.woche(s)
AR = ("Hadash", "Ta'al", "Ra'am", "Balad")
alt = {L: list(ps) for L, ps in s.listen.items()}
print(s.datum, "Listen", {L: ps for L, ps in alt.items() if any(p in AR for p in ps)})
for a in [float(x) for x in sys.argv[4].split(",")]:
    MM.NETZ.clear()
    if a > 0: MM.NETZ[("Arabische Bürger", "Restregion Süd")] = ("Ra'am", a)
    al = LE.partei_anteile(s)
    # April 2019, Ra'am mit Balad, Hadash mit Ta'al, alle anderen wie geltend
    l19 = {L: [p for p in ps if p not in AR] for L, ps in alt.items()}; l19 = {L: ps for L, ps in l19.items() if ps}
    l19["Ra'am-Balad"] = ["Ra'am", "Balad"]; l19["Hadash-Ta'al"] = ["Hadash", "Ta'al"]
    for p in W.PARTEIEN:
        if not any(p in ps for ps in l19.values()): l19[p] = [p]
    W.setze_listen(l19); a19, _ = W.anteile_land(); W.setze_listen(alt)
    a0, _ = W.anteile_land()
    print(f"Netz {a:.2f}: allein {{{', '.join(f'{p} {al.get(p, 0):.2f}' for p in AR)}}}, Ra'am-Balad {100 * a19.get('Ra' + chr(39) + 'am-Balad', 0) * (1 - W.ANDERE_ANTEIL):.2f}, Hadash-Ta'al {100 * a19.get('Hadash-Ta' + chr(39) + 'al', 0) * (1 - W.ANDERE_ANTEIL):.2f}, geltende Listen {{{', '.join(f'{L} {100 * x * (1 - W.ANDERE_ANTEIL):.2f}' for L, x in a0.items() if any(q in AR for q in alt.get(L, [])))}}}")
MM.NETZ.clear()
