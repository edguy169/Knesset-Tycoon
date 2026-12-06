"""Stichproben-Messung der Laufzeit ohne Aufschlag je Funktionsaufruf. Ein zweiter Faden liest alle 20 ms, wo der Lauf gerade steht.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/stichprobe.py Startwert"""
import sys, os, threading, time, collections, runpy
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
kette = collections.Counter(); eigen = collections.Counter(); gesamt = collections.Counter(); n = [0]; stop = [False]; haupt = threading.main_thread().ident
def messen():
    while not stop[0]:
        time.sleep(0.02)
        f = sys._current_frames().get(haupt)
        if f is None: continue
        n[0] += 1; gesehen = set(); erster = True
        g_ = f; ks = []
        while g_ is not None and len(ks) < 4:
            ks.append(f"{os.path.basename(g_.f_code.co_filename)[:-3]}.{g_.f_code.co_name}:{g_.f_lineno}"); g_ = g_.f_back
        kette[" < ".join(ks)] += 1
        while f is not None:
            k = f"{os.path.basename(f.f_code.co_filename)}:{f.f_code.co_name}"
            if erster: eigen[k + f":{f.f_lineno}"] += 1; erster = False
            if k not in gesehen: gesehen.add(k); gesamt[k] += 1
            f = f.f_back
t = threading.Thread(target=messen, daemon=True); t.start()
sys.argv = ["lauf.py", sys.argv[1]]
runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "..", "tests", "verlauf", "lauf.py"), run_name="__main__")
stop[0] = True
print("Proben", n[0], file=sys.stderr)
print("EIGEN (Zeile):", file=sys.stderr)
for k, v in eigen.most_common(30): print(f"  {100 * v / n[0]:5.1f} %  {k}", file=sys.stderr)
print("KETTE (4 Ebenen):", file=sys.stderr)
for k, v in kette.most_common(45): print(f"  {100 * v / n[0]:5.1f} %  {k}", file=sys.stderr)
print("GESAMT (Funktion):", file=sys.stderr)
for k, v in gesamt.most_common(70): print(f"  {100 * v / n[0]:5.1f} %  {k}", file=sys.stderr)
