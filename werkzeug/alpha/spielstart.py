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
def meldung(text):
    if os.name == "nt":
        import ctypes; ctypes.windll.user32.MessageBoxW(None, text, "Knesset Tycoon", 0x10)
def main():
    try:
        protokoll()
        if "--browser" in sys.argv: return browser()
        try:
            from oberflaeche.fenster import oeffne; oeffne()
        except Exception: traceback.print_exc(); browser()
    except Exception:
        try: traceback.print_exc()
        except Exception: pass
        meldung("The game could not start.\n\n" + traceback.format_exc()[-900:])
if __name__ == "__main__": main()
