"""Verlaufstest, alle Läufe aus einem Prozess heraus. Laufzeit: das Spiel wird einmal geladen (etwa 1,5 Sekunden je Lauf gespart), jeder
Lauf startet danach als eigener Kindprozess aus diesem frisch geladenen Stand (fork). Ein Lauf sieht dabei genau denselben Zustand wie
bei einem eigenen Start, das Ergebnis ist gleich. Aufruf: python3 tests/verlauf/alle.py N [Prozesse]"""
import os, sys, runpy
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
N = int(sys.argv[1]); K = int(sys.argv[2]) if len(sys.argv) > 2 else (os.cpu_count() or 2)
LAUF = os.path.join("tests", "verlauf", "lauf.py")
import kern.spiel   # einmal laden, die Kinder erben den Stand
offen = list(range(N)); laufend = {}
while offen or laufend:
    while offen and len(laufend) < K:
        i = offen.pop(0); pid = os.fork()
        if pid == 0:
            sys.argv = [LAUF, str(i)]
            try: runpy.run_path(LAUF, run_name="__main__"); os._exit(0)
            except SystemExit as e: os._exit(int(e.code or 0))
            except BaseException:
                import traceback; traceback.print_exc(); os._exit(1)
        laufend[pid] = i
    pid, st = os.wait()
    i = laufend.pop(pid)
    if st != 0: print("Lauf", i, "endet mit Fehler", st, flush=True)
