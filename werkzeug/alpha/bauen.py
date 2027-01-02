"""Baut Knesset Tycoon Alpha 1.2.1 für Windows. python3.13 werkzeug/alpha/bauen.py QUELLEN ZIEL
QUELLEN enthält python-embed.zip, rad/*.whl und esbuild. Schalter werden durch ihren Wert im Standard ersetzt, Kommentare und Testwege fallen weg,
Programm und Daten liegen übersetzt in program/game.dat."""
import ast, glob, importlib.util, io, json, marshal, os, re, runpy, shutil, struct, subprocess, sys, zipfile
Q, ZIEL = map(os.path.abspath, sys.argv[1:3]); R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); H = os.path.dirname(os.path.abspath(__file__))
for k in [k for k in os.environ if k.startswith("KT_")] + ["ROB"]: os.environ.pop(k, None)
runpy.run_path(R + "/kern/__init__.py"); WERT = {k: v for k, v in os.environ.items() if k.startswith("KT_")}; WERT["ROB"] = ""
class Nein(Exception): pass
def ev(n):
    if isinstance(n, ast.Constant): return n.value
    if isinstance(n, (ast.List, ast.Tuple, ast.Set)): return {ast.List: list, ast.Tuple: tuple, ast.Set: set}[type(n)](ev(x) for x in n.elts)
    if isinstance(n, ast.BoolOp):
        for x in n.values:
            v = ev(x)
            if isinstance(n.op, ast.Or) == bool(v): return v
        return v
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not): return not ev(n.operand)
    if isinstance(n, ast.Compare) and len(n.ops) == 1:
        a, b = ev(n.left), ev(n.comparators[0]); o = type(n.ops[0])
        f = {ast.In: lambda: a in b, ast.NotIn: lambda: a not in b, ast.Eq: lambda: a == b, ast.NotEq: lambda: a != b, ast.Is: lambda: a is b, ast.IsNot: lambda: a is not b}.get(o)
        if f: return f()
    if isinstance(n, ast.Call) and not n.keywords:
        f = n.func
        if isinstance(f, ast.Attribute) and f.attr == "split" : return ev(f.value).split(*[ev(x) for x in n.args])
        if isinstance(f, ast.Name) and f.id in ("set", "frozenset", "float", "int", "bool", "list"): return {"set": set, "frozenset": frozenset, "float": float, "int": int, "bool": bool, "list": list}[f.id](*[ev(x) for x in n.args])
        if isinstance(f, ast.Name) and f.id == "filter" and isinstance(n.args[0], ast.Constant) and n.args[0].value is None: return [x for x in ev(n.args[1]) if x]
        if (f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")) == "_os_aus": return frozenset()
    raise Nein
ZAHL = {"env": 0, "gefaltet": 0, "open": 0}
def umgebung(n): return isinstance(n, ast.Attribute) and n.attr == "environ"
class T(ast.NodeTransformer):
    def visit(self, n):
        n = super().visit(n)
        if isinstance(n, (ast.BoolOp, ast.Compare, ast.Call, ast.UnaryOp)):
            try: v = ev(n)
            except Exception: v = n
            if v is None or type(v) in (bool, int, float, str): ZAHL["gefaltet"] += 1; return ast.copy_location(ast.Constant(v), n)
        if isinstance(n, ast.BoolOp):
            w = []; und = isinstance(n.op, ast.And)
            for i, x in enumerate(n.values):
                if isinstance(x, ast.Constant):
                    if bool(x.value) != und: w.append(x); break
                    if i < len(n.values) - 1: continue
                w.append(x)
            n.values = w
            if len(w) == 1: return w[0]
        if isinstance(n, ast.IfExp) and isinstance(n.test, ast.Constant): return n.body if n.test.value else n.orelse
        return n
    def visit_Call(self, n):
        self.generic_visit(n); f = n.func
        if isinstance(f, ast.Attribute) and f.attr == "get" and umgebung(f.value) and isinstance(n.args[0], ast.Constant) and (n.args[0].value.startswith("KT_") or n.args[0].value == "ROB"):
            ZAHL["env"] += 1; k = n.args[0].value
            return ast.copy_location(ast.Constant(WERT[k]) if k in WERT else (n.args[1] if len(n.args) > 1 else ast.Constant(None)), n)
        if isinstance(f, ast.Name) and f.id == "open": f.id = "_kt_open"; ZAHL["open"] += 1
        if isinstance(f, ast.Attribute) and f.attr == "exists" and isinstance(f.value, ast.Attribute) and f.value.attr == "path": n.func = ast.copy_location(ast.Name("_kt_exists", ast.Load()), f)
        return n
    def visit_If(self, n):
        self.generic_visit(n)
        if isinstance(n.test, ast.Constant): return (n.body if n.test.value else n.orelse) or ast.copy_location(ast.Pass(), n)
        return n
    def _ohne_text(self, n):
        self.generic_visit(n); b = n.body
        if b and isinstance(b[0], ast.Expr) and isinstance(b[0].value, ast.Constant) and isinstance(b[0].value.value, str): n.body = b[1:] or [ast.copy_location(ast.Pass(), n)]
        return n
    visit_Module = visit_FunctionDef = visit_ClassDef = _ohne_text
def uebersetze(name, quelle):
    b = ast.fix_missing_locations(T().visit(ast.parse(quelle)))
    rest = [ast.unparse(n)[:90] for n in ast.walk(b) if (isinstance(n, ast.Constant) and isinstance(n.value, str) and re.fullmatch(r"KT_\w+", n.value))]
    if rest: print("Rest", name, rest)
    return b"" + importlib.util.MAGIC_NUMBER + struct.pack("<III", 0, 0, 0) + marshal.dumps(compile(b, name, "exec", dont_inherit=True))
OHNE = {"oberflaeche/fenster.py", "oberflaeche/attrappe.py", "oberflaeche/ersatz_namen.py", "oberflaeche/werkzeug/texte.py"}
ERSATZ = {"kern/__init__.py": "", "oberflaeche/__init__.py": "",
 "oberflaeche/verbindung.py": "from kern.api import Partie\nfrom kern.speichern import sichern, laden, liste\nfrom kern import statistik as STATISTIK\nfrom kern import editor as EDITOR\nAPI_ECHT = SPEICHERN_ECHT = True\n"}
def pfade(o, e): return sorted(os.path.relpath(p, R).replace(os.sep, "/") for p in glob.glob(R + "/" + o + "/**/*" + e, recursive=True))
teile = {}; quellen = ""
for p in pfade("kern", ".py") + pfade("oberflaeche", ".py"):
    if p in OHNE: continue
    q = ERSATZ.get(p); q = open(os.path.join(R, p), encoding="utf-8").read() if q is None else q
    if p == "kern/speichern.py":
        a = "(os.environ if d is None else d)"; assert q.count(a) == 1   # ohne Umgebung, dieselben Schalter wie im Quellbaum
        q = q.replace(a, "(" + repr({k: v for k, v in sorted(WERT.items()) if k != "ROB"}) + " if d is None else d)")
    if p == "oberflaeche/server.py": q = q[:q.index('if __name__ == "__main__":')]
    quellen += q; teile[p + "c"] = uebersetze(p, q)
for n in ("lager", "spielstart"): 
    b = ast.parse(open(f"{H}/{n}.py", encoding="utf-8").read()); teile[n + ".pyc"] = importlib.util.MAGIC_NUMBER + struct.pack("<III", 0, 0, 0) + marshal.dumps(compile(b, n + ".py", "exec"))
for p in pfade("daten", ".json"):
    if os.path.basename(p) in quellen and "_bf1" not in p: teile[p] = json.dumps(json.load(open(os.path.join(R, p), encoding="utf-8")), ensure_ascii=False, separators=(",", ":")).encode()
    else: print("nicht gebraucht", p)
for p in pfade("oberflaeche/sprache", ".json"): teile[p] = json.dumps(json.load(open(os.path.join(R, p), encoding="utf-8")), ensure_ascii=False, separators=(",", ":")).encode()
for p in pfade("oberflaeche/web", ""):
    f = os.path.join(R, p)
    if os.path.isdir(f): continue
    if p.endswith((".js", ".css")): teile[p] = subprocess.run([Q + "/esbuild", f, "--minify-whitespace", "--charset=utf8", "--legal-comments=none", "--log-level=error"], check=True, capture_output=True).stdout
    else: teile[p] = open(f, "rb").read()
shutil.rmtree(ZIEL, ignore_errors=True); P = ZIEL + "/program"; os.makedirs(P)
with zipfile.ZipFile(P + "/game.dat", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for o in sorted({k[:i + 1] for k in teile for i, c in enumerate(k) if c == "/"}): z.writestr(zipfile.ZipInfo(o, (2026, 12, 25, 0, 0, 0)), b"")   # kern/vt hat kein __init__, dafür braucht zipimport den Ordner
    for k, v in sorted(teile.items()): z.writestr(zipfile.ZipInfo(k, (2026, 12, 25, 0, 0, 0)), v, zipfile.ZIP_DEFLATED, 9)
print(ZAHL, len(teile), "Teile", os.path.getsize(P + "/game.dat"), "Bytes")
if "--nur-spiel" in sys.argv: sys.exit()
zipfile.ZipFile(Q + "/python-embed.zip").extractall(P)
for r in sorted(glob.glob(Q + "/rad/*.whl")): zipfile.ZipFile(r).extractall(P + "/packages")
S = P + "/packages"
for m in ("numpy/**/tests", "bin", "*.data", "**/*.pyi", "**/*.lib", "numpy/_core/_*_tests.*.pyd"):
    for p in glob.glob(S + "/" + m, recursive=True): shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
pth = glob.glob(P + "/python3*._pth")[0]; open(pth, "w").write(os.path.basename(pth).replace("._pth", ".zip") + "\n.\ngame.dat\npackages\n")
os.remove(P + "/python.exe"); shutil.copy(Q + "/WebView2Loader.dll", P)
# ---- Startdatei, Anleitung, Lizenzen
subprocess.run([sys.executable, "-m", "ziglang", "rc", "/:auto-includes", "none", "/fo", "/tmp/start.res", "start.rc"], check=True, cwd=H)
subprocess.run([sys.executable, "-m", "ziglang", "cc", "-target", "x86_64-windows-gnu", "-Os", "-municode", "-Wl,--subsystem,windows", "-I" + H, "-o", ZIEL + "/Knesset Tycoon.exe", H + "/start.c", "/tmp/start.res", "-lole32", "-lshell32", "-ladvapi32", "-lgdi32", "-luser32", "-luuid"], check=True)
for f in glob.glob(ZIEL + "/*.pdb"): os.remove(f)
import pefile, time   # echter Zeitstempel und Prüfsumme, der Linker setzt sonst eine Zufallszahl und lässt die Prüfsumme leer
pe = pefile.PE(ZIEL + "/Knesset Tycoon.exe"); pe.FILE_HEADER.TimeDateStamp = int(time.time()); pe.OPTIONAL_HEADER.CheckSum = pe.generate_checksum(); d_ = pe.write(); pe.close(); open(ZIEL + "/Knesset Tycoon.exe", "wb").write(d_)
open(ZIEL + "/README.txt", "w", encoding="utf-8-sig", newline="\r\n").write(open(H + "/README_Spieler.txt", encoding="utf-8").read())
L = P + "/licenses"; os.makedirs(L); shutil.move(P + "/LICENSE.txt", L + "/Python.txt"); shutil.copy(R + "/oberflaeche/web/schrift/OFL.txt", L + "/Heebo font.txt"); shutil.copy(Q + "/WebView2.txt", L)
for d in sorted(glob.glob(S + "/*.dist-info")):
    n = os.path.basename(d).split("-")[0]; t = [p for p in glob.glob(d + "/**/*", recursive=True) if os.path.isfile(p) and re.search(r"licen[sc]e|copying|notice", os.path.basename(p), re.I)]
    m = open(d + "/METADATA", encoding="utf-8").read().split("\n\n")[0]; kopf = "\n".join(z for z in m.splitlines() if re.match(r"(Name|Version|Home-page|License|Classifier: License|Project-URL)", z))
    open(f"{L}/{n}.txt", "w", encoding="utf-8").write(kopf + "\n\n" + "\n\n".join(open(p, encoding="utf-8", errors="replace").read() for p in sorted(t)))
    if not t: print("ohne Lizenztext", n)
