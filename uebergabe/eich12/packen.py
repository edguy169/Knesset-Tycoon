"""Packt die Eichrunde als zip für Pascals PC. python packen.py <Ziel.zip>"""
import os, sys, zipfile
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(os.path.dirname(H)); O = "Knesset Tycoon Eichrunde 1/"
with zipfile.ZipFile(sys.argv[1], "w", zipfile.ZIP_DEFLATED, compresslevel=9) as a:
    a.write(os.path.join(H, "Eichrunde starten.bat"), O + "Eichrunde starten.bat")
    for d in ("kern", "daten"):
        for r, ds, fs in os.walk(os.path.join(W, d)):
            ds[:] = [x for x in ds if x != "__pycache__"]
            for f in fs: p = os.path.join(r, f); a.write(p, O + "spiel/" + os.path.relpath(p, W).replace(os.sep, "/"))
    for f in ("lauf.py", "start.py", "varianten.json"): a.write(os.path.join(H, f), O + "spiel/uebergabe/eich12/" + f)
