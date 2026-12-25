# PyInstaller, gebaut auf dem Rechner, auf dem das Spiel laufen soll.  pyinstaller knesset_tycoon.spec
import glob, os
from PyInstaller.utils.hooks import collect_submodules
W = SPECPATH
# kern/vt wird mit kurzen Namen geladen (import vtest), die Dateien liegen deshalb zusätzlich als Quelltext daneben
daten = [("daten", "daten"), ("kern/vt/c", "kern/vt/c"), ("oberflaeche/web", "oberflaeche/web"), ("oberflaeche/sprache", "oberflaeche/sprache")] + [(f, "kern/vt") for f in glob.glob("kern/vt/*.py")]
a = Analysis(["start.py"], pathex=[W, os.path.join(W, "kern", "vt")], datas=[(os.path.join(W, q), z) for q, z in daten],
             hiddenimports=collect_submodules("kern") + collect_submodules("oberflaeche") + ["vtest", "abgeleitet", "block3", "rob", "numpy"], excludes=["tkinter", "playwright", "shapely", "matplotlib", "pytest"])
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [("X utf8_mode=1", None, "OPTION")], exclude_binaries=True, name="Knesset-Tycoon", console=False, icon=None)
coll = COLLECT(exe, a.binaries, a.datas, name="Knesset-Tycoon")
