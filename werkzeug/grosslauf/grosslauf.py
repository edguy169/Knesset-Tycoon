"""Großlauf des Verlaufstests auf dem eigenen Rechner, mit allen Kernen.

Aufruf: python grosslauf.py ORDNER_DES_SPIELS [ANZAHL] [PROZESSE] [ORDNER_ERGEBNIS] [ERSTER_STARTWERT]
Jeder Lauf ist ein eigener Prozess (tests/verlauf/lauf.py), genau wie im Verlaufstest, Lauf i hat den Startwert i
(300 Läufe also die Startwerte 0 bis 299, darin die beiden Sätze 0 bis 35 und 100 bis 135 der Messungen).
Am Ende wertet tests/verlauf/auswertung.py alle Läufe aus (mit der Prüfung auf Absurdes), und alles kommt in eine
ZIP-Datei neben diesem Skript, die man hochladen kann.
Schalter (KT_AN, KT_AUS) werden aus der Umgebung übernommen, ohne Schalter läuft der Standard.
Ein abgebrochener Großlauf kann fortgesetzt werden. Läufe, deren Ergebnis im Ordner schon liegt, werden übersprungen,
wenn man denselben Ordner als vierten Wert angibt."""
import os, sys, time, subprocess, zipfile, datetime

HIER = os.path.dirname(os.path.abspath(__file__))


def main():
    spiel = os.path.abspath(sys.argv[1])
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    k = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    if k <= 0: k = max(1, (os.cpu_count() or 2) - 1)  # 0 heisst alle Kerne bis auf einen
    start = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    stempel = datetime.datetime.now().strftime("%Y-%m-%d %H-%M")
    aus = os.path.abspath(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] != "-" else os.path.join(HIER, f"Grosslauf {stempel}")
    laeufe = os.path.join(aus, "laeufe")
    os.makedirs(laeufe, exist_ok=True)
    lauf_py = os.path.join(spiel, "tests", "verlauf", "lauf.py")
    ausw_py = os.path.join(spiel, "tests", "verlauf", "auswertung.py")
    if not os.path.exists(lauf_py):
        print("Spiel nicht gefunden:", lauf_py); sys.exit(1)

    # Jeder Lauf rechnet mit einem Kern. Sonst startet numpy in jedem der Prozesse eigene Rechenfäden, die sich gegenseitig
    # ausbremsen (Großlauf 3, 20. Dezember 2026, ein Lauf unter Last 229 s statt 71 s). Ergebnis geprüft gleich (Lauf 0)
    env = dict(os.environ, PYTHONHASHSEED="0", PYTHONUTF8="1", PYTHONIOENCODING="utf-8", VERLAUF_ORDNER=laeufe,
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", NUMEXPR_NUM_THREADS="1")
    offen = [i for i in range(start, start + n) if not os.path.exists(os.path.join(laeufe, f"{i}.json"))]
    if len(offen) < n: print(f"{n - len(offen)} Läufe liegen schon vor, es fehlen {len(offen)}")
    print(f"{len(offen)} Läufe mit {k} Prozessen gleichzeitig, Ergebnisse in {aus}", flush=True)
    t0 = time.time(); laufend = {}; fertig = 0; fehler = []; ziel_n = len(offen); runde = 0
    # Windows-Virenscanner sperren frisch entpackte Dateien manchmal in den ersten Minuten,
    # deshalb starten die Prozesse gestaffelt, und gescheiterte Läufe kommen am Ende noch zweimal dran
    while offen or laufend or (fehler and runde < 2):
        if not offen and not laufend:
            runde += 1; offen = list(fehler); fehler = []; ziel_n += len(offen)
            print(f"Wiederhole {len(offen)} gescheiterte Läufe (Runde {runde})", flush=True)
        while offen and len(laufend) < k:
            i = offen.pop(0)
            log = open(os.path.join(aus, f"fehler_{i}.txt"), "w", encoding="utf-8")
            p = subprocess.Popen([sys.executable, lauf_py, str(i)], cwd=spiel, env=env, stdout=subprocess.DEVNULL, stderr=log)
            laufend[p] = (i, log)
            if time.time() - t0 < 120: time.sleep(3)
        time.sleep(1)
        for p in list(laufend):
            if p.poll() is None: continue
            i, log = laufend.pop(p); log.close(); fertig += 1
            f = os.path.join(aus, f"fehler_{i}.txt")
            if p.returncode != 0: fehler.append(i)
            else:
                # Warnungen von numpy sind kein Fehler, die Datei wird nur behalten, wenn der Lauf scheitert
                try: os.remove(f)
                except OSError: pass
            dt = time.time() - t0
            rest = dt / fertig * (ziel_n - fertig)
            print(f"{fertig}/{ziel_n} fertig, {dt / 60:.0f} min vergangen, noch etwa {rest / 60:.0f} min"
                  + (f", Fehler in Lauf {fehler}" if fehler else ""), flush=True)
    dauer = round(time.time() - t0)
    with open(os.path.join(laeufe, "dauer.txt"), "w", encoding="utf-8") as f: f.write(str(dauer))

    # Auswertung mit dem Skript aus dem Spiel, es liest den Ordner aus VERLAUF_ORDNER
    r = subprocess.run([sys.executable, ausw_py], cwd=spiel, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    text = r.stdout + (("\nAuswertung mit Fehler beendet\n" + r.stderr) if r.returncode != 0 else "")
    stand_txt = os.path.join(HIER, "stand.txt")
    stand = open(stand_txt, encoding="utf-8").read().strip() if os.path.exists(stand_txt) else "unbekannt"
    kopf = [f"Großlauf {stempel}", f"Läufe {n} (Startwerte {start} bis {start + n - 1}), Prozesse {k}, Dauer {dauer} s",
            "Stand des Spiels " + stand,
            "Schalter KT_AN=" + os.environ.get("KT_AN", "") + " KT_AUS=" + os.environ.get("KT_AUS", ""),
            f"Rechner {os.cpu_count()} Kerne, Python {sys.version.split()[0]}, {sys.platform}",
            f"Fehler in Läufen {fehler}" if fehler else "keine Fehler", ""]
    with open(os.path.join(aus, "auswertung.txt"), "w", encoding="utf-8") as f: f.write("\n".join(kopf) + "\n" + text)
    print(text)

    ziel = os.path.join(HIER, f"Ergebnis Grosslauf {stempel}.zip")
    with zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as z:
        for wurzel, _, dateien in os.walk(aus):
            for d in dateien:
                pfad = os.path.join(wurzel, d)
                z.write(pfad, os.path.relpath(pfad, aus))
        if os.path.exists(stand_txt): z.write(stand_txt, "stand.txt")
    print(f"\nFertig nach {dauer / 60:.0f} min. Diese Datei hochladen: {ziel}", flush=True)


if __name__ == "__main__":
    main()
