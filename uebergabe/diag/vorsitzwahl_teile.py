"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 16:07 Uhr, Punkt 3). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/vorsitzwahl_teile.py LAUF [ENDE JJJJ-MM-TT]
Zerlegt jede Wahl des Vorsitzes im Likud, in der Netanyahu als Amtsinhaber antritt. Je Kandidat, nach Mitgliedern gewichtet,
Grundwert (Bekanntheit und Ansehen), Herkunft (Milieu und Anteil), Nähe in der Sache, beim Amtsinhaber dazu Groll der Gruppen,
Bilanz (Sitze und Umfragen) und Bonus des Ministerpräsidenten. Rechnet nur nach, die Wahl selbst bleibt unberührt."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, politiker as PO, waehler as W
seed = int(sys.argv[1]); ende = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2026, 12, 28)
s = spiel.neues_spiel(seed); NAME = "Benjamin Netanyahu"; alt = PO.vorsitzwahl
def teile(p, m, an, partei):
    bel_ = p["bel"] - p.get("ruhe_recht", 0.0) - p.get("stoss_recht", 0.0) + p.get("abnutzung", 0.0)
    ans_ = 50 + (bel_ - 50) * p["bek"] / 100
    grund = (p["bek"] + 3 * ans_) * 5 / 4 / 5
    herk = 0.5 * (20 if p["milieu"] == m else 0) + 0.5 * (10 if PO.ANT_KURZ.get(p["anteil"]) == an else 0)
    return grund, herk, PO.naehe_gruppe(p, m, partei)
def neu(sp, partei, kand, rnd, amt=None):
    if partei == "Likud" and amt is not None and amt["name"] == NAME and len(kand) > 1:
        f = PO.FRAKTION_DER_PARTEI.get(partei); grs = PO.gruppen(f) if f else []
        ges = sum(w for _, _, w in grs) or 1
        bil = max(0.0, min(15.0, PO._sitz_bilanz(sp, partei)))
        from kern import beliebtheit as BL
        uv = min(15.0, BL.umfrage_verlust(sp, partei)); mp = PO.MP_BONUS if amt.get("amt") == "Ministerpräsident" else 0.0
        print(seed, sp.datum, "Wahl des Vorsitzes, Feld", [(p["name"][:28], p["typ"], p["milieu"][:12], "bek %d bel %d" % (p["bek"], p["bel"])) for p in kand])
        print("   Amtsinhaber: Bilanz Sitze %+.1f, Umfragen %+.1f, Bonus Ministerpräsident %+.1f, Amt %s" % (bil, -uv, mp, amt.get("amt")))
        print("   Gruppen (Milieu, Anteil, Gewicht, Groll):", [(m[:10], an, round(w / ges, 2), round(sp.gruppen_groll.get((f, m, an), 0.0))) for m, an, w in grs])
        for p in kand:
            g = h = n = gr = 0.0
            for m, an, w in grs:
                a, b, c = teile(p, m, an, partei); g += a * w / ges; h += b * w / ges; n += c * w / ges
                if p is amt: gr += sp.gruppen_groll.get((f, m, an), 0.0) / 2 * w / ges
            zus = (bil - uv + mp) if p is amt else (10 if p["typ"] == "Strippenzieher" else 0)
            print("   %-30s Grundwert %.1f, Herkunft %+.1f, Nähe %+.1f, Groll der Gruppen %+.1f, Bilanz und Amt %+.1f, Summe %.1f" % (p["name"][:30], g, h, n, -gr, zus, g + h + n - gr + zus))
    r = alt(sp, partei, kand, rnd, amt=amt)
    if partei == "Likud" and amt is not None and amt["name"] == NAME and len(kand) > 1:
        print("   Ergebnis erste Runde", {k[:22]: round(v, 2) for k, v in r[1].items()}, "| Sieger", r[0]["name"], flush=True)
    return r
PO.vorsitzwahl = neu
while s.datum < ende:
    spiel.woche(s)
    p = next((q for q in s.politiker if q["name"] == NAME), None)
    if p is None or p.get("status") != "aktiv" or not p.get("chef"): break
