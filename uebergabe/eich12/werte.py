"""Eichrunde 1.2, Zielwerte aus einem oder mehreren Ordnern mit Läufen (lauf.py). python werte.py ORDNER [ORDNER …]"""
import json, sys, glob, os, statistics as st, collections, datetime
MIL = {"SZ": "Säkulares Zentrum", "SP": "Säkulare Peripherie", "TR": "Traditionelle", "NR": "Nationalreligiöse", "UO": "Ultraorthodoxe", "RU": "Russischsprachige", "AR": "Arabische Bürger", "DR": "Drusen"}
ST = {"Likud", "Awoda", "Hatnua", "Hadash", "Ra'am", "Balad", "Ta'al", "Yesh Atid", "Kulanu", "Jüdisches Heim", "Tkuma", "Shas", "Yisrael Beiteinu", "UTJ", "Meretz", "Otzma", "Zehut", "Yachad"}
q = lambda x, a: sorted(x)[min(len(x) - 1, int(a * len(x)))] if x else None
def med(x): return round(st.median(x), 1) if x else "-"
def band(x): return f"{med(x)} ({q(x, .1)} bis {q(x, .9)})" if x else "-"
def D(x): return datetime.date.fromisoformat(x[:10])
def teile(L, w): return w["listen"].get(L) or ([L] if L in ST or "+" not in L else L.split("+"))
def psitz(w, p): return w["parteien"].get(p, 0)
def lauf(E):
    o = {}; W = [w for w in E["wahlen"]]; o["wahlen"] = W
    return o
def zeile(n, werte): print(f"| {n} | " + " | ".join(str(x) for x in werte) + " |")
O = sys.argv[1:]; ids = sorted(set.intersection(*[{os.path.basename(f)[:-5] for f in glob.glob(o + "/*.json")} for o in O]), key=lambda x: int(x) if x.isdigit() else 0)
R = {o: [json.load(open(f"{o}/{i}.json")) for i in ids] for o in O}
if __name__ == "__main__":
    print(len(ids), "gemeinsame Läufe", "| Fehler", [sum(bool(e["fehler"]) for e in R[o]) for o in O]); zeile("Wert", [os.path.basename(o) for o in O]); zeile("---", ["---"] * len(O))
    for a, b in ((2015, 2018), (2019, 2020), (2021, 2022), (2023, 2024), (2025, 2027)):
        for p in ("Likud", "Yisrael Beiteinu", "Kulanu"):
            zeile(f"{p} Sitze {a} bis {b}", [band([psitz(w, p) for e in R[o] for w in e["wahlen"][1:] if a <= D(w["datum"]).year <= b]) for o in O])
    zeile("Likud je Umfrage ab 2023 unter 20 (%)", [round(100 * st.mean([sum(n for L, n in u.items() if "Likud" in L) < 20 for e in R[o] for d, u in e["umfragen"] if d[:4] >= "2023"] or [0])) for o in O])
    zeile("Wahlen bis Ende 2027", [band([len(e["wahlen"]) for e in R[o]]) for o in O])
    def neu(e):
        g = {}
        for w in e["wahlen"][1:]:
            for p, n in w["parteien"].items():
                if p not in ST: g.setdefault(p, n)
        return g
    zeile("Partei Gantz erste Wahl", [band([neu(e)["Partei Gantz"] for e in R[o] if "Partei Gantz" in neu(e)]) + f" in {sum('Partei Gantz' in neu(e) for e in R[o])}" for o in O])
    zeile("andere neue Parteien erste Wahl", [band([n for e in R[o] for p, n in neu(e).items() if p != "Partei Gantz"]) for o in O])
    zeile("größte neue Partei je Lauf", [band([max([w["parteien"].get(p, 0) for w in e["wahlen"][1:] for p in w["parteien"] if p not in ST] or [0]) for e in R[o]]) for o in O])
    zeile("Listen von 1 bis 3,25 % je Wahl ab 2016", [round(st.mean([sum(1 <= x < 3.25 for x in w["anteile"].values()) for e in R[o] for w in e["wahlen"][1:]] or [0]), 2) for o in O])
    zeile("Protestparteien, Läufe mit einer", [sum(any("Protest" in (y.get("typen") or {}).values() for y in e["jahre"]) for e in R[o]) for o in O])
    def lste(e, a): return [any(set(a) <= set(ps) for ps in w["listen"].values()) for w in e["wahlen"][1:]]
    for n, a in (("Awoda mit Hatnua", ("Awoda", "Hatnua")), ("Gantz mit Yesh Atid", ("Partei Gantz", "Yesh Atid")), ("Shas mit UTJ", ("Shas", "UTJ")), ("Ra'am mit Hadash", ("Ra'am", "Hadash"))): zeile(f"{n} zusammen (% der Wahlen)", [round(100 * st.mean([x for e in R[o] for x in lste(e, a)] or [0])) for o in O])
    def volle(e): return [max([len({"Hadash", "Ra'am", "Balad", "Ta'al"} & set(ps)) for ps in w["listen"].values()] or [0]) == 4 for w in e["wahlen"][1:]]
    zeile("Vereinte Liste vollständig (% der Wahlen)", [round(100 * st.mean([x for e in R[o] for x in volle(e)] or [0])) for o in O])
    zeile("arabische Sitze", [band([sum(psitz(w, p) for p in ("Hadash", "Ra'am", "Balad", "Ta'al")) for e in R[o] for w in e["wahlen"][1:]]) for o in O])
    zeile("stärkste Liste haredisch (% der Wahlen)", [round(100 * st.mean([bool(set(teile(max(w["sitze"], key=w["sitze"].get), w)) & {"Shas", "UTJ"}) for e in R[o] for w in e["wahlen"][1:]] or [0]), 1) for o in O])
    def spr(e):
        out = []; u = e["umfragen"]
        for (d, a), (d2, b) in zip(u, u[1:]):
            if set(a) and (D(d2) - D(d)).days <= 60: out += [abs(a[L] - b[L]) for L in set(a) & set(b)]
        return out
    zeile("Umfragesprung gleicher Liste, Schnitt / 95 %", [(lambda x: f"{round(st.mean(x), 2)} / {q(x, .95)} / über 4 {round(100 * st.mean([y > 4 for y in x]), 1)} %")([y for e in R[o] for y in spr(e)] or [0]) for o in O])
    w0 = lambda e: e["wahlen"][0]
    def anteil_waehler(e, p, m):   # Wähler der Partei je Milieu braucht die Größe der Milieus, hier Anteil der Partei im Milieu
        return w0(e)["milieus"][m].get(p, 0)
    zeile("Kulanu 2015 im SZ/SP/TR %", ["/".join(str(med([anteil_waehler(e, "Kulanu", MIL[k]) for e in R[o]])) for k in ("SZ", "SP", "TR")) for o in O])
    zeile("Regierungschefs", [collections.Counter(g[1] for e in R[o] for g in e["regierungen"] if g[1]).most_common(4) for o in O])
