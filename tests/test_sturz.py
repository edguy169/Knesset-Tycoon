"""Entscheidung von Pascal vom 25. Dezember 2026 (425, 426). Blockiert ein Partner, versucht auch ein Computer als Oppositionsführer eine
Alternativregierung, und er verhandelt dabei allein. Mit umgebauten Sitzen (ZU und Mitte stark genug, Kulanu blockiert) muss sie stehen,
mit den Sitzen von 2015 nicht. Dazu, Sitze in Stadträten bringen kein Monatsgeld."""
import sys, os, warnings
warnings.filterwarnings("ignore"); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel, koalition as K, finanzen as F
from kern.regierung import _V as V

def test_sturz():
    s = spiel.neues_spiel(1)
    for _ in range(61): spiel.woche(s)
    alt = s.regierung["koalition"]; assert alt[0] == "Likud" and "Kulanu" in alt and not s.regierung.get("minderheit"), alt
    p = "Likud"; assert abs(F._monatsgeld(s, p) - 0.06 * s.fin_einheit * (F.partei_sitze(s)[p] + 1)) < 1e-6
    assert any(r.get(p) for r in s.raete.values()), "Likud sitzt in Räten, sonst prüft das nichts"
    s.zufrieden["Kulanu"] = 1.0; assert K.partner_blockiert(s)
    assert not K.misstrauen(s, nur_opposition=True) and s.regierung["koalition"] == alt and s.misstrauen_pause > s.datum
    neu = {"Likud": 26, "Zionistische Union": 32, "Yesh Atid": 15, "Meretz": 6, "Kulanu": 12, "Vereinte Liste": 6, "Jüdisches Heim": 6, "Shas": 6, "Yisrael Beiteinu": 6, "UTJ": 5}
    s.sitze.update(neu); V.SITZE.update({f: n for f, n in K.sitze_f(s).items() if f in V.SITZE}); assert sum(s.sitze.values()) == 120
    s.misstrauen_pause = None; s.eigene_umfragen.clear(); wahl = [d for d, x in s.chronik if x.startswith("Knessetwahl")][-1]
    s.umfragen = [x for x in s.umfragen if x[0] <= wahl] + s.umfragen[-1:]   # die alten Umfragen passen nicht zu den umgebauten Sitzen
    n = 0
    for n in range(1, 13):   # der verdeckte Wert der Partner ist Zufall, ein einzelner Versuch darf scheitern
        s.misstrauen_pause = None; s.verdeckt_regierung = None
        if K.misstrauen(s, nur_opposition=True): break
        assert s.regierung["koalition"] == alt
    else: raise AssertionError("keine Alternativregierung in 12 Versuchen trotz 65 möglicher Sitze")
    print("Versuche", n)
    k = s.regierung["koalition"]; print("neue Regierung", k); assert k[0] == "ZU" and "Likud" not in k and sum(K.sitze_f(s)[x] for x in k) >= 61
    assert V.NUR[0] is None and not V.NICHT and not K.wuerde_sprengen(s, {"combo": k, "kopf": k[0], "halter": s.regierung["ressorts"]})

if __name__ == "__main__": test_sturz(); print("ok")
