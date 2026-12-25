"""Startet Knesset-Tycoon. python start.py öffnet das Fenster, python start.py --test startet nur den Testserver für den Browser."""
import os, sys, warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def browser():
    """Ohne pywebview oder ohne WebView2 läuft dasselbe Spiel im normalen Browser"""
    import threading, webbrowser
    from oberflaeche.bruecke import Bruecke; from oberflaeche.server import starte
    a = "http://127.0.0.1:%d/index.html" % starte(Bruecke()).server_address[1]
    print("Das Spiel laeuft im Browser unter", a, "und endet, wenn dieses Fenster geschlossen wird.", flush=True); webbrowser.open(a); threading.Event().wait()
def main():
    if not sys.flags.utf8_mode and not getattr(sys, "frozen", False):   # Windows liest Dateien sonst nicht als UTF-8
        import subprocess; sys.exit(subprocess.call([sys.executable, "-X", "utf8", os.path.abspath(__file__)] + sys.argv[1:]))
    if "--browser" in sys.argv: return browser()
    if "--test" in sys.argv:
        import runpy; sys.argv = ["server"] + [x for x in sys.argv[1:] if x != "--test"]; runpy.run_module("oberflaeche.server", run_name="__main__"); return
    from oberflaeche.fenster import oeffne
    try: oeffne()
    except Exception as e:
        print("Das eigene Fenster geht hier nicht:", type(e).__name__, e, flush=True); browser()
if __name__ == "__main__": main()
