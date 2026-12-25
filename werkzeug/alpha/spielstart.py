import os, sys, time, traceback, warnings
warnings.filterwarnings("ignore")
import lager
from oberflaeche.bruecke import Bruecke, ordner
def protokoll():
    if sys.stdout is None or sys.stderr is None:
        f = open(os.path.join(ordner(), "log.txt"), "w", encoding="utf-8", buffering=1); sys.stdout = sys.stdout or f; sys.stderr = sys.stderr or f
def browser():
    import webbrowser
    from oberflaeche.server import starte
    b = Bruecke(); a = "http://127.0.0.1:%d/index.html" % starte(b).server_address[1]
    print("Browser", a, flush=True); webbrowser.open(a)
    while b._ruf < 36: time.sleep(5); b._ruf += 1
    time.sleep(1)
def dienst():
    """Die Exe zeigt das Spiel in ihrem Fenster. Schließt sie die Zuleitung, wird gesichert und beendet"""
    import threading
    from oberflaeche.server import starte
    from oberflaeche import verbindung as VB
    b = Bruecke(); b._exe = True; n = starte(b).server_address[1]; zu = threading.Event()
    def lausche():
        try:
            while os.read(0, 1): pass
        except OSError: pass
        zu.set()
    threading.Thread(target=lausche, daemon=True).start()
    os.write(1, b"PORT %d\n" % n); sys.stdout = sys.stderr
    while b._ruf < 10 ** 6 and not zu.wait(0.2): pass
    with b._schloss:
        if b._p is not None:
            try: VB.sichern(b._p, os.path.join(ordner(), "automatisch.ktspiel"), "Automatisch")
            except Exception: traceback.print_exc()
    sys.stderr.flush(); os._exit(0)
def meldung(text):
    if os.name == "nt":
        import ctypes; ctypes.windll.user32.MessageBoxW(None, text, "Knesset Tycoon", 0x10)
def main():
    try:
        protokoll()
        if "--dienst" in sys.argv: return dienst()
        browser()
    except Exception:
        try: traceback.print_exc()
        except Exception: pass
        meldung("The game could not start.\n\n" + traceback.format_exc()[-900:])
if __name__ == "__main__": main()
