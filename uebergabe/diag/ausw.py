import json, sys, statistics as st
tags=sys.argv[1].split(","); seeds=range(int(sys.argv[2]))
fen=[("2015-02","2015-03"),("2015-05","2015-12"),("2016-01","2016-12"),("2017-01","2017-12"),("2018-01","2019-05")]
for t in tags:
    print("==", t)
    for p,keys in (("Shas",("ges","T","U")),("Kulanu",("ges","T","P")),("Likud",("ges","T")),("Yesh Atid",("ges","Z","R"))):
        zeile=[]
        for a,b in fen:
            v={k:[] for k in keys}
            for sd in seeds:
                for r in json.load(open(f"/tmp/diag/spur_{t}{sd}.json")):
                    if "ev" in r or not (a<=r["d"][:7]<=b): continue
                    x=r.get(p) or {"ges":0,"T":0,"U":0,"P":0,"Z":0,"R":0}
                    if p=="Yesh Atid" and x.get("L","Yesh Atid")!="Yesh Atid": x={"ges":0,"Z":0,"R":0}
                    for k in keys: v[k].append(x.get(k,0))
            zeile.append("/".join(f"{st.median(v[k]):.1f}" for k in keys) if v[keys[0]] else "-")
        print(f"  {p:9s} ({'/'.join(keys)})", " | ".join(zeile))
