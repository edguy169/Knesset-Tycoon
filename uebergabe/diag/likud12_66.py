"""Folgeauftrag zu v65, Punkt 3. Likud unter 12 in zwei Ständen auf denselben Startwerten, erste Wahl unter 12, Sieger rechts, letzte
Ereignisse davor. Aufruf likud12_66.py ORDNER_A ORDNER_B"""
import json, sys, glob, os
def li(w): return {l: k for l, k in (w[1].items() if isinstance(w, (list, tuple)) else [])}
def lesen(d, i):
    sys.path.insert(0, "tests/verlauf"); import zielrahmen as Z
    r = json.load(open(f"{d}/{i}.json")); W = [w for w in r["wahl_ergebnisse"] if w[:4] >= "2016"]
    for w in W:
        L = Z._liste(w); k = sum(v for n, v in L.items() if "Likud" in n.split("+"))
        if k < 12: return r, w[:10], k, sorted(L.items(), key=lambda x: -x[1])[:5]
    return r, None, None, None
if __name__ == "__main__":
    A, B = sys.argv[1:3]; ids = sorted(int(os.path.basename(f)[:-5]) for f in glob.glob(B + "/[0-9]*.json"))
    a = {i: lesen(A, i) for i in ids}; b = {i: lesen(B, i) for i in ids}
    ja = {i for i in ids if a[i][1]}; jb = {i for i in ids if b[i][1]}
    print("A", len(ja), "B", len(jb), "beide", sorted(ja & jb), "nur A", sorted(ja - jb), "nur B", sorted(jb - ja))
    for n, x, q in (("B", b, jb), ("A", a, ja)):
        for i in sorted(q):
            r, t, k, g = x[i]
            print(n, i, t, "Likud", k, g)
            print("     ", [y[:95] for y in r["spaltungen"] if y[:10] < t and ("Likud" in y or "gründet" in y)][-4:], "| Chef", [y for y in r.get("chefwechsel", []) if "Likud" in str(y) and str(y[0] if isinstance(y, list) else y)[:10] < t][-2:])
    import collections, re
    R = lambda r: [(y[:10], y[11:]) for y in r.get("schicksal", []) if "löst sich" in y]
    for n, x, q in (("A", a, ja), ("B", b, jb)):
        frueh = [i for i in q if x[i][1] < "2023"]; print(n, "vor 2023", sorted(frueh), "Jahre", sorted(collections.Counter(x[i][1][:4] for i in q).items()))
        ab = lambda i, t: any("gründet" in y and y[:10] < t and re.search(r"Sa'ar|Regev|Barkat|Danon|Galant|Shalom|Bedarf Likud|Erdan|Katz", y) or "ab von Likud" in y and y[:10] < t for y in x[i][0]["spaltungen"])
        ch = lambda i, t: any("Likud" in str(y) and str(y[0] if isinstance(y, list) else y)[:10] < t for y in x[i][0].get("chefwechsel", []))
        print("   Likud-Leute mit eigener Partei davor", sum(ab(i, x[i][1]) for i in q), "Wechsel an der Spitze davor", sum(ch(i, x[i][1]) for i in q), "eins von beiden", sum(ab(i, x[i][1]) or ch(i, x[i][1]) for i in q), "von", len(q))
        rest = [i for i in ids if i not in q]; T = "2024-06-01"
        print("   zum Vergleich die übrigen Läufe bis Juni 2024, eigene Partei", sum(ab(i, T) for i in rest), "Wechsel", sum(ch(i, T) for i in rest), "von", len(rest))
        print("   Auflösungen vor der Wahl je Lauf", [(k, round(v / len(q), 2)) for k, v in collections.Counter(z[1][:40] for i in q for z in R(x[i][0]) if z[0] < x[i][1]).most_common(6)], "| übrige bis Juni 2024", [(k, round(v / len(rest), 2)) for k, v in collections.Counter(z[1][:40] for i in rest for z in R(x[i][0]) if z[0] < T).most_common(6)])
