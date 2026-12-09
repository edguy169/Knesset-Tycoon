"""Gegenproben 230: Beliebtheit des Ministerpräsidenten je Milieu (Aufzeichnung beliebtheit_mp, Landeswert plus Versatz je Milieu).

Aufruf: python3 uebergabe/diag/beliebtheit_mp.py ORDNER
Gibt je Ministerpräsident (Name) Mitte der Läufe aus: Landeswert und Versatz je Milieu am Anfang und am Ende seiner Amtszeit,
dazu Netanyahu je Jahr.
"""
import glob, json, os, statistics as st, sys

M = ["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Ultraorthodoxe", "Russischsprachige", "Arabische Bürger"]
K = {m: m.split()[-1][:6] for m in M}


def zeile(werte):
    return " ".join(f"{K[m]} {st.median(werte[m]):+5.1f}" for m in M if werte[m])


def main(o):
    anfang = {}; ende = {}; jahr = {}
    for f in sorted(glob.glob(os.path.join(o, "*.json"))):
        d = json.load(open(f))
        r = d.get("beliebtheit_mp") or []
        amt = []   # zusammenhängende Amtszeiten
        for x in r:
            if len(x) < 5:
                continue
            if not amt or amt[-1][0][1] != x[1]:
                amt.append([])
            amt[-1].append(x)
            if "Netanyahu" in x[1]:
                jahr.setdefault(x[0][:4], []).append(x)
        for a in amt:
            if len(a) < 3:
                continue
            anfang.setdefault(a[0][1], []).append(a[1]); ende.setdefault(a[0][1], []).append(a[-1])
    for nm in sorted(anfang, key=lambda n: -len(anfang[n])):
        for was, L in (("Anfang", anfang[nm]), ("Ende", ende[nm])):
            w = {m: [x[4].get(m, 0.0) for x in L] for m in M}
            print(f"{nm[:22]:22} {was:6} n {len(L):2} Land {st.median(x[3] for x in L):5.1f}  {zeile(w)}")
    print()
    for j in sorted(jahr):
        L = jahr[j]; w = {m: [x[4].get(m, 0.0) for x in L] for m in M}
        print(f"Netanyahu {j} Land {st.median(x[3] for x in L):5.1f}  {zeile(w)}")


if __name__ == "__main__":
    main(sys.argv[1])
