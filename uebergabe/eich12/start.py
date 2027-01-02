"""Eichrunde 1.2 auf dem eigenen PC. Rechnet alle Läufe aus varianten.json, mehrere gleichzeitig, und packt am Ende eine Datei zum Schicken.
Man kann jederzeit abbrechen und neu starten, fertige Läufe bleiben. python start.py [Zahl gleichzeitiger Läufe]"""
import json, os, subprocess, sys, time, zipfile, threading, queue
HIER = os.path.dirname(os.path.abspath(__file__)); OBEN = os.path.dirname(os.path.dirname(os.path.dirname(HIER)))
if not os.path.exists(os.path.join(OBEN, "Eichrunde starten.bat")): OBEN = HIER
AUS = os.path.join(OBEN, "Läufe"); os.makedirs(AUS, exist_ok=True)
V = json.load(open(os.path.join(HIER, "varianten.json"), encoding="utf-8"))
kerne = os.cpu_count() or 4; n = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, kerne - 2)
# reihum durch die Varianten, damit auch ein abgebrochener Durchgang für jede etwas liefert
plan = []; i = 0
while any(i < v["laeufe"] for v in V.values()):
    plan += [(k, i + 1) for k, v in V.items() if i < v["laeufe"]]; i += 1
pfad = lambda k, s: os.path.join(AUS, f"{k}_{s}.json")
offen = [x for x in plan if not os.path.exists(pfad(*x))]; q = queue.Queue(); [q.put(x) for x in offen]
fertig = len(plan) - len(offen); schloss = threading.Lock(); t0 = time.time(); neu = 0; kaputt = []; halt = threading.Event(); laufend = set()
print(f"{len(plan)} Läufe, {fertig} schon fertig, {n} gleichzeitig. Zum Anhalten Strg+C, später einfach neu starten.\n", flush=True)
def arbeiter():
    global fertig, neu
    while not halt.is_set():
        try: k, s = q.get_nowait()
        except queue.Empty: return
        e = dict(os.environ, PYTHONHASHSEED="0", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
        p = subprocess.Popen([sys.executable, "-W", "ignore", os.path.join(HIER, "lauf.py"), k, str(s), pfad(k, s)], env=e, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, creationflags=getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0))
        with schloss: laufend.add(p)
        try: _, f = p.communicate(timeout=3600)
        except subprocess.TimeoutExpired: p.kill(); _, f = p.communicate(); f += b" zu lang"
        with schloss:
            laufend.discard(p)
            if halt.is_set(): return
            if os.path.exists(pfad(k, s)): fertig += 1; neu += 1
            else: kaputt.append((k, s, f.decode("utf-8", "replace")[-600:]))
            rest = (time.time() - t0) / max(1, neu) * q.qsize()
            print(f"\r{fertig} von {len(plan)} fertig, noch etwa {rest / 3600:.1f} Stunden" + (f", {len(kaputt)} mit Fehler" if kaputt else "") + "      ", end="", flush=True)
ts = [threading.Thread(target=arbeiter, daemon=True) for _ in range(n)]; [t.start() for t in ts]
try:
    while any(t.is_alive() for t in ts): time.sleep(0.5)
except KeyboardInterrupt:
    halt.set(); [p.kill() for p in list(laufend)]; print("\n\nAngehalten. Beim nächsten Start geht es hier weiter.")
if kaputt: open(os.path.join(AUS, "fehler.txt"), "w", encoding="utf-8").write("\n\n".join(f"{k} {s}\n{f}" for k, s, f in kaputt))
z = os.path.join(OBEN, "Eichrunde 4 Ergebnis.zip")
with zipfile.ZipFile(z, "w", zipfile.ZIP_LZMA) as a:
    a.write(os.path.join(HIER, "varianten.json"), "varianten.json")
    if os.path.exists(os.path.join(AUS, "fehler.txt")): a.write(os.path.join(AUS, "fehler.txt"), "fehler.txt")
    for k in V:   # je Variante eine Datei mit einer Zeile je Lauf, das packt viel kleiner
        zeilen = [open(pfad(k, s), encoding="utf-8").read() for s in range(1, V[k]["laeufe"] + 1) if os.path.exists(pfad(k, s))]
        if zeilen: a.writestr(k + ".jsonl", "\n".join(zeilen))
print(f"\n\nErgebnis liegt in\n{z}\n{os.path.getsize(z) / 1e6:.1f} MB, bitte im Chat anhängen.")
