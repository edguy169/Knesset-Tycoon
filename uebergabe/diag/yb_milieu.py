"""YB je Wahlzeitraum, Anteil der Liste mit YB bei den Russischsprachigen und in der Säkularen Peripherie (Mitte über die Läufe,
letzte Wahl im Zeitraum), dazu Läufe mit eigener Partei YB bis Ende 2022. Aufruf yb_milieu.py vNNN ..."""
import json, glob, sys, statistics as st
FEN = [("2015", "2015-01-01", "2015-12-31"), ("2016-2020", "2016-01-01", "2020-12-31"), ("2021-2022", "2021-01-01", "2022-12-31"), ("2023-2026", "2023-01-01", "2026-12-31")]
for v in sys.argv[1:]:
    R = [json.load(open(f)) for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json")]
    out = []
    for name, a, b in FEN:
        ru = []; sp = []
        for r in R:
            w = [x for x in r.get("milieu_wahl") or [] if a <= x[0] <= b]
            if not w: continue
            mw = w[-1][1]
            f_ = lambda m: sum(s for L, s in mw.get(m, {}).items() if "Yisrael Beiteinu" in L.split("+"))
            ru.append(f_("Russischsprachige")); sp.append(f_("Säkulare Peripherie"))
        if ru: out.append(f"{name} Ru {st.median(ru):.1f} SP {st.median(sp):.1f} ({len(ru)})")
    print(v, " | ".join(out))
