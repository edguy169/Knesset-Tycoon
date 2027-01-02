"""js_api für die Seiten. Dieselbe Klasse bedient das Fenster (fenster.py) und den kleinen Testserver (server.py)."""
import base64, datetime, json, os, re, shutil, sys, threading, traceback
HIER = os.path.dirname(os.path.abspath(__file__))
def sauber(x):
    """macht aus numpy, date, tuple und set einfache JSON-Werte"""
    if x is None or isinstance(x, (str, bool, int)): return x
    if isinstance(x, float): return x if x == x and abs(x) != float("inf") else None
    if isinstance(x, dict): return {str(k) if not isinstance(k, tuple) else "|".join(map(str, k)): sauber(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, set, frozenset)): return [sauber(v) for v in x]
    if hasattr(x, "isoformat"): return x.isoformat()
    if hasattr(x, "item") and getattr(x, "ndim", 0) == 0: return sauber(x.item())
    if hasattr(x, "tolist"): return sauber(x.tolist())
    return str(x)
def ordner():
    """Ordner für Spielstände und Einstellungen, unter Windows AppData, sonst im Benutzerordner"""
    o = os.environ.get("KNESSET_ORDNER") or os.path.join(os.environ.get("APPDATA") or os.path.join(os.path.expanduser("~"), ".local", "share"), "Knesset-Tycoon")
    os.makedirs(o, exist_ok=True); return o

# Was an der Regierung so wichtig ist, dass es als Fenster kommt
_REGIERUNG = re.compile(r"(Regierung |Neuwahl am |Auftrag zur Regierungsbildung|Empfehlungen für |Versuch \d+ von |Nächster Versuch |Letzte Gespräche in Versuch |Keine Regierung |Konstruktives Misstrauensvotum|Nachverhandlung, Regierung |Erweiterung, Regierung |Koalition ohne Mehrheit|Bestätigung gescheitert|.+ (lässt die Regierung platzen|löst die Knesset auf|verlässt die Koalition|bleibt in der Regierung und verlässt .+|gibt den Auftrag zur Regierungsbildung zurück.+|verhandelt über .+ ohne .+|wirft .+ aus der Regierung))")
# 193 Was die eigene Partei direkt trifft, öffnet ein Fenster
_EIGENES = re.compile(r"(Streit zwischen .* über die Antwort|löst sich nach der Wahl auf|bricht die Zusage an|löst die gemeinsame Fraktion|kündigt die gemeinsame Fraktion|verlässt die Fraktion|bricht beim Kerninteresse|verliert in der Nachverhandlung|übernimmt die freien Ressorts|führt einen Flügel in|tritt aus .+ aus$|spaltet sich|verlässt die Ratskoalition)")
def _spieler():
    from kern import spieler as SP; return set(SP.alle())
def _eigenes(p, e):
    if not _EIGENES.search(e[1]) or _REGIERUNG.match(e[1]): return False
    from kern import politiker as PO, regierung as RG
    ich = {x for q in _spieler() for x in (q, PO.FRAKTION_DER_PARTEI.get(q)) if x}; w = e[1]
    L = getattr(p.s, "listen", None) or {}
    return any(re.search(r"(?<!\w)" + re.escape(x) + r"(?!\w)", w) for x in ich | {l for l, ps in L.items() if set(ps) & ich})
def _regierung_text(e, spr):
    from . import namen
    return namen.meldung(e, spr)

def _getrennt(p):
    """190 Die eigene Liste, wenn sie ohne gemeinsame Fraktion antritt"""
    s = p.s
    for ps in (getattr(s, "listen", None) or {}).values():
        if len(ps) > 1 and set(ps) & _spieler() and (getattr(s, "listen_form", None) or {}).get("+".join(sorted(ps)), True) is False: return list(ps)
    return None

def sprache_vorgabe():
    """Sprache beim ersten Start. Deutsch auf einem deutschen Windows, sonst Englisch"""
    try:
        if os.name == "nt": import ctypes; return "de" if ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF == 7 else "en"
        return "de" if (os.environ.get("LANG") or "de").lower().startswith(("de", "c")) else "en"
    except Exception: return "en"

def _frei(o, n):
    """Pfad im Ordner o für die Datei n, mit Nummer, wenn es sie schon gibt"""
    a, b = os.path.splitext(n); k = 2; x = os.path.join(o, n)
    while os.path.exists(x): x = os.path.join(o, f"{a} {k}{b}"); k += 1
    return x

class Bruecke:
    def __init__(self, partie=None):
        self._p = partie; self._schloss = threading.RLock(); self._n = None; self._fenster = None; self._ruf = 0; self._exe = False; self._e = self._einst_lesen()
    # ---- Einstellungen des Programms (Sprache, Tempo), unabhängig vom Spielstand
    def _datei(self): return os.path.join(ordner(), "einstellungen.json")
    def _einst_lesen(self):
        try: e = json.load(open(self._datei(), encoding="utf-8"))
        except Exception: e = {}
        return {"sprache": sprache_vorgabe(), "ereignisse": "historisch", "tempo": 2, "tutorial": True, **(e if isinstance(e, dict) else {})}
    def _einst_schreiben(self):
        t = self._datei() + ".neu"
        with open(t, "w", encoding="utf-8") as f: json.dump(self._e, f, ensure_ascii=False)
        os.replace(t, self._datei())
    def lebt(self): self._ruf = 0; return True   # die Seite im Browser meldet sich, siehe start.py
    def start(self): return {"sprache": self._e["sprache"], "spiel": self._p is not None}
    def texte(self, sprache):
        with open(os.path.join(HIER, "sprache", ("en" if sprache == "en" else "de") + ".json"), encoding="utf-8") as f: return json.load(f)
    def sprache_setzen(self, sprache):
        self._e["sprache"] = "en" if sprache == "en" else "de"; self._einst_schreiben()
        if self._p is not None: self._p.optionen["sprache"] = self._e["sprache"]
        return {"ok": True}
    def optionen_setzen(self, o):
        with self._schloss:
            for k in ("ereignisse", "tempo", "tutorial"):
                if k in o: self._e[k] = o[k]
            if "tutorial" in o and self._p is not None: self._p.optionen["tutorial"] = {"schritt": None, "gesehen": [], **(self._p.optionen.get("tutorial") or {}), "an": bool(o["tutorial"])}
            self._einst_schreiben()
            if self._p is not None:
                if "ereignisse" in o and o["ereignisse"] != self._p.optionen.get("ereignisse"):
                    r = self._p.ausfuehren("option_setzen", name="ereignisse", wert=o["ereignisse"])
                    if not r.get("ok"): return r
                if "tempo" in o: self._p.optionen["tempo"] = o["tempo"]
            return {"ok": True}
    def tutorial_setzen(self, t):
        """Stand des Tutorials, liegt beim Spiel und wird mit gesichert"""
        with self._schloss:
            if self._p is not None and isinstance(t, dict):
                n = t.get("schritt"); self._p.optionen["tutorial"] = {"an": bool(t.get("an")), "schritt": int(n) if isinstance(n, int) else None, "gesehen": sorted({str(x)[:40] for x in t.get("gesehen") or []})}
            return {"ok": True}
    # ---- Ansehen
    def ansicht(self, bildschirm, param=None):
        from . import ansichten
        with self._schloss:
            p = dict(param or {}); p.update(_sprache=self._e["sprache"], _name=bildschirm)
            if self._p is None and bildschirm not in OHNE_SPIEL: return {"umleiten": "Menue"}
            if bildschirm == "Zuletzt": bildschirm = "Main"
            from kern.regierung import _V   # 331 (Eichrunde 1.2, Berichtigung) Wer in der Regierungsbildung mögliche Koalitionen ansieht, rechnet deren
            merk = [(x, dict(x)) for x in (_V.WR, _V.RANG, _V.REICH)]   # Wunschressorts aus. Die blieben stehen, und das Spiel lief danach anders weiter
            try: d = ansichten.ansicht(self._p, bildschirm, **p)
            finally:
                for x, alt in merk:
                    for k in [k for k in x if k not in alt and (x is _V.REICH or k not in _V.F)]: del x[k]
                    x.update(alt)   # 343 eine Fraktion, die erst beim Ansehen entstand (144), behält ihre Werte, sonst bricht die Verhandlung ab
            d.setdefault("einstellungen", self._e)
            if bildschirm in ("Menue", "Spielstart"): d["szenarien"] = self.szenarien()
            return sauber(d)
    # ---- Neues Spiel
    @staticmethod
    def _gruendung(g):
        """Felder des Gründungsfensters in die Form von kern/aktionen/gruendung.py"""
        c = g.get("chef") or {}
        return {"name": str(g.get("name") or "").strip(), "typ": g.get("typ"), "ziele": list(g.get("ziele") or []), **({"haupt": g["haupt"] if g.get("haupt") in g["ziele"] else g["ziele"][0]} if g.get("ziele") and g.get("typ") != "Personen" else {}), "position": g.get("pos") or g.get("position"), "stufen": g.get("stufen"),
                "chef": {"name": str(c.get("name") or "").strip(), "alter": int(c.get("alter") or 0), "milieu": c.get("milieu"), "anteil": c.get("anteil"), "heimat": c.get("heimat"), "typ": c.get("typ"), "bekanntheit": int(c.get("bek") or c.get("bekanntheit") or 0)}}
    def gruendung_pruefen(self, g):
        from . import verbindung as VB
        if not VB.API_ECHT: return {"ok": True}
        from kern.api import gruendung_pruefen
        return sauber(gruendung_pruefen(self._gruendung(g)))
    def neu(self, spieler, optionen):
        """spieler wie in Partie.neu, optionen aus dem Spielstart. ui_ je Spieler (Logo, Farbe, Aussehen) bleibt in der Oberfläche"""
        from . import verbindung as VB
        with self._schloss:
            ui, aus, sp = {}, {}, []
            for x in spieler:
                x = dict(x); g = x.get("gruendung")
                if g:
                    g = dict(g); u = {"farbe": g.get("farbe") if re.fullmatch(r"#[0-9A-Fa-f]{6}", str(g.get("farbe"))) else None, "logo": g.get("logo"), "name": g.get("name")}; ui[g.get("name")] = u
                    if g.get("aussehen"): aus[(g.get("chef") or {}).get("name")] = g["aussehen"]
                    x["gruendung"] = self._gruendung(g)
                sp.append(x)
            o = {"sprache": self._e["sprache"], "ereignisse": self._e["ereignisse"], **(optionen or {}), "parteien_ui": ui, "aussehen": aus}
            tu = bool(o.pop("tutorial", self._e["tutorial"])); self._e["tutorial"] = tu; self._einst_schreiben(); o["tutorial"] = {"an": tu and bool(sp), "schritt": 0 if tu and sp else None, "gesehen": []}
            wert = int(o.pop("startwert", 0) or 0) or int(datetime.datetime.now().timestamp()) % 10 ** 6; szenario = o.pop("szenario", None)
            try:
                if szenario and VB.EDITOR is not None: p = VB.EDITOR.neue_partie(VB.EDITOR.lesen(self._pfad(szenario)), wert, sp, o)
                else: p = VB.Partie.neu(wert, sp, o)
            except NotImplementedError: return {"ok": False, "grund": "noch_nicht_gebaut"}
            except Exception as e:
                if VB.EDITOR is not None and isinstance(e, VB.EDITOR.SzenarioFehler): return {"ok": False, "grund": e.grund, "text": e.text(self._e["sprache"])}
                if isinstance(e, ValueError): return {"ok": False, "grund": str(e)}
                raise
            self._p = p; self._n = None
            for k in ("parteien_ui", "aussehen"): p.optionen.setdefault(k, o[k])
            mitschrift(p); return {"ok": True}
    # ---- Schreiben, nur über kern/api.py
    def _name(self, name, p):
        from . import aktionen
        return aktionen.kern(name, {k: v for k, v in (p or {}).items() if not k.startswith("_")}, self._p)
    def pruefen(self, name, parameter=None):
        with self._schloss:
            if self._p is None: return {"ok": False, "grund": "kein_spiel"}
            from . import ansichten
            n, q = self._name(name, parameter)
            if n is None: return {"ok": False, "grund": q}
            z = self._p.s.zufall.getstate()
            try: return sauber(self._p.pruefen(n, **q))
            except Exception: traceback.print_exc(); return {"ok": False, "grund": "fehler"}
            finally: self._p.s.zufall.setstate(z)
    def pruefen_liste(self, liste): return [self.pruefen(n, p) for n, p in liste]
    def ausfuehren(self, name, parameter=None):
        with self._schloss:
            if self._p is None: return {"ok": False, "grund": "kein_spiel"}
            n, q = self._name(name, parameter)
            if n is None: return {"ok": False, "grund": q}
            return sauber(self._naechste(dict(self._p.ausfuehren(n, **q))))
    def _naechste(self, r):
        """Wartet die Rechnung auf eine Antwort, zeigt die Seite gleich diese Frage"""
        f = next((f for f in self._p.fragen() if f.get("pflicht")), None) if self._p.spieler else None
        if f and str(f["id"]).startswith("j"): r["bildschirm"], r["param"] = f.get("bildschirm") or "Nachrichten", {"frage": f["id"]}
        return r
    def _nach_woche(self, r, n):
        """Verläufe mitschreiben und wählen, welcher Bildschirm nach der Rechnung aufgeht"""
        mitschrift(self._p); neu = [x[1] for x in self._p.s.chronik[n:]]
        if self._p.optionen.pop("wahl_neu", None): r["bildschirm"], r["param"] = "Wahlabend", {"live": 1}
        elif r.get("woche_gerechnet") and any(x.startswith("Kommunalwahl") for x in neu): r["bildschirm"] = "Kommunalwahl"
        else:
            f = next((f for f in self._p.fragen() if f.get("pflicht")), None)
            if f: r["bildschirm"], r["param"] = f.get("bildschirm") or "Nachrichten", {"frage": f["id"]}
        if r.get("woche_gerechnet"):
            # 463 hier hält „Mehrere Wochen“ an
            r["halt"] = any(x.startswith(("Regierung ", "Neuwahl am", "Konstruktives", "Auftrag zur", "Versuch ")) or "gibt den Auftrag" in x or "löst die Knesset" in x for x in neu)
            for x in neu:
                if x.startswith("Wahlkampf zu") and ", Wahltag " in x: r["halt"] = True; r["wahlkampf"] = {"art": "kommunal" if "Kommunalwahlen" in x else "knesset", "tag": x[-10:], "getrennt": None if "Kommunalwahlen" in x else _getrennt(self._p)}   # 465 eigenes Fenster
            w = [m for m in (_regierung_text(e, self._e["sprache"]) for e in self._p.s.chronik[n:] if _REGIERUNG.match(e[1])) if m]
            if w: r["halt"] = True; r["regierung"] = w   # Sturz, Wechsel und Neuwahl als Fenster
            try: w = [m for m in (_regierung_text(e, self._e["sprache"]) for e in self._p.s.chronik[n:] if _eigenes(self._p, e)) if m]
            except Exception: traceback.print_exc(); w = []
            if w: r["halt"] = True; r["eigenes"] = w
            self._n = None; self._sichern_still()
        return r
    def fragen(self): return sauber(self._p.fragen()) if self._p is not None else []
    def aussetzen(self, wochen):
        """73 Der Spieler am Zug setzt aus, danach geht es beim nächsten weiter oder die Woche wird gerechnet"""
        with self._schloss:
            if self._p is None: return {"ok": False}
            n = len(self._p.s.chronik); return sauber(self._nach_woche(dict(self._p.aussetzen(wochen)), n))
    def aussetzen_ende(self, nr):
        with self._schloss: return self._p.aussetzen_ende(nr) if self._p is not None else {"ok": False}
    def stimme_auto(self, an):
        """207 Abstimmungen beim Vorspulen dem Computer überlassen"""
        with self._schloss:
            if self._p is None or not self._p.spieler: return {"ok": False}
            from kern import koalition as KO, spieler as SP
            SP.setzen(self._p.s); p = next(x["partei"] for x in self._p.spieler if x["nr"] == self._p.am_zug or self._p.am_zug is None); KO.stimme_auto_setzen(self._p.s, p, bool(an)); return {"ok": True}
    def fristen(self):
        """475 Offene Fragen, deren Frist mit dieser Woche endet. Kommt keine Antwort, gilt danach die Standardantwort."""
        if self._p is None or not self._p.spieler: return []
        tag = (self._p.s.datum + datetime.timedelta(days=7)).isoformat()
        return sauber([f for f in self._p.fragen() if not f.get("pflicht") and f.get("bis") and (str(f["bis"])[:10] < tag or f["art"] == "abstimmung" and str(f["bis"])[:10] == tag)])   # 494 abgestimmt wird schon am Tag der Frist
    def antworten(self, frage_id, antwort, parameter=None):
        with self._schloss:
            r = dict(self._p.antworten(frage_id, antwort, **(parameter or {})))
            if r.get("zug"):   # die angefangene Woche ist weitergelaufen
                z = self._nach_woche(dict(r["zug"]), self._n if self._n is not None else len(self._p.s.chronik)); r["zug"] = z
                if z.get("bildschirm"): r["bildschirm"], r["param"] = z["bildschirm"], z.get("param")
                return sauber(r)
            return sauber(self._naechste(r))
    def zug_beenden(self):
        with self._schloss:
            if self._p is None: return {"grund": "kein_spiel"}
            if self._n is None: self._n = len(self._p.s.chronik)   # Meldungen ab hier gehören zur laufenden Woche
            return sauber(self._nach_woche(dict(self._p.zug_beenden() or {}), self._n))
    # ---- Spielstände
    def _sichern_still(self):
        from . import verbindung as VB
        if not VB.SPEICHERN_ECHT or self._p.s.datum.toordinal() % 28 >= 7: return
        try: VB.sichern(self._p, os.path.join(ordner(), "automatisch.ktspiel"), "Automatisch")
        except Exception as e: sys.stderr.write(f"Automatisch sichern ging nicht, {e}\n")
    def sichern(self, titel):
        from . import verbindung as VB
        with self._schloss:
            if self._p is None: return {"ok": False, "grund": "kein_spiel"}
            stamm = re.sub(r"[^\w\- ]", "", str(titel), flags=re.U).strip()[:60] or "Spielstand"
            try: VB.sichern(self._p, os.path.join(ordner(), stamm + ".ktspiel"), str(titel)[:80]); return {"ok": True}
            except NotImplementedError: return {"ok": False, "grund": "noch_nicht_gebaut"}
            except Exception: traceback.print_exc(); return {"ok": False, "grund": "speichern_fehler"}
    def liste(self):
        from . import verbindung as VB
        return sauber([{**x, "pfad": os.path.basename(str(x["pfad"]))} for x in VB.liste(ordner())])
    def _pfad(self, name): return os.path.join(ordner(), os.path.basename(str(name)))
    def laden(self, name):
        from . import verbindung as VB
        with self._schloss:
            try: self._p = VB.laden(self._pfad(name))
            except NotImplementedError: return {"ok": False, "grund": "noch_nicht_gebaut"}
            except Exception as e:
                g = getattr(e, "grund", None)
                if g is None: traceback.print_exc()
                return {"ok": False, "grund": {"fehlt": "datei_fehlt", "zu_neu": "datei_zu_neu", "zu_alt": "datei_zu_alt"}.get(g, "datei_kaputt")}
            self._n = None
            self._p.optionen["sprache"] = self._e["sprache"]; return {"ok": True}
    def loeschen(self, name):
        p = self._pfad(name)
        if not p.endswith(".ktspiel") or not os.path.isfile(p): return {"ok": False, "grund": "datei_fehlt"}
        os.remove(p); return {"ok": True}
    # ---- Spielstände mitnehmen, etwa vom Browser in die Windows-Fassung
    def exportieren(self, name):
        """Eine Datei zum Mitnehmen. Im Fenster unter Windows liegt sie danach im Ordner Downloads, im Browser lädt die Seite sie herunter."""
        p = self._pfad(name)
        if not p.endswith(".ktspiel") or not os.path.isfile(p): return {"ok": False, "grund": "datei_fehlt"}
        if self._fenster is None:
            with open(p, "rb") as f: return {"ok": True, "name": os.path.basename(p), "daten": base64.b64encode(f.read()).decode()}
        try: z = os.path.join(os.path.expanduser("~"), "Downloads"); os.makedirs(z, exist_ok=True); x = _frei(z, os.path.basename(p)); shutil.copyfile(p, x); return {"ok": True, "name": os.path.basename(x)}
        except OSError: traceback.print_exc(); return {"ok": False, "grund": "speichern_fehler"}
    def importieren(self, name, daten):
        """Prüft die Datei ganz, erst dann kommt sie zu den Spielständen. Überschreibt nie einen vorhandenen."""
        from kern import speichern as KS
        stamm = re.sub(r"[^\w\-,. ]", "", os.path.splitext(os.path.basename(str(name).replace("\\", "/")))[0], flags=re.U).strip(" .")[:60] or "Spielstand"
        if len(str(daten)) > 280_000_000: return {"ok": False, "grund": "kein_spielstand"}
        t = os.path.join(ordner(), "import.teil")
        try:
            with open(t, "wb") as f: f.write(base64.b64decode(str(daten), validate=True))
            KS.pruefen(t); os.replace(t, x := _frei(ordner(), stamm + ".ktspiel")); return {"ok": True, "pfad": os.path.basename(x)}
        except KS.SpielstandFehler as e: return {"ok": False, "grund": {"zu_neu": "datei_zu_neu", "zu_alt": "datei_zu_alt", "kein_spielstand": "kein_spielstand"}.get(e.grund, "datei_kaputt")}
        except ValueError: return {"ok": False, "grund": "kein_spielstand"}
        except OSError: traceback.print_exc(); return {"ok": False, "grund": "speichern_fehler"}
        finally:
            if os.path.exists(t): os.remove(t)
    # ---- Anzeige, die nichts am Spiel ändert
    def staat_setzen(self, name, flagge): self._p.optionen["staat"] = {"name": str(name)[:60], "flagge": int(flagge)}; return {"ok": True}
    def name_wuerfeln(self):
        """Hebräischer Name für eine neue Partei, keiner der schon im Spiel steht"""
        from . import hebraeisch as HE, namen as N
        r = HE.wuerfeln(N.PARTEI.values()); return {"ok": True, "name": r["name"], "bedeutung": r["bedeutung"][self._e["sprache"]]}
    def person_wuerfeln(self, milieu, frau, belegt=()):
        """Name für die eigene Figur aus denselben Listen wie neue Politiker im Spiel, nach Milieu und Geschlecht"""
        from . import namen as N
        return {"ok": True, "name": N.person_wuerfeln(str(milieu), bool(frau), belegt)}
    def name_uebersetzen(self, text):
        from . import hebraeisch as HE
        return HE.uebersetzen(str(text)[:60])
    def szenarien(self):
        """Eigene Szenarien aus dem Editor, das Szenario 2015 steht fest im Menü"""
        from . import verbindung as VB
        if VB.EDITOR is None: return []
        return [{"datei": os.path.basename(x["pfad"]), "name": x["name"], "parteien": VB.EDITOR.lesen(x["pfad"])["aenderungen"].get("parteien") or {}} for x in VB.EDITOR.liste(ordner()) if x["pfad"] and not x["fehler"]]
    def szenario_sichern(self, daten, name=""):
        from . import verbindung as VB
        if VB.EDITOR is None: return {"ok": False, "grund": "noch_nicht_gebaut"}
        from . import aktionen
        return sauber(aktionen.editor_sichern(VB.EDITOR, daten, ordner(), name, self._e["sprache"]))
    def beenden(self):
        if self._fenster: self._fenster.destroy(); return {"ok": True}
        self._ruf = 10 ** 6; return {"ok": True, "browser": not self._exe}
OHNE_SPIEL = {"Menue", "Spielstart", "Gruendung", "Aussehen", "Optionen", "Speichern", "Logos", "Editor", "EditorPolitiker", "EditorMilieus", "EditorGesetze", "EditorBeziehungen", "EditorSperrklausel"}

def wahl_merken(X, s, o, m, d):
    """Ergebnis einer neuen Knessetwahl festhalten, wahl_neu heißt, der Wahlabend steht noch aus"""
    n = getattr(s, "wahlen_gezaehlt", 0); w = o.setdefault("wahlen", []); tag = m.get("termin"); t_ = s.termine.get("knesset"); m["termin"] = t_.isoformat() if t_ else None   # letzte_wahl ist der Montag der Woche, gewählt wird am Termin
    if n and (not w or w[-1].get("n") != n):
        LS = list(s.wahl_anteile or {}); R = X.W.M.R; D = X.W.M.D; reg = {}
        try:   # die Spalten von share_L stehen in der Reihenfolge der Listen am Wahltag, die auch wahl_anteile hat
            assert len(LS) == len(R["share_L"][0])
            for r, x in D["regionen"].items():
                v = [0.0] * len(LS)
                for g, (mi, a) in enumerate(X.MM.GRUPPEN):
                    y = x["anteile"][mi] * D["anteile"][mi][a] * D["beteiligung"][mi][a]
                    for j in range(len(LS)): v[j] += y * float(R["share_L"][g][j])
                t = sum(v) or 1; reg[r] = {L: round(z / t, 4) for L, z in zip(LS, v)}
        except Exception: traceback.print_exc()
        bet = {}
        try:
            for mi, (_, x) in X.UM._anteile_milieu().items(): bet[mi] = float(x)
        except Exception: traceback.print_exc()
        rest = {r: 1.0 if r in X.KM.STAEDTE else 1.1 for r in D["regionen"]}; wb = sum(x["wb"] for x in D["regionen"].values())   # Doc Wahlbeteiligung, außerhalb der Großstädte Faktor 1,1
        f = {mi: sum(rest[r] * x["wb"] * x["anteile"][mi] for r, x in D["regionen"].items()) / max(1, sum(x["wb"] * x["anteile"][mi] for x in D["regionen"].values())) for mi in bet}
        ges = sum(x["wb"] * x["anteile"][mi] * min(.95, bet[mi] * rest[r]) for r, x in D["regionen"].items() for mi in bet) / wb if bet else None
        ls = {L: list(p) for L, p in (getattr(s, "listen", None) or X.W._START_LISTEN).items()}; roh = {L: int(k) for L, k in (getattr(s, "sitze_wahl", None) or s.sitze).items()}
        for L, ps in ls.items():   # Liste ohne gemeinsame Fraktion, ihre Sitze stehen bei den Parteien
            if len(ps) > 1 and not roh.get(L): roh[L] = sum(int(s.sitze.get(x, 0)) for q in ps for x in (q if q not in ls else None, f"{q} (Fraktion)") if x)
        alt = w[-1] if w else None; vor = alt["sitze"] if alt else vorher_2013(s, ls); vora = alt["anteile"] if alt else ANTEIL_2013
        w.append({"n": n, "datum": tag or str(getattr(s, "letzte_wahl", None) or d), "sitze": roh, "anteile": {L: round(float(a), 4) for L, a in (s.wahl_anteile or {}).items()}, "vorher": dict(vor), "vorher_anteile": dict(vora), "listen": ls, "regionen": reg,
                  "beteiligung": sorted(([mi, round(100 * min(.95, x * f[mi]))] for mi, x in bet.items()), key=lambda y: -y[1]) if bet else None, "beteiligung_gesamt": round(100 * ges, 1) if ges else None, "abkommen": [list(x) for x in (getattr(s, "abkommen", None) or [])], "je_partei": {p: int(round(k)) for p, k in (getattr(s, "sitze_parteien", None) or {}).items() if k}})
        o["wahl_neu"] = n
def mitschrift(partie):
    """Verläufe, die der Kern nicht merkt (Land, Mitglieder, Beliebtheit, Ergebnis je Region am Wahltag, Amtszeiten). Liegt in
    partie.optionen, wird also mit gesichert, wirkt auf keine Rechnung. Liest nur."""
    from . import ansichten as X
    s, o = partie.s, partie.optionen; m = o.setdefault("mitschrift", {"land": [], "mitglieder": {}, "bel": {}, "mp_liste": [], "mp": {}, "bm_seit": {}}); d = s.datum.isoformat()
    wahl_merken(X, s, o, m, d)   # auch mitten in der Woche, das Ergebnis steht vor der ersten Verhandlung
    if m["land"] and m["land"][-1][0] == d: return
    m["land"].append([d, {k: round(float(s.land[k]), 2) for k in ("wachstum", "arbeitslos", "inflation", "defizit", "schuld", "leitzins")}])
    for p, f in s.fin.items(): m["mitglieder"].setdefault(p, []).append([d, round(float(sum(f["mitglieder"].values())))])
    for q in s.politiker:
        if q["status"] == "aktiv" and q.get("partei"): m["bel"].setdefault(q["name"], []).append([d, round(float(q["bel"]), 1)])
    for v in list(m["mitglieder"].values()) + list(m["bel"].values()) + [m["land"]]:   # nach 5 Jahren wird die ältere Hälfte ausgedünnt
        if len(v) > 260: v[:130] = v[:130:2]
    mp = next((q for q in s.politiker if q.get("amt") == "Ministerpräsident" and q["status"] == "aktiv"), None)
    if mp and (not m["mp_liste"] or m["mp_liste"][-1][1] != mp["name"]): m["mp_liste"].append([d, mp["name"], mp.get("partei")])
    for r in (s.chroniken or {}).get("Regierungen", []):
        if r[0] not in m["mp"] and mp: m["mp"][r[0]] = mp["name"]
    for r, x in s.buergermeister.items():
        if x and m["bm_seit"].get(r, {}).get("name") != x["name"]: m["bm_seit"][r] = {"name": x["name"], "seit": d if r in m["bm_seit"] else None}
ANTEIL_2013 = {"Likud": .151, "Zionistische Union": .164, "Vereinte Liste": .092, "Yesh Atid": .143, "Jüdisches Heim": .091, "Shas": .087, "Yisrael Beiteinu": .083, "UTJ": .052, "Meretz": .045}   # aus dem Entwurf Wahlabend (Ergebnis minus Veränderung seit 2013)
def vorher_2013(s, listen):
    from kern import finanzen as FI
    return {L: sum(FI.STICHTAG_2015.get(p, 0) for p in ps) for L, ps in listen.items() if any(p in FI.STICHTAG_2015 for p in ps)}
