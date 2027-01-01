import sys; sys.path.insert(0,'uebergabe/szenario2003')
import probe2003 as P, numpy as np, copy, io, contextlib
def k(t,**a):
    b=io.StringIO()
    with contextlib.redirect_stdout(b): W,je,pa=P.lauf(t,**a)
    l=b.getvalue().splitlines(); r={x[2:24].strip():x[25:31].strip() for x in l if 'echt' in x}
    print('%-46s'%t,' '.join('%s %s'%(p[:8],r[p]) for p in ("Likud","Awoda","Shinui","Shas","Nationale Union","Meretz","Mafdal","Yisrael BaAliyah","Am Echad")),'|',l[-1].strip()); return W,je
b2=copy.deepcopy(P.BI); b2[P.RU]["Yisrael BaAliyah"]=.15
k('Grundlage')
k('Sharansky -15',bel={"Natan Sharansky":-15})
k('Sharansky -25',bel={"Natan Sharansky":-25})
k('Lapid +10',bel={"Tommy Lapid":10})
k('Lapid +20',bel={"Tommy Lapid":20})
k('Scharon +10',bel={"Ariel Sharon":10})
k('Bindung YBA 0,15',bi=b2)
T0=dict(P.TYP); P.TYP["Yisrael BaAliyah"]="Klientel"; k('YBA Klientelpartei'); P.TYP.update(T0)
P.TYP["Shinui"]="Programm"; k('Shinui Programmpartei'); P.TYP.update(T0)
Z0=copy.deepcopy(P.ZIEL); P.ZIEL["Shinui"]=[P.Z,P.RU]; k('Shinui Ziel auch Russischsprachige'); 
B=dict(bel={"Natan Sharansky":-25,"Tommy Lapid":15,"Yossi Sarid":-10,"Yossi Beilin":-15},bi=b2)
k('zusammen (Chefs, Bindung, Ziel)',**B)
W,je=k('dazu Scharon +5',**dict(B,bel=dict(B['bel'],**{"Ariel Sharon":5})))
for m in P.MIL: print('  %-18s'%m,{L:round(float(x)) for L,x in zip(W.LN,je[m]) if x>=2.5})
