import sys,io,contextlib,json; sys.path.insert(0,'uebergabe/szenario2003')
b=io.StringIO()
with contextlib.redirect_stdout(b): import probe2003 as P; W,je,pa=P.lauf('x')
t=b.getvalue().splitlines(); ab=[l for l in t if 'Abweichung' in l]
lk=[l.split()[1] for l in t if l.strip().startswith('Likud')]; sh=[l.split()[1] for l in t if l.strip().startswith('Shinui')]
V=P.M03['verhalten']; e=[];kl=[];
for m in P.MIL:
    r={L:float(x) for L,x in zip(W.LN,je[m])}; r['Arabische Listen']=r.pop("Hadash-Ta'al")+r.pop('Balad')+r.pop("Ra'am")
    for p,x in V[m].items():
        if p in r: e.append(abs(100*x-r[p])); 
T=dict(zip(W.LN,je[P.T_])); PE=dict(zip(W.LN,je[P.P_]))
print('2015 Abw %s Likud %s | 2003 Abw %s Likud %s Shinui %s | je Milieu %.2f | Trad. Likud %.0f Shinui %.1f | Periph. Likud %.0f Shinui %.1f'%(ab[0].split()[3],lk[0],ab[1].split()[3],lk[1],sh[0],sum(e)/len(e),T['Likud'],T['Shinui'],PE['Likud'],PE['Shinui']))
