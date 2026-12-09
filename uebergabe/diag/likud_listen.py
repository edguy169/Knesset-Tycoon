"""Messskript zum Bericht v24 (9. Dezember 2026, Auftrag Punkt 2). Gemeinsame Listen mit dem Likud an allen Knessetwahlen ab 2016
(aus wahl_ergebnisse), je Stand die Partner, das Jahr, und ob die Liste beim Ereignis Listen neu entstand (Auslöser aus listen_grund)
oder eine alte Liste fortgesetzt wurde. Aufruf: python3 uebergabe/diag/likud_listen.py ORDNER [ORDNER ...]"""
import json, glob, sys, collections, re
def neu_name(p): return "Partei (neu)" if p.startswith("Partei ") else p
for o in sys.argv[1:]:
    n = 0; wahlen = 0; partner = collections.Counter(); grund = collections.Counter(); jahr = collections.Counter(); art = collections.Counter(); bsp = []
    for f in sorted(glob.glob(o + "/*.json"), key=lambda x: int(x.split("/")[-1].split(".")[0])):
        d = json.load(open(f)); lauf = f.split("/")[-1].split(".")[0]
        gr_ = sorted((t[:10], g) for t, g in d.get("listen_grund", []))
        import datetime as _dt
        def grund_zu(tag):   # listen_grund steht eine Woche nach der Wahl im Lauf (Messung nach dem Wochenschritt)
            t0 = _dt.date.fromisoformat(tag)
            for t, g in gr_:
                if 0 <= (_dt.date.fromisoformat(t) - t0).days <= 14: return g
            return None
        for z in d.get("wahl_ergebnisse", []):
            tag = z[:10]
            if tag < "2016": continue
            wahlen += 1
            teile = z.split(" Knessetwahl ", 1)[1].split(", ")
            for t in teile:
                m = re.match(r"(.+) (\d+)$", t)
                if not m: continue
                ps = m.group(1).split("+")
                if "Likud" not in ps or len(ps) < 2: continue
                n += 1; jahr[tag[:4]] += 1
                for p in ps:
                    if p != "Likud": partner[neu_name(p)] += 1
                g = next((v for k, v in (grund_zu(tag) or {}).items() if set(k.split("+")) == set(ps)), None)
                if g is None: art["fortgesetzt oder ohne Eintrag"] += 1
                else:
                    art["neu beim Ereignis Listen"] += 1
                    for p, w in g.items(): grund[(neu_name(p), w)] += 1
                if len(bsp) < 10: bsp.append(f"Lauf {lauf} {tag} {m.group(1)} {m.group(2)} Sitze {g}")
    print(f"{o}: {wahlen} Wahlen ab 2016, Likud auf einer gemeinsamen Liste {n} mal")
    print("  Partner", dict(partner.most_common()))
    print("  Entstehung", dict(art), "Auslöser je Partei", dict(grund.most_common(12)))
    print("  Jahr", dict(sorted(jahr.items())))
    for b in bsp: print("   ", b[:220])
