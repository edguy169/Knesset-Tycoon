"""Einziger Zugang der Oberfläche zum Schreiben (uebergabe/bau/schnittstelle_v1.md). Eine Partie hält den Spielstand, die Spieler und wer
am Zug ist. Alles darin ist einfach sicherbar, angefangene Rechnungen liegen nie darin (siehe kern/spieler.py).

Weil der Kern Zustand in Modulvariablen hält, lebt je Prozess immer nur eine Partie."""
import datetime
from . import spiel, spieler as SP, kommunal, ereignisse, koalition
from . import aktionen as AK
from .aktionen import gruendung, merken, listen as AL

STANDARD = {"ereignisse": "historisch", "kommunal": "ein_tag", "sprache": "de"}
STARTPARTEIEN = ("Likud", "Awoda", "Hatnua", "Yesh Atid", "Kulanu", "Jüdisches Heim", "Tkuma", "Shas", "Yisrael Beiteinu", "UTJ", "Meretz",
                 "Hadash", "Ra'am", "Balad", "Ta'al", "Otzma", "Yachad", "Zehut")

class _Leer: pass
_FRISCH = []
VORBEREITEN = []   # Funktionen ohne Parameter, die geänderte Startdaten einsetzen (Editor), laufen vor jedem neuen Spiel nach frisch()
def frisch():
    """Alle Modulvariablen des Kerns wie nach dem Programmstart. Ohne das rechnete ein zweites Spiel im selben Programm mit demselben
    Startwert anders als das erste, weil kern/reset.py nicht alles zurückstellt. Der Stand wird beim Laden dieses Moduls gemerkt."""
    if _FRISCH: _FRISCH[0].zurueck()
def _merken():
    import importlib, pkgutil, kern
    for m in pkgutil.iter_modules(kern.__path__):
        if not m.ispkg and m.name != "api" and m.name != "__main__": importlib.import_module("kern." + m.name)
    _FRISCH.append(merken.Stand(_Leer()))

class Partie:
    @classmethod
    def neu(cls, startwert, spieler, optionen=None):
        """spieler = [{"partei": "Likud", "name": "Spieler 1"}] oder [{"gruendung": {...}}], 1 bis 4, leer ist Zuschauer.
        Ungültige Angaben werfen ValueError mit dem Kürzel des Grundes (vorher prüfbar mit start_pruefen)."""
        grund = cls.start_pruefen(spieler, optionen)
        if grund: raise ValueError(grund)
        self = cls.__new__(cls)
        self.optionen = dict(STANDARD, **(optionen or {}))
        frisch()
        for f in VORBEREITEN: f()
        kommunal.modus_setzen(self.optionen["kommunal"]); ereignisse.MODUS = self.optionen["ereignisse"]
        SP.MENSCHEN.clear(); SP.lauf_aus()
        s = self.s = spiel.neues_spiel(startwert)
        self.spieler = []
        for i, x in enumerate(spieler or []):
            if x.get("gruendung"): partei = gruendung.gruenden(s, x["gruendung"])
            else:
                partei = x["partei"]
                if partei == "Zehut": gruendung.zehut(s)
            self.spieler.append({"nr": i, "partei": partei, "name": x.get("name") or f"Spieler {i + 1}"})
        s.menschen = {x["partei"]: x["nr"] for x in self.spieler}; s.fragen = []; s.buchungen = []
        s.haltung_ziel = {}; s.haltung_neu = {}; s.partei_thema = {}; s.stimmen = {}; s.vorgemerkt = {}; s.aufstellung = {}; s.kommunal_spieler = {}; s.dauerbefehle = {}
        SP.setzen(s)
        self.am_zug = self.spieler[0]["nr"] if self.spieler else None
        self._phase = "zug"          # zug oder woche
        self._schritt = 0            # nächster Schritt der angefangenen Woche (spiel.SCHRITTE)
        self._antworten = []         # Antworten für den laufenden Schritt oder Vorgang
        self._frage = None           # offene Frage, auf die eine Rechnung wartet
        self._vorgang = None         # Aktion oder Antwort, die auf eine Frage wartet
        self._chronik_ab = len(s.chronik)
        for x, y in zip(self.spieler, spieler or []):
            if y.get("gruendung"): AL.start_frage(s, x["partei"])
        if self.spieler: AK.zug_beginn(s)
        return self

    @staticmethod
    def start_pruefen(spieler, optionen=None):
        o = dict(STANDARD, **(optionen or {}))
        if o["ereignisse"] not in ("historisch", "locker", "aus") or o["kommunal"] not in ("bezirk", "ein_tag"): return "option_ungueltig"
        spieler = spieler or []
        if len(spieler) > 4: return "zu_viele_spieler"
        ps = [x.get("partei") for x in spieler if not x.get("gruendung")]
        if any(p not in STARTPARTEIEN for p in ps): return "partei_unbekannt"
        if len(set(ps)) != len(ps): return "partei_doppelt"
        namen = []
        for x in spieler:
            if x.get("gruendung"):
                if kommunal.A.POS and not isinstance(x["gruendung"], dict): return "gruendung_ungueltig"
                g = gruendung.pruefen(x["gruendung"], namen)
                if g: return g
                namen.append(str(x["gruendung"]["name"]).strip())
        return None

    def option_setzen(self, name, wert):
        """Option im laufenden Spiel ändern. Das geht bei den historischen Ereignissen und der Sprache, die Art der Kommunalwahlen steht mit
        dem Spielstart fest."""
        if self._frage or self._phase == "woche": return {"ok": False, "grund": "frage_offen"}
        if name == "ereignisse":
            if wert not in ("historisch", "locker", "aus"): return {"ok": False, "grund": "option_ungueltig"}
            if wert != self.optionen["ereignisse"]: ereignisse.modus_wechseln(self.s, wert)
        elif name == "sprache":
            if wert not in ("de", "en"): return {"ok": False, "grund": "option_ungueltig"}
        else: return {"ok": False, "grund": "nur_beim_start"}
        self.optionen[name] = wert; return {"ok": True, "grund": None}

    # ---- Aktionen ----
    def _partei(self): return next((x["partei"] for x in self.spieler if x["nr"] == self.am_zug), None)
    def _sperre(self):
        if self.am_zug is None: return "zuschauer"
        if self._frage: return "frage_offen"
        if self._phase == "woche": return "woche_laeuft"
        return None

    def aktionen(self, bereich=None):
        """Alle Aktionen mit ihren Parametern. erlaubt sagt, ob sie jetzt grundsätzlich möglich ist, der genaue Fall kommt mit pruefen."""
        SP.setzen(self.s); sp = self._sperre(); p = self._partei(); out = []
        for a in AK.liste(bereich):
            grund = sp or AK.grundsaetzlich(self.s, p, a)
            out.append({"name": a.name, "bereich": a.bereich, "parameter": {} if self.am_zug is None else AK.parameter(self.s, p, a), "erlaubt": grund is None, "grund": grund})
        return out

    def pruefen(self, name, **parameter):
        SP.setzen(self.s); sp = self._sperre(); a = AK.finde(name)
        if a is None: return {"ok": False, "grund": "unbekannte_aktion", "preis": None, "farbe": None, "folgen": {}}
        if sp: return {"ok": False, "grund": sp, "preis": None, "farbe": None, "folgen": {}}
        return AK.pruefen(self.s, self._partei(), a, parameter)

    def ausfuehren(self, name, **parameter):
        r = self.pruefen(name, **parameter)
        if not r["ok"]: return {"ok": False, "grund": r["grund"], "ergebnis": None}
        self._antworten = []; self._vorgang = {"art": "aktion", "name": name, "partei": self._partei(), "parameter": dict(parameter), "zug": self.am_zug}
        return self._vorgang_rechnen()

    def _vorgang_rechnen(self):
        """Eine Aktion oder die Folge einer Antwort ausführen. Braucht sie die Antwort eines Spielers, bleibt sie stehen und wird danach
        mit der Antwort wiederholt."""
        s, v = self.s, self._vorgang; st = merken.Stand(s); n = len(s.chronik)
        SP.lauf_an(self._antworten)
        try:
            if v["art"] == "aktion": erg = AK.ausfuehren(s, v["partei"], AK.finde(v["name"]), v["parameter"])
            else: erg = AK.folge(s, v["frage"], v["antwort"], v["parameter"])
        except SP.FrageOffen as e:
            st.zurueck(); SP.setzen(s); self._frage = e.frage; self.am_zug = SP.nummer(e.frage["partei"])
            return {"ok": False, "grund": "antwort_noetig", "ergebnis": {"frage": e.frage["id"], "am_zug": self.am_zug}}
        except BaseException:
            st.zurueck(); SP.setzen(s); SP.lauf_aus(); self._vorgang = None; self._antworten = []; self.am_zug = v["zug"]; raise
        finally: SP.lauf_aus()
        self._vorgang = None; self._antworten = []; self.am_zug = v["zug"]; self._abgleichen()
        erg = dict(erg or {}); g = erg.pop("grund", None); erg.setdefault("meldungen", [list(x) for x in s.chronik[n:]])
        return {"ok": g is None, "grund": g, "ergebnis": SP._iso(erg)}

    def _abgleichen(self):
        """Nach Fusion oder Anschluss führt ein Spieler eine andere Partei, oder er fällt weg."""
        m = {n: p for p, n in (getattr(self.s, "menschen", None) or {}).items()}
        for x in self.spieler:
            if x["nr"] in m: x["partei"] = m[x["nr"]]
        self.spieler = [x for x in self.spieler if x["nr"] in m]; SP.setzen(self.s)
        if not self.spieler: self.am_zug = None
        elif self.am_zug not in m: self.am_zug = next((x["nr"] for x in self.spieler if x["nr"] > (self.am_zug if self.am_zug is not None else -1)), self.spieler[0]["nr"])

    # ---- Fragen ----
    _AUSSEN = ("id", "art", "bildschirm", "partei", "daten", "antworten", "pflicht", "bis", "standard")
    def fragen(self):
        """Offene Fragen an den Spieler am Zug. Wartet eine Rechnung auf eine Antwort, steht nur diese da."""
        if self.am_zug is None: return []
        SP.setzen(self.s)
        fr = [self._frage] if self._frage else ([] if self._phase == "woche" else SP.offene(self.s, self._partei()))
        return [{k: (SP._iso(f.get(k)) if k == "bis" else f.get(k)) for k in self._AUSSEN} for f in fr]

    def antworten(self, frage_id, antwort, **parameter):
        """Antwort auf eine Frage. Wartete eine Rechnung auf sie, läuft diese gleich weiter, zug enthält dann, was auch zug_beenden liefert."""
        SP.setzen(self.s); s = self.s
        if self._frage and self._frage["id"] == frage_id:
            f = self._frage; g = AK.antwort_pruefen(s, f, antwort, parameter)
            if g: return {"ok": False, "grund": g, "ergebnis": None}
            self._antworten.append({"art": f["art"], "partei": f["partei"], "antwort": antwort, "parameter": dict(parameter)}); self._frage = None
            if self._vorgang:
                r = self._vorgang_rechnen()
                return dict(r, ok=True, grund=None) if r["grund"] == "antwort_noetig" else dict(r, ok=True)
            return {"ok": True, "grund": None, "ergebnis": None, "zug": self._rechnen()}
        if self._frage: return {"ok": False, "grund": "frage_offen", "ergebnis": None}
        f = next((x for x in SP.offene(s, self._partei()) if x["id"] == frage_id), None) if self._phase == "zug" else None
        if f is None: return {"ok": False, "grund": "frage_unbekannt", "ergebnis": None}
        g = AK.antwort_pruefen(s, f, antwort, parameter)
        if g: return {"ok": False, "grund": g, "ergebnis": None}
        self._antworten = []; self._vorgang = {"art": "folge", "frage": f, "antwort": antwort, "parameter": dict(parameter), "zug": self.am_zug, "partei": f["partei"]}
        return self._vorgang_rechnen()

    # ---- Zug und Woche ----
    def _bild(self, gerechnet, meldungen=(), grund=None):
        return {"woche_gerechnet": gerechnet, "am_zug": self.am_zug, "meldungen": [list(x) for x in meldungen], "fragen": len(self.fragen()),
                "ende": None, "grund": grund}

    def zug_beenden(self):
        """Beendet den Zug. Der letzte Spieler rechnet damit die Woche. Bleibt sie an einer Frage stehen, ist woche_gerechnet falsch und
        die Frage steht in fragen(). grund sagt, warum der Zug nicht endet (frage_offen)."""
        SP.setzen(self.s)
        if self._frage: return self._bild(False, grund="frage_offen")
        if self._phase == "zug" and self.am_zug is not None:
            if any(f["pflicht"] for f in SP.offene(self.s, self._partei())): return self._bild(False, grund="frage_offen")
            n = next((x["nr"] for x in self.spieler if x["nr"] > self.am_zug and x["nr"] not in self._pausen()), None)
            if n is not None: self.am_zug = n; return self._bild(False)
        if self._phase == "zug":
            self._phase = "woche"; self._schritt = 0; self._antworten = []; self._chronik_ab = len(self.s.chronik)
            if self.spieler:
                self._ablauf()
                if self._frage: return self._bild(False)
        return self._rechnen()

    # 73 Aussetzen bei mehreren Spielern
    def _pausen(self): return self.__dict__.setdefault("pause", {})
    def aussetzen(self, wochen):
        """Der Spieler am Zug setzt für einige Wochen aus, die anderen spielen allein weiter. Abstimmungen übernimmt so lange der Computer nach
        den Regeln der Partei. Es endet vorzeitig, sobald ihn etwas fragt."""
        if self.am_zug is None or self._phase != "zug" or self._frage: return self._bild(False, grund="frage_offen")
        if all(x["nr"] == self.am_zug or x["nr"] in self._pausen() for x in self.spieler): return self._bild(False, grund="alle_setzen_aus")
        if any(f["pflicht"] for f in SP.offene(self.s, self._partei())): return self._bild(False, grund="frage_offen")
        nr, p = self.am_zug, self._partei()
        self._pausen()[nr] = self.s.datum + datetime.timedelta(weeks=int(wochen)); koalition.stimme_auto_setzen(self.s, p, True)
        return self.zug_beenden()
    def aussetzen_ende(self, nr=None):
        for n in ([nr] if nr is not None else list(self._pausen())):
            if self._pausen().pop(n, None) is None: continue
            p = next((x["partei"] for x in self.spieler if x["nr"] == n), None)
            if p: SP.setzen(self.s); koalition.stimme_auto_setzen(self.s, p, False)
        return {"ok": True}
    def _pausen_pruefen(self):
        for x in self.spieler:
            bis = self._pausen().get(x["nr"])
            if bis and (self.s.datum >= bis or any(f["art"] != "abstimmung" for f in SP.offene(self.s, x["partei"]))): self.aussetzen_ende(x["nr"])

    def _ablauf(self):
        """Fragen ohne Pflicht, deren Frist mit dieser Woche endet, gehen mit ihrer Standardantwort aus."""
        s = self.s; tag = s.datum + datetime.timedelta(days=7)
        for f in [f for f in s.fragen if f.get("bis") and f["bis"] < tag]:
            if f not in s.fragen: continue
            try: AK.folge(s, f, f["standard"], {})
            except SP.FrageOffen: SP.frage_weg(s, f["art"], f["partei"], f.get("schluessel"))

    def _rechnen(self):
        s = self.s; kette = spiel.SCHRITTE
        while self._schritt < len(kette):
            schritt, faellig = kette[self._schritt]
            if faellig is not None and not faellig(s): self._schritt += 1; continue
            if not self.spieler: schritt(s); self._schritt += 1; continue
            st = merken.Stand(s) if schritt is not spiel._w_datum else None
            SP.lauf_an(self._antworten)
            try: schritt(s)
            except SP.FrageOffen as e:
                st.zurueck(); SP.setzen(s); self._frage = e.frage; self.am_zug = SP.nummer(e.frage["partei"]); self.aussetzen_ende(self.am_zug)
                return self._bild(False, s.chronik[self._chronik_ab:])
            except BaseException:
                if st: st.zurueck()
                SP.setzen(s); raise
            finally: SP.lauf_aus()
            self._antworten = []; self._schritt += 1; self._abgleichen()
        self._schritt = 0; self._phase = "zug"; m = s.chronik[self._chronik_ab:]
        if self.spieler: self._pausen_pruefen(); self.am_zug = next((x["nr"] for x in self.spieler if x["nr"] not in self._pausen()), self.spieler[0]["nr"]); AK.zug_beginn(s)
        return self._bild(True, m)

def gruendung_pruefen(felder):
    """Grund, warum die Angaben im Gründungsfenster nicht gehen, sonst None. Dazu die vorgeschlagenen Stufen und Zielmilieus."""
    g = gruendung.pruefen(felder); pos = (felder or {}).get("position")
    try: st = gruendung.stufen_vorschlag(pos); z = gruendung.ziele_vorschlag(felder)
    except Exception: st, z = None, []
    return {"ok": g is None, "grund": g, "stufen": st, "ziele": z}

_merken()
