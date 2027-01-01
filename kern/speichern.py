"""Speichern und Laden (Bau, Teil 2, Schnittstelle v1).

Der Zustand eines Spiels liegt im Spielstand s, in der Partie und in vielen Modulvariablen der Rechnung (kern/waehler.py, modell.py,
vt/vtest.py, vt/abgeleitet.py, vt/block3.py und weitere). Gesichert wird deshalb alles zusammen als ein Netz von Objekten, also jede
Modulvariable aller Module des Spiels, die Daten enthält. Zeigen zwei Stellen auf dasselbe Objekt, tun sie es nach dem Laden wieder.
So muss niemand eine Liste der Modulvariablen pflegen, neue sind von selbst dabei.

Datei. Ein Zip mit kopf.json (für die Liste der Spielstände), netz.json (Objekte) und felder.bin (Zahlenfelder), Prüfsummen im Kopf.
Kein pickle. Funktionen und Klassen stehen nur als Name in der Datei und werden nur in den Modulen des Spiels gesucht, eine Datei kann
also keinen eigenen Code mitbringen.

Rechen-Zwischenspeicher, deren Schlüssel alle Eingaben enthalten und die sehr groß sind, werden nicht gesichert (LEEREN)."""
import collections, ctypes, datetime, hashlib, importlib, json, marshal, os, pkgutil, random, re, sys, tempfile, types, zipfile
import numpy as np

VERSION = 1                       # Aufbau der Datei. Ältere Fassungen wandelt WANDLER um
ENDUNG = ".ktspiel"
KENNUNG = "Knesset-Tycoon Spielstand"
WANDLER = {}                      # Fassung -> Funktion(netz) -> netz der nächsten Fassung
GRENZE_BYTES = 1 << 30            # entpackt höchstens 1 GB, gegen absichtlich aufgeblähte Dateien

_HIER = os.path.dirname(os.path.abspath(__file__))
_VT = ("abgeleitet", "vtest", "block3", "rob")          # liegen in kern/vt und werden mit kurzem Namen geladen
# nicht gesichert und beim Laden geleert, reine Zwischenspeicher mit vollständigem Schlüssel (kern/modell.py, Geometrie der Milieus)
LEEREN = {("kern.listenereignis", "_EPOCHE"), ("kern.modell", "_GEO"), ("kern.modell", "_GEO_WTS"), ("kern.wahlneu", "_SPEICHER"),
          # Zwischenspeicher der Verhandlung, bis 1.1 machten sie einen Spielstand bis zu 40 MB größer als nötig
          ("abgeleitet", "_WU"), ("kern.gesetze", "_RW_WERT"), ("kern.gesetze", "_RW_SCHNELL"), ("kern.gesetze", "_RW_FARBE"), ("kern.gesetze", "_RW_GEW"),
          ("block3", "_SITZE_SP"), ("block3", "_LWC"), ("vtest", "_WRK"), ("kern.land", "_DRUCK_MEMO"), ("kern.politiker", "_CK_CACHE"), ("kern.politiker", "_CR_CACHE")}
# nicht gesichert und beim Laden nicht angefasst. _BC_C hält die übersetzte C-Rechnung, _IGM eine Lesefunktion, _SNAP den Startzustand
# für neue Spiele, LISTE die historischen Ereignisse mit ihren Funktionen
# (ändert sich nur beim Laden des Moduls), AUSLOESER und WR_STAND ebenso feste Tabellen mit Funktionen
LASSEN = {("block3", "_BC_C"), ("vtest", "_IGM"), ("kern.reset", "_SNAP"), ("kern.ereignisse", "LISTE"), ("kern.rotelinien", "AUSLOESER"),
          ("vtest", "WR_STAND"), ("kern.spiel", "SCHRITTE")}   # SCHRITTE, Ablauf der Woche (Teil 1)
# feste Werte des Wahlmodells und der Beliebtheit (1.2), ein alter Spielstand rechnet nach einer neuen Eichung mit den neuen
LASSEN |= {("kern.wahlneu", x) for x in ("WERT", "SOG_ANT", "RETT_ANT", "TYP_STAERKE", "REL_F", "TYP_START", "STUFE_BEL", "_START")}
LASSEN |= {("kern.waehler", "ASC_NEU"), ("kern.finanzen", "_START_W")}
LASSEN |= {("kern.ansehen", x) for x in ("_G", "SICHERHEIT", "TEMPELBERG", "UN", "EINHEIT", "PARTNER", "LISTE")}
_EIGENE = {"kern.speichern", "kern.anzeige", "kern.statistik", "kern.editor", "kern.api"}   # kein Zustand der Rechnung
# Einfache Werte (Zahl, Text, ja/nein), die sich im Spiel ändern. Stammt ein Spielstand von einem anderen Stand des Programms, kommen nur
# diese aus der Datei, alle übrigen einfachen Werte sind Regelwerte und bleiben die des Programms (geprüft in tests/test_speichern_zustand.py)
IM_SPIEL = {("kern.waehler", "AMT_BETA"), ("kern.waehler", "ASC_AKTUELL"), ("kern.waehler", "ZUSATZ"), ("kern.waehler", "ZUSATZ_ALT"),
            ("kern.waehler", "cap"), ("kern.waehler", "V2"), ("vtest", "_MARKS"), ("kern.sitze", "HUERDE"), ("block3", "HUERDE"),
            ("block3", "MODELL_FAKTOR"), ("block3", "NUR_KOSTEN"), ("block3", "INH_FAKTOR"), ("block3", "_LISTE_MODELL"),
            ("kern.kommunal", "HUERDE_RAT")}   # HUERDE_RAT kommt aus einem Szenario des Editors


class SpielstandFehler(Exception):
    """Fehler beim Sichern oder Laden. grund ist ein Kürzel, text(sprache) der Satz für den Spieler."""
    TEXTE = {
        "fehlt": ("Der Spielstand wurde nicht gefunden.", "The saved game was not found."),
        "kein_spielstand": ("Diese Datei ist kein Spielstand von Knesset-Tycoon.", "This file is not a Knesset Tycoon saved game."),
        "kaputt": ("Der Spielstand ist beschädigt und lässt sich nicht laden.", "The saved game is damaged and cannot be loaded."),
        "zu_neu": ("Der Spielstand stammt aus einer neueren Fassung des Spiels. Bitte das Spiel aktualisieren.",
                   "The saved game comes from a newer version of the game. Please update the game."),
        "zu_alt": ("Der Spielstand stammt aus einer älteren Fassung des Spiels, die nicht mehr geladen werden kann.",
                   "The saved game comes from an older version of the game that can no longer be loaded."),
        "schalter": ("Der Spielstand wurde mit anderen Einstellungen der Rechnung gespielt und lässt sich so nicht laden.",
                     "The saved game was played with different calculation settings and cannot be loaded this way."),
        "schreiben": ("Der Spielstand konnte nicht gespeichert werden. Ist der Ordner beschreibbar und genug Platz frei?",
                      "The game could not be saved. Is the folder writable and is there enough free space?"),
        "nicht_sicherbar": ("Das Spiel enthält etwas, das sich nicht speichern lässt.", "The game contains something that cannot be saved."),
    }
    def __init__(self, grund, einzelheit=""):
        self.grund, self.einzelheit = grund, einzelheit
        super().__init__(self.text() + (f" ({einzelheit})" if einzelheit else ""))
    def text(self, sprache="de"): return self.TEXTE[self.grund][1 if sprache == "en" else 0]


# ---------------------------------------------------------------- Module
def module():
    """Alle Module der Rechnung, Name -> Modul, immer in derselben Reihenfolge. Lädt fehlende nach."""
    import kern.spiel   # lädt auch die Module aus kern/vt
    for n in sorted(x.name for x in pkgutil.iter_modules(sys.modules["kern"].__path__) if not x.ispkg):   # geht auch im gepackten Programm
        if "kern." + n not in _EIGENE: importlib.import_module("kern." + n)
    d = {}
    for n in sorted(sys.modules):
        m = sys.modules[n]
        if n in _EIGENE or n.startswith("kern.aktionen"): continue
        if (n == "kern" or n.startswith("kern.") or n in _VT) and isinstance(m, types.ModuleType): d[n] = m
    return d

def programm():
    """Fingerabdruck des Programms (alle Dateien der Rechnung), sagt, ob ein Spielstand vom selben Stand kommt."""
    if _PROGRAMM[0] is None:
        h = hashlib.sha256(); quellen = 0
        for w, _, ns in sorted(os.walk(_HIER)):
            for n in sorted(ns):
                k = "kern." + n[:-3]
                if n.endswith((".py", ".c")) and k not in _EIGENE and "aktionen" not in w:
                    quellen += 1; h.update(n.encode())
                    with open(os.path.join(w, n), "rb") as f: h.update(f.read())
        if not quellen:   # gepacktes Programm ohne Quelltext, dann der übersetzte Code
            for n, m in module().items():
                try: h.update(marshal.dumps(m.__spec__.loader.get_code(m.__spec__.name)))
                except Exception: h.update(n.encode())
        _PROGRAMM[0] = h.hexdigest()[:16]
    return _PROGRAMM[0]
_PROGRAMM = [None]

def _schalter(d=None):
    """Messschalter, mit denen anders gerechnet wird. bchance_c sagt nur, ob C oder Python rechnet, das Ergebnis ist dasselbe. Der Browser kann
    kein C, seine Spielstände müssen trotzdem unter Windows gehen und umgekehrt."""
    d = {k: v for k, v in sorted((os.environ if d is None else d).items()) if k.startswith("KT_") and not k.startswith("KT_DBG")}
    if "KT_AN" in d:   # rabbiner_liste gehörte bis 1.1.4 zum Standard und wurde für 1.2 entfernt, ältere Spielstände laden trotzdem
        d["KT_AN"] = ",".join(x for x in d["KT_AN"].split(",") if x != "rabbiner_liste")
    if "KT_AUS" in d:
        d["KT_AUS"] = ",".join(x for x in str(d["KT_AUS"]).split(",") if x and x != "bchance_c")
        if not d["KT_AUS"]: del d["KT_AUS"]
    return d

_KEIN_ZUSTAND = (types.ModuleType, type, types.BuiltinFunctionType, types.GenericAlias)
def _variablen(name, m):
    for k, v in list(vars(m).items()):
        if (k.startswith("__") and k.endswith("__")) or isinstance(v, _KEIN_ZUSTAND) or (name, k) in LEEREN or (name, k) in LASSEN or type(v).__module__ == "operator": continue
        yield k, v

def _erlaubtes_modul(n): return n in _VT or n == "kern" or n.startswith("kern.")
_ERLAUBTE_KLASSEN = {}
def erlaube(klasse):
    """Klasse außerhalb von kern zulassen (für Tests und Attrappen). Klassen aus kern gehen immer."""
    _ERLAUBTE_KLASSEN[f"{klasse.__module__}:{klasse.__qualname__}"] = klasse; return klasse

def _klasse(mod, qual):
    k = _ERLAUBTE_KLASSEN.get(f"{mod}:{qual}")
    if k is None and mod == "random" and qual == "Random": k = random.Random
    if k is None and _erlaubtes_modul(mod):
        try: k = importlib.import_module(mod)
        except ImportError: k = None
        for t in qual.split("."): k = vars(k).get(t) if isinstance(k, (types.ModuleType, type)) else None
    if not isinstance(k, type): raise SpielstandFehler("kaputt", f"unbekannte Klasse {mod}.{qual}")
    return k


# ---------------------------------------------------------------- Sichern
_ATOME = (type(None), bool, int, float, str)
class _Schreiber:
    """Verwandelt Objekte in Listen, die JSON kennt. Ein Verweis auf ein Objekt ist [Nummer], einfache Werte stehen direkt da."""
    def __init__(self, mods):
        self.mods = mods; self.nr = {}; self.objekte = []; self.weg = []; self.fn = {}; self.code = None
        for n, m in mods.items():
            for k, v in vars(m).items():
                if isinstance(v, types.FunctionType):
                    if id(v) not in self.fn or (v.__module__ == n and v.__name__ == k): self.fn[id(v)] = (n, k)
        # Funktionen ohne eigenen Namen in Tabellen der Module (etwa spiel.SCHRITTE), ihr Ort ist die Variable und der Weg darin
        self.tabelle = {}
        def tief(o, n, k, weg):
            if isinstance(o, types.FunctionType):
                if id(o) not in self.fn: self.tabelle.setdefault(id(o), (n, k, weg, o.__qualname__))
            elif len(weg) < 4 and type(o) in (list, tuple, dict):
                if len(o) <= 2000:
                    for i, x in enumerate(o.values() if type(o) is dict else o): tief(x, n, k, weg + [i])
        for n, m in mods.items():
            for k, v in vars(m).items():
                if type(v) in (list, tuple, dict) and not k.startswith("__"): tief(v, n, k, [])
        self.wurzeln = {}; self.puffer = []; self.laenge = 0; self.nutzer = collections.Counter()

    # erster Durchgang, alle Objekte finden
    def sammeln(self, o, ort):
        stapel = [(o, ort)]
        while stapel:
            o, ort = stapel.pop()
            if type(o) in _ATOME or id(o) in self.nr: continue
            if isinstance(o, (np.generic, datetime.date, datetime.timedelta, types.ModuleType, type)): continue
            if isinstance(o, types.FunctionType) and (id(o) in self.fn or id(o) in self.tabelle and self.code_ort(o, None) is None): continue
            self.nr[id(o)] = len(self.objekte); self.objekte.append(o); self.weg.append(ort)
            stapel.extend((x, ort) for x in reversed(self.kinder(o, ort)))
    def kinder(self, o, ort):
        t = type(o)
        if isinstance(o, dict):
            if t not in (dict, collections.Counter, collections.OrderedDict, collections.defaultdict): raise SpielstandFehler("nicht_sicherbar", f"{ort}, {t}")
            r = [x for kv in o.items() for x in kv]
            return r + [o.default_factory] if t is collections.defaultdict else r
        if t in (list, tuple, set, frozenset, collections.deque): return list(o)
        if isinstance(o, np.ndarray):
            if o.dtype.hasobject: raise SpielstandFehler("nicht_sicherbar", f"{ort}, Feld mit Objekten")
            self.nutzer[id(self.wurzel(o))] += 1; return []
        if isinstance(o, random.Random): return []
        if isinstance(o, types.MethodType): return [o.__self__]
        if isinstance(o, types.FunctionType):   # Funktion in einer Funktion, dazu ihre festgehaltenen Werte
            self.code_ort(o, ort)
            return [c.cell_contents for c in (o.__closure__ or ())] + list(o.__defaults__ or ())
        mod = t.__module__
        if (_erlaubtes_modul(mod) or f"{mod}:{t.__qualname__}" in _ERLAUBTE_KLASSEN) and hasattr(o, "__dict__") and not isinstance(o, BaseException): return [vars(o)]
        raise SpielstandFehler("nicht_sicherbar", f"{ort}, {mod}.{t.__qualname__}")
    def code_ort(self, f, ort):
        if self.code is None:
            self.code = {}
            def tief(c, wurzel, pfad):
                for i, x in enumerate(c.co_consts):
                    if isinstance(x, types.CodeType): self.code.setdefault(id(x), (wurzel, pfad + [i])); tief(x, wurzel, pfad + [i])
            for n, m in self.mods.items():
                for k, v in vars(m).items():
                    if isinstance(v, types.FunctionType) and v.__module__ == n:
                        v = getattr(v, "__wrapped__", v); tief(v.__code__, [n, k], [])
        x = self.code.get(id(f.__code__))
        if x is None and ort is None: return None
        if x is None: raise SpielstandFehler("nicht_sicherbar", f"{ort}, Funktion {f.__module__}.{f.__qualname__}")
        return x
    @staticmethod
    def wurzel(a):
        while isinstance(a.base, np.ndarray): a = a.base
        return a

    # zweiter Durchgang, schreiben
    def wert(self, o):
        t = type(o)
        if t is int: return ["id", self.nr[o]] if o > 1 << 32 and o in self.nr else o   # manche Zwischenspeicher merken sich id(objekt)
        if t in _ATOME: return o
        n = self.nr.get(id(o))
        if n is not None: return [n]
        if t is datetime.date: return ["d", o.isoformat()]
        if t is datetime.datetime: return ["dt", o.isoformat()]
        if t is datetime.timedelta: return ["td", o.days, o.seconds, o.microseconds]
        if t is np.float64: return ["f", float(o)]
        if isinstance(o, np.generic): return ["np", o.dtype.str, o.item()]
        if t is types.FunctionType: return ["fn", *self.fn[id(o)]] if id(o) in self.fn else ["ft", *self.tabelle[id(o)]]
        if isinstance(o, type): return ["k", o.__module__, o.__qualname__]
        if t is types.ModuleType and _erlaubtes_modul(o.__name__): return ["m", o.__name__]
        raise SpielstandFehler("nicht_sicherbar", str(t))
    def feld(self, a):
        w = self.wurzel(a)
        if w is not a and self.nutzer[id(w)] == 1 and (a.flags.c_contiguous or a.flags.f_contiguous): w = a   # sieht als einziger hinein
        if id(w) not in self.wurzeln:
            if w.flags.c_contiguous or w.flags.f_contiguous or w.nbytes == 0: b = w.tobytes(order="A"); start = w.__array_interface__["data"][0]
            else:   # Speicher dahinter samt Lücken
                from numpy.lib.array_utils import byte_bounds
                start, ende = byte_bounds(w); b = ctypes.string_at(start, ende - start)
            self.wurzeln[id(w)] = (len(self.puffer), start, w); self.puffer.append(b)
        i, start, _ = self.wurzeln[id(w)]
        return ["A", i, a.dtype.str, list(a.shape), list(a.strides), a.__array_interface__["data"][0] - start if a.size else 0, bool(a.flags.writeable)]
    def objekt(self, o):
        w = self.wert; t = type(o)
        if isinstance(o, dict):
            kv = [w(x) for p in o.items() for x in p]
            if t is dict: return ["D", *kv]
            if t is collections.Counter: return ["C", *kv]
            if t is collections.OrderedDict: return ["O", *kv]
            f = o.default_factory; eingebaut = {list: "list", dict: "dict", int: "int", float: "float", set: "set", None: None}
            return ["DD", ["e", eingebaut[f]] if f in eingebaut else w(f), *kv]
        if t is list: return ["L", *map(w, o)]
        if t is tuple: return ["T", *map(w, o)]
        if t is set: return ["S", *map(w, o)]
        if t is frozenset: return ["F", *map(w, o)]
        if t is collections.deque: return ["Q", o.maxlen, *map(w, o)]
        if isinstance(o, np.ndarray): return self.feld(o)
        if isinstance(o, random.Random): v, z, g = o.getstate(); return ["Z", v, list(z), g]
        if t is types.MethodType: return ["B", w(o.__self__), o.__name__]
        if t is types.FunctionType:
            (n, k), pfad = self.code_ort(o, "")
            return ["FN", n, k, pfad, o.__qualname__, [w(c.cell_contents) for c in (o.__closure__ or ())], None if o.__defaults__ is None else [w(x) for x in o.__defaults__]]
        return ["I", t.__module__, t.__qualname__, w(vars(o))]

def _netz(partie=None):
    mods = module(); S = _Schreiber(mods); s = getattr(partie, "s", None)
    halt = []   # vars(o) muss bis zum Ende dasselbe Objekt bleiben
    S.sammeln(partie, "Partie")
    var = {}
    for n, m in mods.items():
        var[n] = {}
        for k, v in _variablen(n, m):
            if isinstance(v, types.FunctionType) and id(v) not in S.fn: continue
            S.sammeln(v, f"{n}.{k}"); halt.append(v); var[n][k] = v
    werte = {n: {k: S.wert(v) for k, v in d.items()} for n, d in var.items()}
    # Tabellen mit solchen Funktionen gehören zum Programm. Stammt der Spielstand von einem anderen Stand, bleibt die des Programms
    tab = sorted({(n, k) for n, k, _, _ in S.tabelle.values() if (n, k) not in LASSEN})
    netz = {"tabellen": [list(x) for x in tab], "partie": S.wert(partie), "module": werte, "objekte": [S.objekt(o) for o in S.objekte]}
    return netz, S.puffer


# ---------------------------------------------------------------- Laden
_EINGEBAUT = {"list": list, "dict": dict, "int": int, "float": float, "set": set, None: None}
class _Leser:
    def __init__(self, netz, puffer, mods, gleich):
        self.netz, self.puffer, self.mods, self.gleich = netz, [np.frombuffer(bytearray(b), np.uint8) for b in puffer], mods, gleich
        self.roh = netz["objekte"]; self.ob = [None] * len(self.roh); self.da = [False] * len(self.roh); self.spaeter = []; self.bau = set()
    def funktion(self, n, k):
        if not _erlaubtes_modul(n): raise SpielstandFehler("kaputt", f"unbekanntes Modul {n}")
        try: f = vars(importlib.import_module(n)).get(k)
        except ImportError: f = None
        if not isinstance(f, types.FunctionType): raise SpielstandFehler("kaputt", f"unbekannte Funktion {n}.{k}")
        return f
    def wert(self, x):
        if type(x) is not list: return x
        if len(x) == 1: return self.objekt(x[0])
        a = x[0]
        if a == "id": return id(self.objekt(x[1]))
        if a == "d": return datetime.date.fromisoformat(x[1])
        if a == "dt": return datetime.datetime.fromisoformat(x[1])
        if a == "td": return datetime.timedelta(x[1], x[2], x[3])
        if a == "f": return np.float64(x[1])
        if a == "np": return np.dtype(x[1]).type(x[2])
        if a == "fn": return self.funktion(x[1], x[2])
        if a == "ft": return self.aus_tabelle(*x[1:])
        if a == "k": return _klasse(x[1], x[2])
        if a == "m" and _erlaubtes_modul(x[1]): return importlib.import_module(x[1])
        raise SpielstandFehler("kaputt", f"unbekannter Wert {a}")
    def aus_tabelle(self, n, k, weg, name):
        try:
            o = vars(self.mods[n])[k]
            for i in weg: o = list(o.values())[i] if isinstance(o, dict) else o[i]
        except (KeyError, IndexError, TypeError): o = None
        if not _erlaubtes_modul(n) or not isinstance(o, types.FunctionType) or o.__qualname__ != name: raise SpielstandFehler("kaputt" if self.gleich else "zu_alt", f"{n}.{k}")
        return o
    def objekt(self, i):
        """Leere Hülle, der Inhalt folgt in fuellen. Unveränderliche Objekte entstehen sofort ganz."""
        if self.da[i]: return self.ob[i]
        x = self.roh[i]; a = x[0]
        if a in ("T", "F", "B"):
            if i in self.bau: raise SpielstandFehler("kaputt", "Kreis in unveränderlichen Objekten")
            self.bau.add(i)
        if a == "D": o = {}
        elif a == "L": o = []
        elif a == "S": o = set()
        elif a == "T": o = tuple(self.wert(y) for y in x[1:])
        elif a == "F": o = frozenset(self.wert(y) for y in x[1:])
        elif a == "C": o = collections.Counter()
        elif a == "O": o = collections.OrderedDict()
        elif a == "DD": o = collections.defaultdict(_EINGEBAUT[x[1][1]] if x[1][0] == "e" else self.wert(x[1]))
        elif a == "Q": o = collections.deque(maxlen=x[1])
        elif a == "Z": o = random.Random(); o.setstate((x[1], tuple(x[2]), x[3]))
        elif a == "A": o = self.feld(x)
        elif a == "I": k = _klasse(x[1], x[2]); o = k.__new__(k)
        elif a == "FN": o = self.innere_funktion(x)
        elif a == "B": o = getattr(self.wert(x[1]), x[2])
        else: raise SpielstandFehler("kaputt", f"unbekanntes Objekt {a}")
        self.ob[i] = o; self.da[i] = True; return o
    def feld(self, x):
        _, i, dt, form, schritte, versatz, schreibbar = x
        dt = np.dtype(dt)
        if dt.hasobject: raise SpielstandFehler("kaputt", "Feld mit Objekten")
        o = np.ndarray(tuple(form), dt, self.puffer[i].data, versatz, tuple(schritte)) if 0 not in form else np.zeros(tuple(form), dt)
        o.flags.writeable = schreibbar; return o
    def innere_funktion(self, x):
        _, n, k, pfad, qual, zellen, vorgaben = x
        f = self.funktion(n, k); c = getattr(f, "__wrapped__", f).__code__; gefunden = None
        try:
            for i in pfad: c = c.co_consts[i]
            if isinstance(c, types.CodeType) and c.co_qualname == qual: gefunden = c
        except IndexError: pass
        if gefunden is None:   # anderer Stand des Programms, nach dem Namen suchen
            def tief(c):
                for y in c.co_consts:
                    if isinstance(y, types.CodeType):
                        if y.co_qualname == qual: return y
                        z = tief(y)
                        if z is not None: return z
            gefunden = tief(getattr(f, "__wrapped__", f).__code__)
        if gefunden is None or len(gefunden.co_freevars) != len(zellen): raise SpielstandFehler("zu_alt", qual)
        z = tuple(types.CellType() for _ in zellen)
        o = types.FunctionType(gefunden, vars(importlib.import_module(n)), gefunden.co_name, None, z); o.__qualname__ = qual
        self.spaeter.append((o, z, zellen, vorgaben)); return o
    def fuellen(self, i, o):
        x = self.roh[i]; a = x[0]; w = self.wert
        if a in ("D", "C", "O", "DD"):
            ab = 2 if a == "DD" else 1
            for j in range(ab, len(x), 2): dict.__setitem__(o, w(x[j]), w(x[j + 1]))
        elif a == "L": o.extend(w(y) for y in x[1:])
        elif a == "S": o.update(w(y) for y in x[1:])
        elif a == "Q": o.extend(w(y) for y in x[2:])
        elif a == "I": o.__dict__ = w(x[3])

def _einsetzen(netz, puffer, gleich):
    """Baut alles neu auf und setzt es erst dann in die Module ein. Bis dahin bleibt das laufende Spiel unberührt."""
    from . import reset
    mods = module()
    for n in netz["module"]:   # Module, die erst im Lauf des Spiels geladen werden
        if n not in mods and n.startswith("kern."):
            try: importlib.import_module(n)
            except ImportError: pass
    mods = module()
    if reset._SNAP is None and netz is not _URZUSTAND[2]:   # frischer Prozess, sonst hielte das nächste neue Spiel den geladenen Stand für den Start
        urzustand_merken(); reset.merken()
    L = _Leser(netz, puffer, mods, gleich)
    unbekannt = [n for n in netz["module"] if n not in mods]
    if unbekannt and gleich: raise SpielstandFehler("kaputt", "Module " + ", ".join(unbekannt))
    # Behälter, die ein Modul schon hält, bleiben dieselben Objekte und bekommen nur neuen Inhalt. Wer sie von außen eingebunden hat
    # (etwa die Oberfläche mit from kern.waehler import PARTEIEN), sieht so den geladenen Stand
    tab = {tuple(x) for x in netz.get("tabellen", [])}
    fest = {}; vergeben = set(); art = {"D": dict, "L": list, "S": set}
    setzen = []
    for n, d in netz["module"].items():
        if n not in mods: continue
        lebend = vars(mods[n])
        for k, x in d.items():
            if (n, k) in LASSEN or (n, k) in LEEREN or (not gleich and (n, k) in tab): continue
            einfach = type(x) is not list or len(x) > 1
            if not gleich and einfach and k in lebend and (n, k) not in IM_SPIEL: continue
            if not gleich and einfach and type(x) is list and x[0] == "fn" and k not in lebend: continue   # 484 Funktion, die es im neuen Stand des Programms nicht mehr gibt
            setzen.append((n, k, x))
            if type(x) is list and len(x) == 1 and x[0] not in fest:
                alt = lebend.get(k)
                if type(alt) is art.get(L.roh[x[0]][0]) and id(alt) not in vergeben: fest[x[0]] = alt; vergeben.add(id(alt))
    for i, alt in fest.items(): L.ob[i] = alt; L.da[i] = True
    partie = L.wert(netz["partie"])
    werte = [(n, k, L.wert(x)) for n, k, x in setzen]
    neu = {}   # Inhalt der festen Behälter erst daneben aufbauen
    i = 0
    for i in range(len(L.roh)):
        o = L.objekt(i)
        if i in fest: o = neu[i] = type(o)()
        L.fuellen(i, o)
    for o, z, zellen, vorgaben in L.spaeter:
        for c, x in zip(z, zellen): c.cell_contents = L.wert(x)
        if vorgaben is not None: o.__defaults__ = tuple(L.wert(x) for x in vorgaben)
    # ab hier wird eingesetzt
    for i, alt in fest.items():
        alt.clear()
        if isinstance(alt, list): alt.extend(neu[i])
        else: alt.update(neu[i])
    for n, k in LEEREN: vars(mods[n])[k].clear()
    for n, k, v in werte: setattr(mods[n], k, v)
    if gleich:
        for n, m in mods.items():
            da = netz["module"].get(n)
            if da is None: continue
            for k, v in list(_variablen(n, m)):
                if k not in da and not isinstance(v, types.FunctionType): delattr(m, k)
    return partie


# ---------------------------------------------------------------- Datei
def _json(x): return json.dumps(x, ensure_ascii=False, separators=(",", ":")).encode("utf-8", "surrogatepass")

def _kopf(partie, titel):
    s = getattr(partie, "s", None); sp = getattr(partie, "spieler", None) or []; am = getattr(partie, "am_zug", None)
    wer = next((x for x in sp if x.get("nr") == am), sp[0] if sp else None)
    return {"kennung": KENNUNG, "version": VERSION, "titel": titel or "", "datum": s.datum.isoformat() if s is not None else None,
            "partei": (wer or {}).get("partei"), "parteien": [x.get("partei") for x in sp],
            "gespeichert_am": datetime.datetime.now().replace(microsecond=0).isoformat(), "programm": programm(), "schalter": _schalter()}

def sichern(partie, pfad, titel=""):
    """Sichert das ganze Spiel. Geschrieben wird erst eine Datei daneben, dann umbenannt, ein Abbruch lässt den alten Stand heil.
    Ändert nichts am laufenden Spiel und zieht keinen Zufall."""
    netz, puffer = _netz(partie); pfad = os.path.abspath(os.fspath(pfad))
    n = _json(netz); f = b"".join(puffer); k = _kopf(partie, titel)
    k["laengen"] = [len(b) for b in puffer]; k["pruefsumme"] = {"netz": hashlib.sha256(n).hexdigest(), "felder": hashlib.sha256(f).hexdigest()}
    tmp = None
    try:
        os.makedirs(os.path.dirname(pfad), exist_ok=True)
        h, tmp = tempfile.mkstemp(prefix=".ktspiel_", suffix=".tmp", dir=os.path.dirname(pfad))
        with os.fdopen(h, "wb") as d:
            with zipfile.ZipFile(d, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as z:
                z.writestr("kopf.json", _json(k)); z.writestr("netz.json", n); z.writestr("felder.bin", f)
            d.flush(); os.fsync(d.fileno())
        os.replace(tmp, pfad); tmp = None
    except OSError as e: raise SpielstandFehler("schreiben", str(e)) from e
    finally:
        if tmp and os.path.exists(tmp): os.unlink(tmp)

def _kopf_lesen(z):
    i = z.getinfo("kopf.json")
    if i.file_size > 1 << 24: raise SpielstandFehler("kaputt")
    k = json.loads(z.read(i))
    if not isinstance(k, dict) or k.get("kennung") != KENNUNG: raise SpielstandFehler("kein_spielstand")
    if not isinstance(k.get("version"), int): raise SpielstandFehler("kaputt")
    return k

def _lesen(pfad):
    if not os.path.isfile(pfad): raise SpielstandFehler("fehlt", os.path.basename(os.fspath(pfad)))
    try:
        with open(pfad, "rb") as d: anfang = d.read(4)
        if anfang[:2] != b"PK": raise SpielstandFehler("kein_spielstand")
        with zipfile.ZipFile(pfad) as z:
            if "kopf.json" not in z.namelist(): raise SpielstandFehler("kein_spielstand")
            k = _kopf_lesen(z)
            if k["version"] > VERSION: raise SpielstandFehler("zu_neu")
            if sum(i.file_size for i in z.infolist()) > GRENZE_BYTES: raise SpielstandFehler("kaputt", "zu groß")
            n = z.read("netz.json"); f = z.read("felder.bin")
        if hashlib.sha256(n).hexdigest() != k["pruefsumme"]["netz"] or hashlib.sha256(f).hexdigest() != k["pruefsumme"]["felder"]: raise SpielstandFehler("kaputt", "Prüfsumme")
        netz = json.loads(n.decode("utf-8", "surrogatepass"))
        puffer = []; p = 0
        for l in k["laengen"]: puffer.append(f[p:p + l]); p += l
        if p != len(f): raise SpielstandFehler("kaputt", "Felder")
        for v in range(k["version"], VERSION):
            if v not in WANDLER: raise SpielstandFehler("zu_alt")
            netz = WANDLER[v](netz)
        return k, netz, puffer
    except SpielstandFehler: raise
    except zipfile.BadZipFile as e: raise SpielstandFehler("kaputt", str(e)) from e
    except Exception as e: raise SpielstandFehler("kaputt", type(e).__name__) from e

def _fehlende_fraktion(p):
    """493 Spielstände, in denen eine Liste mit Sitzen keine Fraktion hat (Yachad mit Otzma nach der Wahl 2015). Sie bekommt sie jetzt, die
    Regierung bleibt, wie sie ist."""
    s = getattr(p, "s", None)
    from . import listenereignis as LE, politiker as PO
    fehlt = [L for L, n in (getattr(s, "sitze", None) or {}).items() if n and L not in LE.FRAKTION_DER_LISTE]
    for L in fehlt:
        # 510 die Liste von der letzten Wahl, nicht die heutige. Sie ist die, deren Parteien zusammen die Sitze haben
        sp = getattr(s, "sitze_parteien", None) or {}
        kand = [(getattr(s, "listen_vorvorher", None) or {}).get(L), (getattr(s, "listen", None) or {}).get(L), L.split("+")]
        ps = next((x for x in kand if x and round(sum(sp.get(q, 0) for q in x)) == s.sitze[L]), None) or (getattr(s, "listen", None) or {}).get(L) or [L]
        V = LE.partei_anteile(s); f = LE._fraktion_fuer(ps, V)
        LE.FRAKTION_DER_LISTE[L] = f; LE._V.SITZE[f] = s.sitze[L]; s.listen_neu = True
        for q in ps: PO.FRAKTION_DER_PARTEI[q] = f
        (s.sitze_parteien or {}).update(LE.sitze_in_liste(s, ps, s.sitze[L], V))
    return p

def _abstimmungsgroll(p):
    """509 Ältere Spielstände kennen den Anteil aus Abstimmungen nicht. Geschätzt nach dem mitgeschriebenen Ursprung des Grolls."""
    for x in getattr(getattr(p, "s", None), "politiker", None) or []:
        if "groll_abst" in x: continue
        for gegen, v in x.get("groll_person", {}).items():
            q = {k: w for k, w in x.get("groll_q", {}).items() if k.startswith(f"person|{gegen}|")}
            abst = sum(w for k, w in q.items() if "entscheidung" in k)
            if abst > 0: x.setdefault("groll_abst", {})[gegen] = v * abst / sum(q.values())
    return p

def _alte_frage(p):
    """484 Ein Spielstand, der mitten in der alten Frage nach den Kommunalwahllisten gesichert ist, stellt sie in der neuen Form noch einmal."""
    an = getattr(p, "_antworten", None); fr = getattr(p, "_frage", None)
    if an is None or getattr(p, "_vorgang", None): return p
    i = next((i for i, a in enumerate(an) if a["art"] == "kommunal_listen" and a["antwort"] == "festlegen"), None)
    if i is None and not (fr and fr["art"] == "kommunal_listen" and "runde" not in fr["daten"]): return p
    if i is not None: del an[i:]
    from . import spieler as SP
    p._frage = None; SP.setzen(p.s); p._rechnen(); return p

def laden(pfad, schalter_egal=False):
    """Lädt einen Spielstand und gibt die Partie zurück. Danach rechnet spiel.woche Zahl für Zahl weiter wie ohne Sichern. Bei einer
    kaputten oder fremden Datei kommt ein SpielstandFehler, das laufende Spiel bleibt dann, wie es war."""
    k, netz, puffer = _lesen(pfad)
    if _schalter(k.get("schalter") or {}) != _schalter() and not schalter_egal: raise SpielstandFehler("schalter")
    try: return _beziehung(_wahlmodell(_ruhende(_chefs_aus_chronik(_abstimmungsgroll(_fehlende_fraktion(_alte_frage(_einsetzen(netz, puffer, k.get("programm") == programm()))))))))
    except SpielstandFehler: raise
    except Exception as e: raise SpielstandFehler("kaputt", f"{type(e).__name__} {e}") from e

def _beziehung(p):
    """1.2 Ältere Spielstände kennen keine Grenze der Beziehungen. Sie fangen mit den Startwerten an, wer gerade zusammenarbeitet, steht auf seiner Stufe."""
    from . import gedaechtnis as GD
    s = p.s; A = GD._A()
    if getattr(s, "bez_deckel", 1) >= 2 or A.DECKEL_FREMD >= 100: return p
    s.bez_deckel = 2; A.DECKEL.clear(); A.DECKEL.update({k: v for k, v in GD.START.items() if k[0] in A.POS and k[1] in A.POS})
    h = GD.HOCH; GD.HOCH = 5200.0
    try: GD.zusammenarbeit(s)
    finally: GD.HOCH = h
    GD.grundwert_neu(s); return p

def _wahlmodell(p):
    """1.2 Ein Spielstand mit dem alten Wahlmodell bekommt die Ausgangswerte des neuen, so weit abgeklungen, wie sie es heute wären. Was eine
    neue Partei an Neuheitsbonus mitbringt, bleibt. Die Beliebtheit je Milieu setzt wahlneu.start_setzen beim ersten Lesen."""
    from . import waehler as W
    s = p.s
    if getattr(s, "wahlmodell", 1) >= 2 or not W._WN.AN: return p
    import datetime
    f = 0.5 ** (max(0, (s.datum - datetime.date(2015, 3, 17)).days) / 365.0 / W.ASC_HALB_JAHRE)
    for q, x in W.ASC_NEU.items():
        if q in W.PARTEI_ASC and q not in W.AUS_PARTEIEN: W.PARTEI_ASC[q] = x * f + (W.NEU_REST.get(q, 0.0) if q not in W.NEU_START else 0.0)
    for m in ("Drusen", "Säkulare Peripherie"):
        if (m, "Shas") in W.PAARE: W.fl_setzen(m, "Shas", W.fl_werte(m, "Shas") * 0.0)
    s.wahlmodell = 2; W.chefs_setzen(s)
    W.setze_listen({L: list(ps) for L, ps in (getattr(s, "listen", None) or W._START_LISTEN).items()})
    return p

def _ruhende(p):
    """221 In älteren Spielständen klang der Abzug aufgegangener Parteien ab, sie bekamen mit der Zeit wieder Stimmen. 231 eine Fraktion, deren
    Partei aufgegangen ist, gehört der Partei, in der sie aufging."""
    from . import buendnis as BU, waehler as W, politiker as PO
    from .regierung import _V
    s = p.s
    from .vt import abgeleitet as _Aa; import sys as _s
    G_ = (_s.modules.get("abgeleitet") or _Aa).G.get("Rückkehrgesetz")   # 154 neue Reihenfolge der Stufen
    Gx = (_s.modules.get("abgeleitet") or _Aa).G; F_ = "Renteneintrittsalter Frauen"
    if F_ not in Gx and "Renteneintrittsalter" in Gx:   # 83 aus einem Gesetz sind zwei geworden, früher ging es abwechselnd erst bei den Frauen hoch
        import copy
        e = Gx["Renteneintrittsalter"]["achsen"]["W"]; n = e.get("n", 0); s0 = e.get("start0", e["start"]); Gx[F_] = copy.deepcopy(Gx["Renteneintrittsalter"]); Gx[F_]["ressortname"] = F_
        for g, k in (("Renteneintrittsalter", n // 2 if n >= 0 else -((1 - n) // 2)), (F_, (n + 1) // 2 if n >= 0 else -((-n) // 2))):
            x = Gx[g]["achsen"]["W"]; x["n"] = k; x["start0"] = s0; x["start"] = max(-100.0, min(100.0, s0 + 5.0 * k))
            if hasattr(s, "start_achsen"): s.start_achsen.setdefault(g, {"W": s0})
    for e in (G_ or {}).get("achsen", {}).values():
        if e["opts"][0][0] == "abschaffen": jetzt = e["opts"][e["start"]][0]; e["opts"] = [e["opts"][1], e["opts"][2], e["opts"][0]]; e["start"] = [x[0] for x in e["opts"]].index(jetzt)
    for q in BU.RUHEND: W.PARTEI_ASC[q] = BU.AUS; W.AUS_PARTEIEN.add(q)
    if getattr(s, "sitze", None) and not (s.regierung or {}).get("uebergang"):   # 184 fehlende Sitze einer Fraktion mit altem und neuem Listennamen
        from .regierung import FRAKTION_DER_LISTE as FL
        neu = {}
        for L, f in FL.items(): neu[f] = neu.get(f, 0) + s.sitze.get(L, 0)
        if sum(neu.values()) == 120 and sum(_V.SITZE.values()) < 118:
            for f, n in neu.items(): _V.SITZE[f] = n
    for f, q in list(_V.HAUPT.items()):
        if q not in BU.RUHEND or not _V.SITZE.get(f): continue
        ziel = {x["partei"] for x in s.politiker if x["status"] == "aktiv" and x.get("fraktion") == f and x.get("partei")}
        if len(ziel) == 1: BU.fraktion_erben(s, f, q, ziel.pop())
    return p

def _chefs_aus_chronik(p):
    """515 Alte Spielstände ohne Verzeichnis der Vorsitzenden bauen es aus den Meldungen nach, der erste Chef aus den Startdaten."""
    from . import politiker as PO
    s = p.s
    if hasattr(s, "chefs_log"): return p
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daten", "daten.json"), encoding="utf-8") as f: start = json.load(f)["CHEFS"]
    log = {q: [[c["name"], None, None]] for q, c in start.items()}
    muster = (r"(?P<n>.+) wird Chef von (?P<p>.+)", r"Der Rat setzt (?P<n>.+) an die Spitze von (?P<p>.+)", r"(?P<n>.+) kehrt nach der Begnadigung als Chef von (?P<p>.+) zurück")
    for tag, text in s.chronik:
        m = next((m for m in (re.fullmatch(x, text) for x in muster) if m), None)
        if not m or m["p"] not in PO.FRAKTION_DER_PARTEI: continue
        L = log.setdefault(m["p"], [])
        if L and L[-1][0] == m["n"] and L[-1][2] is None: continue
        if L and L[-1][2] is None: L[-1][2] = tag
        L.append([m["n"], tag, None])
    s.chefs_log = log; PO.chefs_fortschreiben(s)
    return p

def liste(ordner):
    """Alle Spielstände eines Ordners, neueste zuerst. Liest nur den Kopf jeder Datei. Beschädigte stehen mit fehler darin."""
    r = []
    if not os.path.isdir(ordner): return r
    for n in sorted(os.listdir(ordner)):
        if not n.endswith(ENDUNG): continue
        p = os.path.join(ordner, n); e = {"pfad": p, "titel": n[:-len(ENDUNG)], "datum": None, "partei": None, "gespeichert_am": None, "version": None, "fehler": None}
        try:
            with zipfile.ZipFile(p) as z: k = _kopf_lesen(z)
            e.update({x: k.get(x) for x in ("datum", "partei", "gespeichert_am", "version")}); e["titel"] = k.get("titel") or e["titel"]; e["parteien"] = k.get("parteien")
            if k["version"] > VERSION: e["fehler"] = "zu_neu"
        except SpielstandFehler as x: e["fehler"] = x.grund
        except Exception: e["fehler"] = "kaputt"
        if e["gespeichert_am"] is None: e["gespeichert_am"] = datetime.datetime.fromtimestamp(os.path.getmtime(p)).replace(microsecond=0).isoformat()
        r.append(e)
    return sorted(r, key=lambda e: e["gespeichert_am"], reverse=True)

def pruefen(pfad):
    """Liest eine Datei ganz und prüft sie, ohne sie ins Spiel zu setzen (Importieren). Gibt den Kopf zurück oder wirft SpielstandFehler."""
    k = _lesen(pfad)[0]
    if _schalter(k.get("schalter") or {}) != _schalter(): raise SpielstandFehler("schalter")
    return k

def loeschen(pfad):
    """Löscht einen Spielstand (Knopf Löschen). Nimmt nur Dateien mit der Endung der Spielstände."""
    if not str(pfad).endswith(ENDUNG): raise SpielstandFehler("kein_spielstand")
    if not os.path.isfile(pfad): raise SpielstandFehler("fehlt")
    os.unlink(pfad)


# ---------------------------------------------------------------- Stand im Arbeitsspeicher
def merken(partie=None):
    """Der ganze Stand als Bündel im Arbeitsspeicher, zurück mit zurueck(bündel). Gleicher Weg wie die Datei, ohne sie."""
    netz, puffer = _netz(partie); return _json(netz), puffer
def zurueck(buendel): return _einsetzen(json.loads(buendel[0].decode("utf-8", "surrogatepass")), buendel[1], True)

_URZUSTAND = [None, None, None]   # Bündel, ob gemerkt, Netz beim Zurücksetzen
def urzustand_merken():
    """Merkt den Stand aller Module, solange in diesem Prozess noch kein Spiel lief. Später tut der Aufruf nichts."""
    from . import reset
    if _URZUSTAND[0] is None and reset._SNAP is None: _URZUSTAND[0] = merken()
def frisch():
    """Vor jedem neuen Spiel aufrufen, also in Partie.neu vor spiel.neues_spiel. Danach rechnet das neue Spiel genau wie in einem frisch
    gestarteten Programm. kern/reset.py allein setzt nicht alles zurück, nach einem gespielten oder geladenen Spiel wich das nächste ab."""
    from . import reset
    module()
    if reset._SNAP is None: urzustand_merken(); return
    if _URZUSTAND[0] is None: return   # es lief schon ein Spiel, bevor der Stand gemerkt war, dann bleibt nur kern/reset.py
    _URZUSTAND[2] = netz = json.loads(_URZUSTAND[0][0].decode("utf-8", "surrogatepass"))
    try: _einsetzen(netz, _URZUSTAND[0][1], True)
    finally: _URZUSTAND[2] = None
    reset._SNAP = None
