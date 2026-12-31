import subprocess,json,os,random,sys,math
from concurrent.futures import ThreadPoolExecutor
ECHT={'Likud':23.4,'Awoda':13.2,'Hatnua':5.5,'Hadash':3.4,"Ra'am":2.5,"Ta'al":1.7,'Balad':3.0,'Yesh Atid':8.8,'Kulanu':7.5,'Jüdisches Heim':3.6,'Tkuma':3.1,'Shas':5.7,'Yisrael Beiteinu':5.1,'UTJ':5.0,'Meretz':3.9,'Otzma':1.5,'Yachad':1.5}
BASIS=dict(sd=18.0,haupt=2.0,neben=1.5,basis=5.0,chef=0.6,chef_person=1.6,leute=0.4,mp=0.5,fluegel=0.15,milieu=0.15,huerde=0.5,rettung=1.0,waehlbar=0.35)
def wert(w):
    e=dict(os.environ,KT_WAHLNEU=json.dumps(w),PYTHONHASHSEED='0')
    r=subprocess.run([sys.executable,'-W','ignore','/home/claude/spiel/uebergabe/eich12/ziel.py'],capture_output=True,text=True,env=e,cwd='/home/claude/spiel')
    l=[x for x in r.stdout.splitlines() if x.startswith('ERG')]
    if not l: return 999,{'x':r.stderr[-300:]}
    d=json.loads(l[0][3:]); a=sum((math.log(max(d['land'].get(p,0.05),0.05))-math.log(v))**2*v for p,v in ECHT.items())
    r=2.0*sum(math.log(w[k]/BASIS[k])**2 for k in BASIS)   # nicht unnötig weit weg von den angenommenen Werten
    return a+4*len(d['fehler'])+r,d
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[1])); best=dict(BASIS); bw,bd=wert(best); print('Basis',round(bw,1),len(bd['fehler']),bd['land'],flush=True); s=0.25
    n=int(sys.argv[2]); i=0
    while i<n:
        ks=[]
        for _ in range(2):
            k=dict(best)
            for x in rnd.sample(list(k),4): k[x]=round(k[x]*math.exp(rnd.gauss(0,s)),3)
            k['haupt']=max(k['haupt'],1.5); k['neben']=max(1.2,min(k['neben'],k['haupt']-0.2)); k['mp']=max(k['mp'],0.2); k['sd']=min(max(k['sd'],12),24); k['haupt']=min(k['haupt'],4); ks.append(k)
        with ThreadPoolExecutor(2) as ex: rs=list(ex.map(wert,ks))
        for k,(v,d) in zip(ks,rs):
            i+=1
            if v<bw: best,bw,bd=k,v,d; print(i,round(v,1),len(d['fehler']),json.dumps(k),flush=True)
    print('ENDE',round(bw,1),bd['fehler'],bd['land'],bd['asc'],json.dumps(best))
