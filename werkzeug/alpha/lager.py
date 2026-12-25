import builtins, io, os, zipfile, sys
ORT = os.path.normcase(os.path.normpath(os.path.abspath(sys.modules[__name__].__loader__.archive)))
_z = zipfile.ZipFile(ORT); _n = {x.lower() for x in _z.namelist()}; _o = builtins.open
def _innen(p):
    try: q = os.path.normcase(os.path.normpath(os.path.abspath(os.fspath(p))))
    except TypeError: return None
    return q[len(ORT) + 1:].replace("\\", "/") if q.startswith(ORT + os.sep) else None
_namen = {x.lower(): x for x in _z.namelist()}
def oeffne(p, mode="r", *a, **k):
    i = _innen(p) if isinstance(p, (str, os.PathLike)) else None
    if i is None: return _o(p, mode, *a, **k)
    n = _namen.get(i.lower())
    if n is None or "r" not in mode: raise FileNotFoundError(2, "fehlt", i)
    b = io.BytesIO(_z.read(n))
    return b if "b" in mode else io.TextIOWrapper(b, encoding=k.get("encoding") or "utf-8")
def gibt_es(p):
    i = _innen(p); return os.path.exists(p) if i is None else i.lower() in _namen
builtins._kt_open = oeffne; builtins._kt_exists = gibt_es
