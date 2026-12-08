import json, glob, os, sys
def fam(name):
    ps = name.split("+")
    def f1(p):
        if p == "Likud": return "Likud"
        if p in ("Jüdisches Heim", "Tkuma", "Otzma", "Zehut", "JH") or "Bennett" in p or "Feiglin" in p: return "nationalreligiös"
        if p in ("Shas", "UTJ", "Yachad"): return "Haredim"
        if p == "Kulanu": return "Kulanu"
        if p in ("Yisrael Beiteinu", "YB"): return "Yisrael Beiteinu"
        if p in ("Yesh Atid", "YA") or "Gantz" in p or "Barak" in p: return "Mitte"
        if p in ("Awoda", "Hatnua", "Zionistische Union", "ZU", "Meretz"): return "links"
        if p in ("Hadash", "Ta'al", "Balad", "Ra'am", "Vereinte Liste"): return "arabisch"
        if any(k in p for k in ("Danon", "Regev", "Sa'ar", "Barkat", "Netanyahu", "Bedarf Likud")): return "aus dem Likud"
        return "sonstige"
    return f1(ps[0]), [f1(p) for p in ps]
for ordner in sys.argv[1:]:
    summe = {}; n = 0; lk_mit = 0
    for f in glob.glob(ordner + "/*.json"):
        r = json.load(open(f)); e = next((x for x in r["wahl_ergebnisse"] if "2019" <= x[:4] <= "2020"), None)
        if not e: continue
        n += 1
        for t in e.split("Knessetwahl ")[1].split(", "):
            name, z = t.rsplit(" ", 1); k, alle = fam(name)
            if "Likud" in alle and len(alle) > 1: lk_mit += 1; k = "Likud"
            summe[k] = summe.get(k, 0) + int(z)
    print(ordner, "erste Wahl 2019 oder 2020,", n, "Läufe, Mittel der Sitze:", {k: round(v / n, 1) for k, v in sorted(summe.items(), key=lambda x: -x[1])}, "| Likud auf gemeinsamer Liste in", lk_mit)
print("echt April 2019: Likud 35, Mitte 35, Haredim 16, arabisch 10, links 10, nationalreligiös 5 (dazu 6,0 % unter der Hürde), Yisrael Beiteinu 5, Kulanu 4")
