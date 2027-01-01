"""Baut die Browserfassung (38) nach /home/claude/web/dist oder in den Ordner aus dem ersten Argument.
Braucht node_modules/pyodide und das passende numpy Rad in dem Ordner aus dem zweiten Argument (npm i pyodide, pip download numpy --platform ...)."""
import ast, os, re, shutil, sys, zipfile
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
def ohne_text(q):
    """Ohne Kommentare und Beschreibungen, wie die Fassung für Windows. Arbeitsnotizen gehören nicht ins veröffentlichte Spiel."""
    b = ast.parse(q)
    for n in ast.walk(b):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
            n.body = n.body[1:] or [ast.Pass()]
    return ast.unparse(ast.fix_missing_locations(b))
quellen = "".join(open(os.path.join(r, f), encoding="utf-8").read() for d in ("kern", "oberflaeche") for r, _, fs in os.walk(os.path.join(HIER, d)) for f in fs if f.endswith(".py"))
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
                if not f.endswith((".py", ".json", ".npy", ".npz", ".txt")): continue
                x = os.path.join(r, f); n = os.path.relpath(x, HIER)
                if f.endswith(".py"): b.writestr(n, ohne_text(open(x, encoding="utf-8").read()))
                elif d != "daten" or not f.endswith(".json") or (f in quellen and "_bf1" not in f): b.write(x, n)   # nur gebrauchte Daten, wie beim Bau für Windows
n = sum(len(fs) for _, _, fs in os.walk(ziel)); g = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(ziel) for f in fs)
print(f"{n} Dateien, {g / 1e6:.1f} MB in {ziel}")
