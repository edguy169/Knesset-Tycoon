"""FBU. Zusammenhang zwischen Sperre Netanyahus und Absturz des Likud unter 12 Sitze. Aufruf sperre_absturz.py vNNN [vNNN]"""
import json, glob, sys, re
def likud(w): return sum(int(m.group(2)) for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1]) if "Likud" in m.group(1).strip().split("+"))
T = {}
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f))
        sp = next((u[:10] for u in d.get("urteile", []) if "Netanyahu" in u and "gesperrt" in u), None)
        ab = next((w[:10] for w in d["wahl_ergebnisse"] if w[:4] >= "2016" and likud(w) < 12), None)
        k = ("gesperrt" if sp else "nicht gesperrt", "Absturz" if ab else "kein Absturz")
        T[k] = T.get(k, 0) + 1
        if sp and ab: T["Sperre vor Absturz"] = T.get("Sperre vor Absturz", 0) + (sp < ab)
print(T)
