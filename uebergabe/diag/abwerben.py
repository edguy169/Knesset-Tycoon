"""Abwerben und Wechsel bis April 2019 aus wechsel_meldungen (Nachtrag 1 zu v33). Aufruf: python3 abwerben.py v1 v2 ..."""
import json, glob, sys, re
for v in sys.argv[1:]:
    fs = glob.glob(f"/tmp/erg_{v}/*.json"); n = len(fs)
    z = dict(abw=0, abw40=0, abw_lik=0, abw_lik40=0, wech=0, wech_lik40=0)
    namen = {}; gab = []
    for f in fs:
        for dt, m, bek in json.load(open(f)).get("wechsel_meldungen", []):
            if dt >= "2019-04-16": continue
            mm = re.match(r"(.+?) wirbt (.+?) von (.+?) mit der Zusage", m)
            if mm:
                z["abw"] += 1; z["abw40"] += bek >= 40
                if mm.group(3) == "Likud":
                    z["abw_lik"] += 1
                    if bek >= 40: z["abw_lik40"] += 1; namen[mm.group(2)] = namen.get(mm.group(2), 0) + 1
            mw = re.match(r"(.+?) wechselt von (.+?) zu", m)
            if mw:
                z["wech"] += 1
                if mw.group(2) == "Likud" and bek >= 40: z["wech_lik40"] += 1; namen[mw.group(1) + " (W)"] = namen.get(mw.group(1) + " (W)", 0) + 1
            if "Gabbay" in m: gab.append(dt[:7] + " " + m[:60])
    print(v, n, z, sorted(namen.items(), key=lambda x: -x[1])[:5])
    print("   Gabbay", len(gab), gab[:3])
