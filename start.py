"""Startet Knesset-Tycoon. python start.py öffnet das Fenster, python start.py --test startet nur den Testserver für den Browser."""
import os, sys, warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def main():
    if "--test" in sys.argv:
        import runpy; sys.argv = ["server"] + [x for x in sys.argv[1:] if x != "--test"]; runpy.run_module("oberflaeche.server", run_name="__main__"); return
    from oberflaeche.fenster import oeffne; oeffne()
if __name__ == "__main__": main()
