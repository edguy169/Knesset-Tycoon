"""Gemeinsame Listen bei Kommunalwahlen, dieselbe Verhandlung wie vor einer Knessetwahl (484, Entscheidung von Pascal vom 26. Dezember 2026,
gleiches System, gleiche Verhandlungen, kein Limit). Gerechnet wird mit kern/vt/block3.py und den Umfragen vor Ort. Anders sind nur die Hürde
des Rats, die Größe des Rats für den Wert eines Platzes und das Amt, um das es geht, der Bürgermeister statt des Ministerpräsidenten. Eine
Rotation gibt es vor Ort nicht, zugesagt wird der Vizeposten. Alle Orte eines Termins laufen Runde für Runde nebeneinander, damit der
Spieler sie in einem Fenster hat."""
import sys, contextlib
from . import listen as LI, spieler as SP
from .aktionen.listen import Mensch, Zug, unpassend
B = LI._B
_INHALT = ("V", "P", "WZK", "CH", "BW", "LAGER", "CAND", "_BC", "_PT", "_MF", "ALT_LISTEN", "ALT_KEY", "ALT_FORM", "EINHEIT_LISTEN", "CHANCE_REG", "BEWEG_P", "ZUGESTAENDNIS",
           "PLATZ_EXTRA", "POKER_GROLL", "SCHL_NEU", "SCHL_AKTIV", "ALT_BILANZ", "GRUND", "RAT_STRENG", "RAT_FUEHRUNG", "BUND", "ALLEIN", "HERAUS", "EIGEN", "MENSCH", "CHANCE_FN", "ZUWACHS_FN")
_WERTE = ("HUERDE", "MODELL_FAKTOR", "STRATEGISCH", "PLATZ_W", "KOMMUNAL", "pol_lager")
def _sichern(): return {n: (list if isinstance(getattr(B, n), list) else dict if isinstance(getattr(B, n), dict) else set)(getattr(B, n)) for n in _INHALT}, {n: getattr(B, n) for n in _WERTE}
def _setzen(x):
    for n, v in x[0].items():
        z = getattr(B, n)
        if isinstance(z, list): z[:] = v
        else: z.clear(); z.update(v)
    for n, v in x[1].items(): setattr(B, n, v)
    B._SITZE_SP.clear(); B._SG.clear()   # ihr Schlüssel kennt die Hürde nicht
@contextlib.contextmanager
def _im(o):
    """Block 3 rechnet solange mit dem Ort o, danach steht der alte Stand wieder da."""
    vorher = _sichern(); sp, sg = dict(B._SITZE_SP), dict(B._SG); alt = sys.argv; sys.argv = ["block3.py", "1"] + LI.REGELN
    try:
        if o.stand is not None: _setzen(o.stand)
        yield
        o.stand = _sichern()
    finally: _setzen(vorher); B._SITZE_SP.update(sp); B._SG.update(sg); sys.argv = alt

def lager(s):
    """Politisches Lager aller Parteien im ganzen Land, vor Ort gilt dasselbe."""
    from . import listenereignis as LE
    class O: stand = None
    with _im(O):
        LE.einstellen(s, {p: max(0.05, float(x)) for p, x in (getattr(s, "umfrage_partei_sitze", None) or {}).items()} or {"Likud": 1.0})
        from . import waehler as W
        out = {p: B.pol_lager(p) for p in W.PARTEIEN if p in B.POS and p in B.WZK and B.WZK[p] in B.WZ}
        return out

class MenschOrt(Mensch):
    def __init__(self, s, r, stadt, n): super().__init__(s); self.ort, self.stadt, self.groesse = r, stadt, n; self.verlauf = {}
    def ueberboten(self, p, M, listen): super().ueberboten(p, M, listen); self.verlauf.setdefault(p, []).append(dict(self.weg_[p][-1], ergebnis="ueberboten"))
    def erlaubt(self, art): return art in ("platz", "spitze") or art == "zusage" and self.stadt
    def _felder(self): return {"stadt": self.ort, "hat_bm": self.stadt}
    def melde_weg(self, p, y):
        if y["von"]: self.s.melde(f"{y['von'][0]} überbietet {p} bei {y['partner'][0]} in {self.ort}, Liste {'+'.join(y['liste'])}")
        else: self.s.melde(f"{y['partner'][0]} geht in {self.ort} mit {p} doch auf keine Liste")
    def fertig(self, listen, form): self._beginn(listen)

class Ort:
    def __init__(self, s, r, v, n, stadt, huerde, saat, lag, alt):
        from . import listenereignis as LE
        self.r, self.stadt, self.n, self.v, self.stand, self.ergebnis = r, stadt, n, v, None, None
        self.m = MenschOrt(s, r, stadt, n) if any(SP.ist(p) for p in v) else None
        with _im(self):
            LE.einstellen(s, dict(v)); B.HUERDE = 100 * huerde / n; B.MODELL_FAKTOR = None; B.STRATEGISCH = False; B.PLATZ_W = 5 * 120 / n; B.KOMMUNAL = {"stadt": stadt}
            B.pol_lager = lambda x: lag.get(x)
            B.LAGER.clear(); B.LAGER.update({(p, q): B.pol_gleich(p, q) for p in B.P for q in B.P})
            for n_ in ("ALT_KEY", "ALT_FORM", "EINHEIT_LISTEN", "CHANCE_REG", "BEWEG_P", "GRUND", "ZUGESTAENDNIS", "PLATZ_EXTRA", "POKER_GROLL"): getattr(B, n_).clear()
            B.ALT_LISTEN[:] = [list(L) for L, _ in alt]; B.ALT_FORM.update({"+".join(sorted(L)): f for L, f in alt})
            B.BUND.clear()   # 98 (Pascal) jeder Rat hat seine eigenen Fraktionen, mit denen der Knesset hat das nichts zu tun
            for f_ in (getattr(s, "kommunal_listen", None) or {}).get(r) or []:
                for x_ in f_: B.BUND[x_] = {y_ for y_ in f_ if y_ != x_}
            B.MENSCH[0] = self.m; self.g = B.verhandlung(saat); self.warte = None
        self.weiter(None)
    def weiter(self, x):
        with _im(self):
            try: self.warte = self.g.send(x)
            except StopIteration as e: self.warte = None; self.ergebnis = e.value; self.zug = dict(B.ZUGESTAENDNIS); self.platz = dict(B.PLATZ_EXTRA)

def _daten(o, z, p, erg):
    """Was der Spieler zu einem Ort sieht."""
    with _im(o):
        d = z.lage() if z is not None and z.L is not None else None; fest = next((L for L in o.warte[1][1] if p in L), [p])
        x = {"stadt": o.r, "hat_bm": o.stadt, "liste": z.L if d else fest, "angebote": [], "moeglich": [], "unpassend": [], "ueberboten": []}
        if d: x.update({k: d[k] for k in ("angebote", "moeglich", "unpassend", "ueberboten")})
        for a in x["angebote"]: a["sitze_allein"] = round(a["sitze_allein"] * o.n / 120); a["sitze_gemeinsam"] = round(a["sitze_gemeinsam"] * o.n / 120)
        x["aussicht"] = SP.farbe_chance(1 - B.pfall(B.listenstimmen(list(x["liste"]))[0])); x["ergebnisse"] = erg.pop((p, o.r), [])
        return x

def verhandeln(s, orte):
    """Alle Orte bis zum Ende verhandeln, gibt (Orte, was der Spieler von der letzten Runde noch nicht gesehen hat) zurück."""
    erg = {}; fertig = set()
    while any(o.warte for o in orte):
        halt = [o for o in orte if o.warte and o.warte[0] == "nachbessern"]
        if halt:
            for o in halt:
                with _im(o): x = o.m.nachbessern(*o.warte[1])
                o.weiter(x)
            continue
        dran = [o for o in orte if o.warte]; antw = {o.r: ([], set()) for o in dran}; runde = dran[0].warte[1][0]
        for o in dran:
            with _im(o): o.m._beginn(o.warte[1][1])
        for p in sorted(SP.alle(), key=SP.nummer):
            zs = {}
            for o in dran:
                rd, listen, an_mich, hv, versucht = o.warte[1]
                if any(p in L for L in listen): zs[o.r] = Zug(o.m, p, rd, listen, an_mich, hv, versucht, *antw[o.r])
            nach = {o.r: o for o in dran}
            for _ in range(12):
                d = [_daten(o, zs.get(o.r), p, erg) for o in dran if o.r in zs]
                if not d or p in fertig and not any(x.get("angebote") for x in d): break   # 18 zum Ende, nur ein Angebot hält noch an
                a, par = SP.frage_jetzt(p, "kommunal_listen", "KommunalListen", {"runde": runde + 1, "orte": d}, ["schicken", "weiter", "ende"])
                if a == "ende": fertig.add(p)
                for r, schritte in (par.get("orte") or {}).items():
                    o, z = nach[r], zs[r]
                    if z.L is None: continue
                    with _im(o):
                        for x in schritte:
                            if x["tun"] == "anbieten":
                                M = next((M for M in z.frei() if "+".join(M) == x["ziel"]), None)
                                if M is None or unpassend(z.L + M): erg.setdefault((p, r), []).append({"partner": x["ziel"].split("+"), "ergebnis": "passt_nicht"}); continue
                            elif x["angebot"] not in ["+".join(a_[0]) for a_ in z.ange]: continue
                            z.tun(x["tun"], {k: w for k, w in x.items() if k != "tun" and (k not in ("rot_mp", "rot_spitze"))})
                            y = o.m.stand.pop(p, None)
                            if y: erg.setdefault((p, r), []).append(y); o.m.verlauf.setdefault(p, []).append(y)
                if a in ("weiter", "ende"): break
        for o in dran: o.weiter(antw[o.r][0])
    return erg
