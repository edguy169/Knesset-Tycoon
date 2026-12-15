"""FBG, je Messung Mittel je Lauf: Ablehnungen mit Groll (nein_groll_log), Austritte (austritt_log), Parteiwechsel, Abspaltungen.
Aufruf fbg.py vNNN ..."""
import json, glob, sys, statistics as st
for v in sys.argv[1:]:
    R = [json.load(open(f)) for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json")]
    if not R: continue
    n = len(R); g = [len(r.get("nein_groll_log") or []) for r in R]
    print(f"{v}: Läufe {n}, Ablehnungen mit Groll je Lauf {sum(g)/n:.1f}, Austritte {sum(len(r.get('austritt_log') or []) for r in R)/n:.1f}, "
          f"Wechsel {sum(r.get('wechsel') or 0 for r in R)/n:.1f}, Parteiwechsel (Liste) {sum(len(r.get('parteiwechsel') or []) for r in R)/n:.1f}, "
          f"Abspaltungen {sum(r.get('abspaltungen') or 0 for r in R)/n:.2f}")
