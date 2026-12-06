"""Diagnose (Folgeauftrag zu v10, Punkt 1). Warum ein schwacher Chef nicht herausgefordert wird. Je Halbjahr 2016 bis 2018 für die
Arbeitspartei: ist der Chef schwach, wer könnte antreten, welche Bedingung fehlt. Dazu alle Meldungen zu Herausforderungen.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/herausforderung.py LAUF [PARTEI]"""
import sys, datetime; sys.path.insert(0, '.')
from kern import spiel, politiker as PO, beliebtheit as BL
l = int(sys.argv[1]); partei = sys.argv[2] if len(sys.argv) > 2 else "Awoda"
s = spiel.neues_spiel(l); letzt = None
while s.datum < datetime.date(2019, 1, 1):
    spiel.woche(s)
    h = (s.datum.year, s.datum.month < 7)
    if s.datum.year >= 2016 and h != letzt:
        letzt = h; ch = PO.chef(s, partei)
        if not ch: continue
        bil = PO._sitz_bilanz(s, partei); sw = BL.umfrage_schwach(s, partei); nw = getattr(s, "wahlen_gezaehlt", 0)
        print(f"## {s.datum} Chef {ch['name']} ({ch['typ']}) Bek {ch['bek']:.0f} Bel {ch['bel']:.0f} Wert {PO.pw(ch):.0f} | Bilanz {bil} schwach nach Umfragen {sw} | Ruhe bis {s.ruhe_bis.get(partei)}")
        kand = sorted([q for q in PO.aktive(s, partei) if q is not ch], key=lambda p: -PO.pw(p))[:6]
        fav = next((p for p in sorted([q for q in PO.aktive(s, partei) if not PO._gesperrt(s, q)], key=lambda p: -PO.pw(p)) if p is not ch), None)
        for p in kand:
            t = p["typ"]; w = p.get("wartet"); fehlt = []
            if PO._gesperrt(s, p): fehlt.append("gesperrt")
            if w is True or (isinstance(w, int) and w >= nw): fehlt.append("wartet bis zur Wahl")
            if t == "Egoist":
                if p["bek"] < 0.8 * ch["bek"]: fehlt.append("Bekanntheit unter 80 % des Chefs")
            elif t == "Volkstribun":
                if p["bel"] < ch["bel"] + 10: fehlt.append("nicht 10 beliebter")
            elif t == "Überzeugter":
                if p["groll_partei"].get(partei, 0) < 60: fehlt.append(f"Groll gegen Partei {p['groll_partei'].get(partei, 0):.0f} unter 60")
                if p["bek"] < 50: fehlt.append("Bekanntheit unter 50")
            elif t == "Karrierist":
                if p is not fav: fehlt.append("nicht Favorit")
                if PO.pw(p) < 0.8 * PO.pw(ch): fehlt.append("Wert unter 80 % des Chefs")
            elif t == "Strippenzieher": fehlt.append("braucht Groll 40 in der halben Partei")
            else: fehlt.append("Typ fordert nie heraus")
            print(f"##    {p['name']} ({t}) Bek {p['bek']:.0f} Bel {p['bel']:.0f} Wert {PO.pw(p):.0f} | fehlt {', '.join(fehlt) or 'nichts'}")
for d, x in s.chronik:
    if partei in x and ("fordert" in x or "stürzt" in x or "wird Chef" in x or "tritt" in x and "Chef" in x or "Vorsitz" in x): print("## Chronik", d, x[:200])
