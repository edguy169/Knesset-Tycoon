"""Wahlen je Zeitraum und Ursachen der vorgezogenen Wahlen aus den Läufen des Verlaufstests.
Aufruf: python3 uebergabe/diag/wahlen_zeitraum.py /tmp/verlauf_v110 [weitere Ordner]"""
import sys, json, glob, collections
for ordner in sys.argv[1:]:
    R = [json.load(open(f)) for f in sorted(glob.glob(ordner + "/*.json"))]; n = len(R)
    zr = lambda d: "2015-18" if d < "2019" else ("2019-22" if d < "2023" else "2023-26")
    w = collections.Counter(zr(d) for r in R for d in r["wahlen"])
    u = collections.Counter()
    for r in R:
        for x in r["neuwahl_ursachen"]:
            u["Auflösungsgesetz" if "Auflösungsgesetz" in x else ("keine Regierung" if "Regierung keine" in x else ("Bestätigung gescheitert" if "Bestätigung" in x else ("Auflösung durch den Ministerpräsidenten" if "löst" in x else ("Partner lässt platzen" if "platzen" in x or "verlässt" in x else x[:30]))))] += 1
    aus = collections.Counter(zr(x[:10]) for r in R for x in r.get("partner_weg", []))
    rs = collections.Counter(zr(x[:10]) for r in R for x in r["regierung_scheitert"] if "Neuwahl am" in x)
    print(ordner.split("/")[-1], "Läufe", n)
    print("   Wahlen je Lauf (echt 1, 5, 1):", {k: round(w[k] / n, 2) for k in ("2015-18", "2019-22", "2023-26")}, "| vorgezogen angesetzt:", {k: round(rs[k] / n, 2) for k in ("2015-18", "2019-22", "2023-26")})
    print("   Austritte und Rauswürfe je Lauf:", {k: round(aus[k] / n, 2) for k in ("2015-18", "2019-22", "2023-26")} if aus else "nicht im Lauf")
    print("   Ursachen:", dict(u.most_common(6)))
    reg = [x for r in R for x in r["regierungen"]]
    keine = sum(1 for x in reg if "keine" in x[11:27]); lk = sum(1 for x in reg if "Likud" in x and "keine" not in x[11:27])
    print("   Regierungsbildungen", len(reg), "ohne Ergebnis", keine, "| 2019-22:", sum(1 for x in reg if "2019" <= x[:4] <= "2022"), "ohne Ergebnis", sum(1 for x in reg if "2019" <= x[:4] <= "2022" and "keine" in x[11:27]))
