"""Baut die Browserfassung (38) nach /home/claude/web/dist oder in den Ordner aus dem ersten Argument.
Braucht node_modules/pyodide und das passende numpy Rad in dem Ordner aus dem zweiten Argument (npm i pyodide, pip download numpy --platform ...)."""
import os, re, shutil, sys, zipfile
HIER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ziel = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/web/dist"; quelle = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/web"
if os.path.isdir(ziel): shutil.rmtree(ziel)
shutil.copytree(os.path.join(HIER, "oberflaeche", "web"), ziel)
p = os.path.join(ziel, "index.html"); t = open(p, encoding="utf-8").read()
assert t.count('<script src="app.js"></script>') == 1
open(p, "w", encoding="utf-8").write(t.replace('<script src="app.js"></script>', '<script src="kt_browser.js"></script><script src="app.js"></script>'))
for f in ("kt_worker.js", "kt_browser.js"): shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), f), ziel)
# Python für den Browser. Die Endung mjs kennt nicht jeder Server als Skript, deshalb js
q = os.path.join(quelle, "node_modules", "pyodide"); z = os.path.join(ziel, "pyodide"); os.makedirs(z)
for f, n in (("pyodide.mjs", "pyodide.js"), ("pyodide.asm.mjs", "pyodide.asm.js"), ("pyodide.asm.wasm",) * 2, ("python_stdlib.zip",) * 2, ("pyodide-lock.json",) * 2):
    if n.endswith(".js"): open(os.path.join(z, n), "w", encoding="utf-8").write(open(os.path.join(q, f), encoding="utf-8").read().replace("pyodide.asm.mjs", "pyodide.asm.js").replace("\n//# sourceMappingURL=pyodide.mjs.map", ""))
    else: shutil.copy(os.path.join(q, f), os.path.join(z, n))
rad = next(os.path.join(quelle, "whl", f) for f in sorted(os.listdir(os.path.join(quelle, "whl"))) if f.startswith("numpy"))
# numpy ohne seine Tests und Hilfen zum Übersetzen
with zipfile.ZipFile(rad) as a, zipfile.ZipFile(os.path.join(ziel, "numpy.zip"), "w", zipfile.ZIP_DEFLATED, compresslevel=9) as b:
    for i in a.infolist():
        if re.search(r"/tests/|/f2py/|\.pyi$|\.h$|\.a$|/include/|/_pyinstaller/|/typing/", i.filename): continue
        b.writestr(i.filename, a.read(i))
with zipfile.ZipFile(os.path.join(ziel, "spiel.zip"), "w", zipfile.ZIP_DEFLATED, compresslevel=9) as b:
    for d in ("kern", "oberflaeche", "daten"):
        for r, ds, fs in os.walk(os.path.join(HIER, d)):
            ds[:] = sorted(x for x in ds if x not in ("__pycache__", "web", "werkzeug"))
            for f in sorted(fs):
                if f.endswith((".py", ".json", ".npy", ".npz", ".txt")): x = os.path.join(r, f); b.write(x, os.path.relpath(x, HIER))
n = sum(len(fs) for _, _, fs in os.walk(ziel)); g = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(ziel) for f in fs)
print(f"{n} Dateien, {g / 1e6:.1f} MB in {ziel}")
