"""Messskript zum Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/partner_zufriedenheit.py LAUF AB BIS
Zeigt jede Woche, in der sich die Zufriedenheit eines Koalitionspartners um mindestens 4 Punkte ändert, mit den Meldungen der Woche,
dazu Neuwahlanreiz des Regierungschefs und Sitze der Koalition. Nur lesen."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel
seed = int(sys.argv[1]); ab = datetime.date.fromisoformat(sys.argv[2]); bis = datetime.date.fromisoformat(sys.argv[3])
s = spiel.neues_spiel(seed); alt = {}; n0 = len(s.chronik)
while s.datum < bis:
    spiel.woche(s)
    z = dict(getattr(s, "zufrieden", {}) or {}); neu = [x for d, x in s.chronik[n0:]]; n0 = len(s.chronik)
    if s.datum >= ab:
        d = {k: round(z[k] - alt.get(k, z[k])) for k in z if abs(z[k] - alt.get(k, z[k])) >= 4}
        import os
        wichtig = [x[:95] for x in neu if os.environ.get("DIAG_ALLES") or any(w in x for w in ("wirft", "verlässt", "tritt der Regierung", "Erweiterung", "löst die Knesset", "Auflösung", "Gesetz", "Urteil", "Bestätigung", "Regierung "))]
        if d or any(("wirft" in x or "verlässt" in x or "löst" in x or "Erweiterung" in x) for x in wichtig):
            koal = s.regierung.get("koalition") or ()
            print(seed, s.datum, "Koalition", "+".join(koal), sum(s.sitze.get(k, 0) for k in koal) if hasattr(s, "sitze") else "", "| Zufriedenheit", {k: round(v) for k, v in z.items()}, "| Änderung", d, "| Anreiz", {k: round(v) for k, v in (getattr(s, "anreiz", None) or {}).items() if abs(v) > 5}, "|", " ; ".join(wichtig)[:420], flush=True)
    alt = z
