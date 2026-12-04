import json, glob, statistics as st, sys
for d in sys.argv[1:]:
    fs=sorted(glob.glob(d+"/*.json")); print("==",d,len(fs))
    for j in ("2015","2019a","2022","2026"):
        acc={}
        for f in fs:
            x=json.load(open(f)).get(j) or {}
            sz=x.get("listen", {})
            for k,v in sz.items():
                if isinstance(v,(int,float)):
                    for p in k.split("+"): acc.setdefault(p,[]).append(v/len(k.split("+")))
        tot={p:sum(v)/len(fs) for p,v in acc.items()}; null={p:len(fs)-len(v) for p,v in acc.items()}
        print(" ",j, " ".join(f"{p[:10]}:{tot[p]:.1f}({null[p]})" for p in ("Likud","Kulanu","Yesh Atid","Shas","UTJ","Jüdisches Heim","Tkuma","Otzma","Yachad","Awoda","Yisrael Beiteinu") if p in tot))
