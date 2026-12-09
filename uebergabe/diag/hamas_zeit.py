import json,glob,sys,collections
for o in sys.argv[1:]:
    k=collections.Counter(); a=collections.Counter(); soll=[]; n=0
    for f in glob.glob(o+'/*.json'):
        try: d=json.load(open(f))
        except Exception: continue
        n+=1
        for x in d.get('okt7',[]):
            (k if x['kam'] else a)[x['datum'][:4]]+=1
        r=d.get('okt7_reihe',[]); x=[z[0] for z in r if z[2]>=52]; soll.append(x[0][:7] if x else '-')
    print(o, 'Läufe',n,'kam',sorted(k.items()),'aufgedeckt',sorted(a.items()),'Soll erreicht',sorted(soll))
