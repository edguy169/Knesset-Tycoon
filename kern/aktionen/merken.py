"""Ganzen Spielzustand im laufenden Prozess merken und an Ort und Stelle zurückstellen (Spielstand und Modulvariablen).

Gebraucht wird das an zwei Stellen. Die Wochenrechnung läuft zurück, wenn mitten darin eine Frage an einen Spieler auftaucht
(kern/spieler.py, FrageOffen), und pruefen() darf probeweise rechnen, ohne etwas zu ändern, auch den Zufall nicht.

Container auf Modulebene behalten ihre Identität, weil andere Module Verweise darauf halten (POS ist D["POS"]). Ihr Inhalt wird
gesichert, Verweise von einem Container auf einen anderen bleiben Verweise. Funktionen und Klassen gehen nur als Verweis hinein.
Das ist kein Spielstand für die Platte, dafür ist kern/speichern.py da."""
import ctypes, io, os, pickle, sys, types
import collections
import numpy as np

_KERN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_FEST = (types.FunctionType, types.BuiltinFunctionType, types.ModuleType, types.MethodType, type, types.CodeType, ctypes.CDLL, ctypes._CFuncPtr)
_CONT = (dict, list, set, collections.deque)
_AUSSEN = {"kern.api", "kern.spieler", "kern.aktionen", "kern.speichern", "kern.anzeige", "kern.statistik", "kern.editor"}   # eigener Zustand (offene Antworten) oder keiner der Rechnung
# Reine Zwischenspeicher, der Schlüssel enthält alle Eingangswerte, sie bleiben stehen (Laufzeit, _GEO allein sind über 100 MB)
_CACHE = {("kern.modell", "_GEO"), ("kern.modell", "_GEO_WTS"), ("kern.land", "_DRUCK_MEMO")}

# Zwischenspeicher mit unveränderlichen Schlüsseln und Werten, eine flache Kopie reicht (Laufzeit)
_FLACH = {("kern.politiker", "_CK_CACHE"), ("kern.politiker", "_CR_CACHE"), ("kern.politiker", "_CC"), ("abgeleitet", "_WU"), ("kern.vt.abgeleitet", "_WU")}

def _module():
    out = []
    for n, m in list(sys.modules.items()):
        f = getattr(m, "__file__", None)
        if not f or not os.path.abspath(f).startswith(_KERN + os.sep): continue
        if n in _AUSSEN or n.startswith("kern.aktionen."): continue
        out.append((n, m))
    return out

class _Pick(pickle.Pickler):
    def __init__(self, f, wurzeln, halter):
        super().__init__(f, pickle.HIGHEST_PROTOCOL); self.w = wurzeln; self.h = halter
    def persistent_id(self, o):
        t = type(o)
        if t in (str, int, float, bool, tuple) or o is None: return None
        i = id(o)
        if i in self.w: return i
        if isinstance(o, _FEST): self.h[i] = o; return i
        return None

class _Unpick(pickle.Unpickler):
    def __init__(self, f, halter): super().__init__(f); self.h = halter
    def persistent_load(self, i): return self.h[i]

def _inhalt(o):
    if isinstance(o, dict): return ("d", list(o.items()))
    if isinstance(o, (list, collections.deque)): return ("l", list(o))
    if isinstance(o, set): return ("s", sorted(o, key=repr))
    if isinstance(o, np.ndarray): return ("a", o.copy())
    return ("o", list(o.__dict__.items()))

def _zurueck(o, art, x):
    if art == "d": o.clear(); o.update(x)
    elif art == "l":
        if isinstance(o, list): o[:] = x
        else: o.clear(); o.extend(x)
    elif art == "s": o.clear(); o.update(x)
    elif art == "a":
        if o.shape == x.shape and o.flags.writeable: o[...] = x
    else: o.__dict__.clear(); o.__dict__.update(x)

class Stand:
    """Stand(s) merkt, zurueck() stellt wieder her. Beliebig oft zurückstellbar."""
    def __init__(self, s):
        self.mods = _module(); wurzeln = {id(s): s}; self.namen = []
        for n, m in self.mods:
            v = vars(m)
            for k, x in list(v.items()):
                if k.startswith("__"): continue
                self.namen.append((m, k, x))
                if isinstance(x, _CONT) or isinstance(x, np.ndarray): wurzeln[id(x)] = x
                elif hasattr(x, "__dict__") and not isinstance(x, _FEST) and os.path.abspath(getattr(sys.modules.get(type(x).__module__), "__file__", None) or "/").startswith(_KERN + os.sep): wurzeln[id(x)] = x
        self.keys = {(n, k) for n, m in self.mods for k in vars(m)}
        self.wurzeln = wurzeln; self.halter = dict(wurzeln)
        f = io.BytesIO(); p = _Pick(f, wurzeln, self.halter)
        aus = {id(getattr(sys.modules[n], k)) for n, k in _CACHE if n in sys.modules}
        self.flach = [(o, dict(o)) for o in {id(o): o for o in (getattr(sys.modules.get(n), k, None) for n, k in _FLACH) if isinstance(o, dict)}.values()]
        aus |= {id(o) for o, _ in self.flach}
        p.dump([(i, _inhalt(o)) for i, o in wurzeln.items() if i not in aus])
        self.roh = f.getvalue()
    def zurueck(self):
        daten = _Unpick(io.BytesIO(self.roh), self.halter).load()
        for i, (art, x) in daten: _zurueck(self.wurzeln[i], art, x)
        for o, x in self.flach: o.clear(); o.update(x)
        for m, k, x in self.namen:
            if m.__dict__.get(k, _Pick) is not x: m.__dict__[k] = x
        for n, m in self.mods:
            for k in [k for k in vars(m) if (n, k) not in self.keys and not k.startswith("__")]: del m.__dict__[k]
