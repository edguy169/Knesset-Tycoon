"""Ereignis Listen und Stimmteilungsabkommen aus der Sicht der Spieler (Doc Verhandlungen zwischen Parteien, Ablauf beim Ereignis Listen).
Die Rechnung liegt in kern/vt/block3.py (ereignis), dort sitzen Haken, die hier fragen. Das Ereignis läuft in 3 Runden, in jeder sieht der
Spieler die Angebote an ihn und kann eines annehmen, mehr verlangen oder selbst anbieten."""
import datetime, itertools, sys
from .. import spieler as SP, listen as LI
from . import PRUEFER, folge_von
B = LI._B

FORMEN = ("mit_fraktion", "ohne_fraktion")

def _ja_grenze(x): return 5 if B.CH[x]["typ"] == "Strippenzieher" else 0
def _gw(y): return 3 if B.CH[y]["typ"] == "Egoist" else B.tg(y, 1)

def zugestaendnis(neu, x, geber, art, fr, n=1):
    """Was ein Zugeständnis x bringt und den Geber kostet, dieselben Werte wie beim Gegenangebot in block3.ereignis."""
    V = B.V; ch = B.chance_reg(neu) if B.BLOCKCHANCE else B.pregier(neu)
    if art == "platz": return B.PLATZ_W * B.tg(x, 1) * n, B.PLATZ_W * B.tg(geber, 1) * n
    if art == "rot_mp": return 20 * ch * _gw(x), 20 * ch * _gw(geber)
    rot = 20 * (1 - B.pfall(V[geber], geber)) * _gw(geber)
    if art == "spitze":
        if B.SPITZE_AEMTER: return B.spitze_w(x) * (1 - B.pfall(V[x], x)), B.spitze_w(geber) * (1 - B.pfall(V[geber], geber))
        return B.K('SPITZE', 20) * (1 - B.pfall(V[x], x)) * _gw(x), rot
    if art == "rot_spitze": return 0.4 * B.K('SPITZE', 20) * (1 - B.pfall(V[x], x)) * _gw(x), 0.4 * rot
    if art == "zusage": return 10 * ch * B.tg(x, 1), 10 * ch * B.tg(geber, 1)
    return 0.0, 0.0
ARTEN = ("platz", "spitze", "rot_mp", "rot_spitze", "zusage")

def unpassend(L):
    """462 Warum diese Parteien nie auf eine Liste gehen (block3.konflikt), für die Anzeige. None, wenn nichts dagegen spricht."""
    if not B.konflikt(L): return None
    a = next((p for p in L if p in B.ALLEIN), None)
    if a: return {"art": "allein", "a": a, "b": next(q for q in L if q != a)}
    if B.rat_konflikt(L):
        st = next((p for p in L if p in B.RAT_STRENG), None) or next((p for p in L if p in B.RAT_FUEHRUNG), None)   # 481 auch ein Rabbiner ohne Rat bindet
        return {"art": "rat", "a": st, "b": next((q for q in L if q not in B.RAT_FUEHRUNG and q not in B.RAT_STRENG), None)}
    if r := B.rand(L, False): return {"art": "rand", "achse": r[2], "a": r[0], "b": r[1]}   # 59
    P = B.POS
    for p, q in itertools.combinations(L, 2):
        for a in "WRSFN":
            if B.w(p, a) == 3 and B.w(q, a) == 3 and abs(P[p][a] - P[q][a]) > 50 and not any(abs(P[x][a] - P[p][a]) <= 50 and abs(P[x][a] - P[q][a]) <= 50 for x in L if x not in (p, q)):
                return {"art": "achse", "achse": a, "a": p, "b": q}
    return None

class Mensch:
    def __init__(self, s): self.s = s; self.stand = {}; self.zug = {}; self.kette = {}; self.weg_ = {}
    def ist(self, p): return SP.ist(p)

    # ---- Liste der letzten Wahl ----
    def alte_liste(self, x, L, key, eig, erw, fr, abgelehnt=0):
        """Plätze, die der Spieler zusätzlich verlangt, 0 nimmt an, None geht."""
        from .. import listenereignis as LE
        te = sum(eig.values()) or 1.0
        a, par = SP.frage_jetzt(x, "alte_liste", "Listen", {"liste": L, "form": "mit_fraktion" if fr else "ohne_fraktion", "bruch": LE.trennung_folgen(self.s, x, L) if fr else None, "abgelehnt": abgelehnt, "sitze_schluessel": round(erw * (key[x] if key else eig[x] / te)),
                                "sitze_umfrage": round(erw * eig[x] / te)}, ["annehmen", "ablehnen"] + ([] if abgelehnt else ["gegenangebot"]))
        return None if a == "ablehnen" else (0 if a == "annehmen" else max(1, int(par.get("plaetze", 1))))
    def plaetze_geben(self, y, x, L, n):
        return SP.frage_jetzt(y, "plaetze", "Listen", {"liste": L, "partei": x, "plaetze": n}, ["geben", "ablehnen"])[0] == "geben"

    # ---- eine Runde ----
    def _werte(self, neu, fr): return {x: B.summe(x, tuple(neu), fr, None) for x in neu if not SP.ist(x)}
    def _aussicht(self, L, M):
        """Farbe je Form für ein eigenes Angebot an die Liste M, aus den Summen ihrer Parteien ohne verdeckten Wert."""
        out = {}
        for fr, name in ((True, FORMEN[0]), (False, FORMEN[1])):
            w = self._werte(L + M, fr); out[name] = SP.farbe_summe(min(w.values()) if w else 5.0) if self._inhalte(L, M) and self._grund(L, M) else "rot"
        return out
    def _grund(self, L, M):
        """16 Wie unter Computerparteien braucht jede Computerpartei auf beiden Seiten einen eigenen Grund."""
        return all(B._au(x, tuple(L + M), L, M) for x in L + M if not SP.ist(x))
    def _beginn(self, listen):
        """Eine neue Runde beginnt. Was aus den eigenen Angeboten der letzten wurde, steht danach in stand."""
        for k, p in self.zug.items(): self.ueberboten(p, [x for x in k if not any(x in L and p in L for L in listen)], listen)   # ein anderer hat mehr geboten
        self.zug.clear(); self.kette.clear()
    def ueberboten(self, p, M, listen):
        """486 Wer den Partner bekommen hat und welche Liste daraus wurde."""
        L = next((L for L in listen if set(M) <= set(L)), list(M))
        self.weg_.setdefault(p, []).append({"partner": list(M), "von": [x for x in L if x not in M], "liste": list(L)})
    def _spieler(self, listen): return sorted((p for p in SP.alle() if any(p in L for L in listen)), key=SP.nummer)
    def runde(self, runde, listen, an_mich, hv, versucht):
        self._beginn(listen); annahme = []; vergeben = set()
        for p in self._spieler(listen):
            z = Zug(self, p, runde, listen, an_mich, hv, versucht, annahme, vergeben)
            if z.L is None: continue
            for _ in range(12):   # mehrere Schritte in einer Runde, bis er sie beendet
                daten = z.lage()
                if p in self.__dict__.setdefault("fertig_", set()) and not z.ange: break   # 18 zum Ende, nur ein Angebot hält noch an
                a, par = SP.frage_jetzt(p, "listen", "Listen", daten, ["weiter", "ende"] + (["annehmen", "gegenangebot", "ablehnen"] if z.ange else []) + (["anbieten"] if daten["moeglich"] else []))
                if a == "ende": self.fertig_.add(p); break
                if a == "weiter": break
                z.tun(a, par)
        return annahme
    ort = None   # Stadt oder Region bei einer Kommunalwahl
    def nachbessern(self, L, M, fr, n):
        """485 Bei einer Versteigerung erfährt der Spieler, dass ein anderer mehr bietet, aber nicht was, und kann nachbessern (Doc Ablauf beim
        Ereignis Listen, Zeile Spieler). Gibt zurück, was das Zugeständnis dem Partner wert ist."""
        p = next(x for x in L if SP.ist(x)); neu = tuple(L + M)
        a, par = SP.frage_jetzt(p, "liste_nachbessern", "Listen" if self.ort is None else "KommunalListen", {"partner": M, "liste": L, "form": FORMEN[0 if fr else 1], "runde": n + 1, "fuehrt": max(neu, key=lambda y: B.V[y]) == p, **self._felder()}, ["nachbessern", "lassen"])
        if a == "lassen": return 0.0
        xm = min(M, key=lambda y: B.V[y]); leiter = max(neu, key=lambda y: B.V[y]); plus = 0.0
        for art in ARTEN:
            k = int(par.get(art) or 0)
            if k <= 0 or not self.erlaubt(art): continue
            geber = leiter if art in ("spitze", "rot_mp", "rot_spitze") else p
            if geber not in L: continue
            plus += zugestaendnis(neu, xm, geber, art, fr, k)[0]; self._buchen(neu, xm, geber, art, k)
        return plus
    def erlaubt(self, art): return True
    def _felder(self): return {}
    def _sitze(self, wer, L, listen):
        """Erwartete Sitze der Parteien wer auf der Liste L."""
        st, _ = B.sitze([M for M in listen if not set(M) & set(L)] + [list(L)]); _, eig = B.listenstimmen(list(L)); t = sum(eig.values()) or 1.0
        return st.get(tuple(L), 0) * sum(eig.get(x, 0.0) for x in wer) / t
    def _inhalte(self, L, M):
        """500 und 508. Jede Computerpartei auf beiden Seiten prüft die Inhalte der anderen Seite (block3.inhalt_ok)."""
        return all(B.inhalt_ok(x, A, G) for A, G in ((L, M), (M, L)) for x in A if not SP.ist(x))
    def mitgehen(self, listen, form):
        """506. Hat sich ein Partner aus der Fraktion eines Spielers mit Dritten geeinigt, fragt ihn das Spiel, ob er mitgeht, wenn die ihn wollen."""
        from .. import listenereignis as LE
        for p in self._spieler(listen):
            eigene = next(L for L in listen if p in L)
            if len(eigene) > 1 or p in B.ALLEIN: continue
            for L in [L for L in listen if len(L) > 1 and set(L) & B.BUND.get(p, set())]:
                neu = tuple(L + [p]); fr = form.get(tuple(sorted(L)), True)
                if B.konflikt(neu) or any(B.summe(x, neu, fr, None) < 0 or not B.inhalt_ok(x, L, [p]) or not B._au(x, neu, L, [p]) for x in L if not SP.ist(x)): continue
                if any(SP.ist(x) and SP.frage_jetzt(x, "liste_erweitern", "Listen", {"liste": L, "neu": neu, "form": FORMEN[0 if fr else 1]}, ["zustimmen", "ablehnen"])[0] == "ablehnen" for x in L): continue
                if SP.frage_jetzt(p, "liste_mitgehen", "Listen", {"liste": L, "neu": neu, "form": FORMEN[0 if fr else 1], "bruch": LE.trennung_folgen(self.s, p, sorted(B.BUND.get(p, set()) | {p}))}, ["mitgehen", "bleiben"])[0] != "mitgehen": continue
                listen.remove(L); listen.remove(eigene); form.pop(tuple(sorted(L)), None); listen.append(list(neu)); form[tuple(sorted(neu))] = fr
                break
    def _uebrige(self, p, L, neu, fr):
        """Computerparteien, die schon mit dem Spieler auf einer Liste stehen, müssen auch zustimmen, andere Spieler ebenso."""
        for x in L:
            if x == p: continue
            if SP.ist(x):
                if SP.frage_jetzt(x, "liste_erweitern", "Listen", {"liste": L, "neu": neu, "form": FORMEN[0 if fr else 1]}, ["zustimmen", "ablehnen"])[0] == "ablehnen": return False
            elif B.summe(x, tuple(neu), fr, None) < 0 or not B.inhalt_ok(x, L, [y for y in neu if y not in L]): return False
        return True
    def _buchen(self, neu, x, geber, art, n=1):
        k = tuple(sorted(neu)); B.ZUGESTAENDNIS.setdefault((k, x), []).append((art, geber))
        if art == "platz": B.PLATZ_EXTRA[(k, x)] = B.PLATZ_EXTRA.get((k, x), 0) + n
    def _verlangen(self, p, neu, La, fr, w, ford):
        """Gegenangebot des Spielers. Die Bieter geben nach, solange keiner unter 0 fällt. Gibt die Form zurück oder None."""
        w = dict(w); kopf = max(La, key=lambda y: B.V[y]); leiter = max(neu, key=lambda y: B.V[y]); geb = []
        if ford.get("form") in FORMEN and (ford["form"] == FORMEN[0]) != fr:
            fr = not fr; w = self._werte(neu, fr)
        for art in ARTEN:
            n = int(ford.get(art) or 0)
            if n <= 0: continue
            geber = leiter if art in ("spitze", "rot_mp", "rot_spitze") else kopf
            if geber == p or art == "spitze" and geber not in La: continue
            _, kost = zugestaendnis(neu, p, geber, art, fr, n)
            if geber in w: w[geber] -= kost
            geb.append((art, geber, n))
        if min(w.values()) < 0: return None
        for art, geber, n in geb: self._buchen(neu, p, geber, art, n)
        return fr
    def _antwort(self, p, L, M, neu, fr, par, hv, runde):
        """Antwort der angefragten Liste, mit dem verdeckten Wert je Paar. Zugeständnisse aus dem Angebot zählen für den, der sie bekommt."""
        leiter = max(neu, key=lambda y: B.V[y]); empf = par.get("fuer") if par.get("fuer") in M else min((x for x in M), key=lambda y: B.V[y]); gibt = []
        plus = {x: 0.0 for x in M}
        for art in ARTEN:
            n = int(par.get(art) or 0)
            if n <= 0: continue
            geber = leiter if art in ("spitze", "rot_mp", "rot_spitze") else p
            if geber not in L or geber == empf: continue
            g, _ = zugestaendnis(neu, empf, geber, art, fr, n); plus[empf] += g; gibt.append((art, geber, n))
        werte = []; knapp = False; self.warum = None   # 78 wer nein sagt und warum
        for x in M:
            if SP.ist(x):
                a, _ = SP.frage_jetzt(x, "liste_angebot", "Listen", {"von": p, "liste": neu, "form": FORMEN[0 if fr else 1], "zugestaendnisse": [[a_, n_] for a_, _, n_ in gibt] if x == empf else [], "runde": runde + 1}, ["annehmen", "ablehnen"])
                if a == "ablehnen": return "abgelehnt", 0.0
                werte.append(1e5); continue
            v = B.summe(x, neu, fr, None) + plus[x] + hv(p, x); werte.append(v)
            warum = "ohne_fraktion" if B.rand(neu, fr) else "inhalt" if not B.inhalt_ok(x, M, L) else ("rivale" if v + B.rivale(x, neu) >= -15 else "wert") if v < -15 else "kein_gewinn" if not B._au(x, neu, L, M) else None
            if warum: self.warum = [x, warum]; return "abgelehnt", 0.0
            if v < _ja_grenze(x): knapp = True; self.warum = [x, "wert"]
        if knapp: return "verlangt_mehr", 0.0
        for art, geber, n in gibt: self._buchen(neu, empf, geber, art, n)
        return "angenommen", min(werte)
    def melde_weg(self, p, y):
        if y["von"]: self.s.melde(f"{y['von'][0]} überbietet {p} bei {y['partner'][0]}, Liste {'+'.join(y['liste'])}")
        else: self.s.melde(f"{y['partner'][0]} geht mit {p} doch auf keine Liste")
    def steht(self, neu):
        """Die Liste steht. Zurück kommen die weiteren Partner, die in dieser Runde schon für die größere Liste zugesagt haben."""
        k = tuple(sorted(neu)); self.zug.pop(k, None); return self.kette.pop(k, [])
    def weg(self, p, M): self.zug[tuple(sorted([p] + list(M)))] = p   # steht am Anfang der nächsten Runde als überboten da
    def fertig(self, listen, form):
        self._beginn(listen)
        for p, x in self.weg_.items():
            for y in x: self.melde_weg(p, y)
        self.weg_.clear()
        self.s.listen_verhandelt = {p: next((list(L) for L in listen if p in L), [p]) for p in SP.alle()}

class Zug:
    """Ein Spieler in einer Runde, für die Knesset und je Stadt für die Kommunalwahlen dieselben Schritte."""
    def __init__(self, m, p, runde, listen, an_mich, hv, versucht, annahme, vergeben):
        self.m, self.p, self.runde, self.listen, self.hv, self.versucht, self.annahme, self.vergeben, self.an_mich = m, p, runde, listen, hv, versucht, annahme, vergeben, an_mich
        L = next(L for L in listen if p in L); self.L = None if id(L) in vergeben else L
        self.ange = [a for a in an_mich if a[1] is L and id(a[0]) not in vergeben]
        self.gebote = 0; self.nach = None   # 17 ein eigenes Angebot je Runde, einmal nachbessern
        self.erst = None   # 462 seine neue Liste dieser Runde. Nach einer Zusage lädt er weitere Partner ein, gefragt wird dann die ganze Liste
    def frei(self): return [M for M in self.listen if not set(M) & set(self.L) and id(M) not in self.vergeben]
    def lage(self):
        m, p, L, listen = self.m, self.p, self.L, self.listen; fr = self.frei()
        nicht = [{"liste": M, **unpassend(L + M)} for M in fr if B.konflikt(L + M)]
        moegl = [{"liste": M, "farbe": m._aussicht(L, M), "bietet_mit": any(a[0] is not L and a[1] is M for a in self.an_mich)} for M in fr if not B.konflikt(L + M)]
        return {"runde": self.runde + 1, "liste": L, "angebote": [{"id": "+".join(a[0]), "liste": a[0], "form": FORMEN[0 if a[2] else 1], "spitze": max(a[0] + L, key=lambda y: B.V[y]),
                "sitze_allein": round(m._sitze(L, L, listen)), "sitze_gemeinsam": round(m._sitze(L, a[0] + L, listen))} for a in self.ange], "moeglich": [x for x in moegl if m.ort is not None or not self.gebote or "+".join(x["liste"]) == self.nach], "unpassend": nicht, "ergebnis": m.stand.pop(p, None), "ueberboten": m.weg_.pop(p, [])}
    def tun(self, a, par):
        """Ein Schritt, annehmen, ablehnen, gegenangebot oder anbieten."""
        m, p, L = self.m, self.p, self.L
        if a == "ablehnen": self.ange = [x for x in self.ange if "+".join(x[0]) != par["angebot"]]; return
        if a in ("annehmen", "gegenangebot"):
            x = next(x for x in self.ange if "+".join(x[0]) == par["angebot"]); La, _, fr, w, kopf, _v = x; neu = tuple(La + L)
            if a == "gegenangebot":
                r = m._verlangen(p, neu, La, fr, w, par.get("forderung") or {})
                if r is None: m.stand[p] = {"partner": La, "ergebnis": "abgelehnt"}; return
                fr = r
            if not m._uebrige(p, L, neu, fr): m.stand[p] = {"partner": La, "ergebnis": "eigene_liste_dagegen"}; return
            self.annahme.append((1e6 - self.runde, La, L, fr)); self.vergeben |= {id(L), id(La)}; self.erst = tuple(sorted(neu)); self.L = list(neu); self.ange = []
            if m.ort is not None: m.stand[p] = {"partner": La, "ergebnis": "angenommen"}
            return
        # eigenes Angebot, der Partner antwortet sofort
        if m.ort is None and self.gebote and par["ziel"] != self.nach: return   # 17 nur Knesset, in den Städten gilt kein Limit
        M = next(M for M in self.listen if "+".join(M) == par["ziel"]); neu = tuple(L + M); fr = par.get("form", FORMEN[0]) == FORMEN[0]
        if not m._uebrige(p, L, neu, fr): m.stand[p] = {"partner": M, "ergebnis": "eigene_liste_dagegen"}; return
        erg, wert = m._antwort(p, L, M, neu, fr, par, self.hv, self.runde)
        self.nach = par["ziel"] if erg == "verlangt_mehr" and not self.gebote else None; self.gebote += 1
        konk = [x for x in self.an_mich if x[1] is M and x[0] is not L]
        m.stand[p] = {"partner": M, "ergebnis": erg, "konkurrenz": bool(konk), "warum": m.warum}
        if erg != "angenommen": return
        self.versucht.add(tuple(sorted(neu))); self.ange = []
        if self.erst: m.kette.setdefault(self.erst, []).append((M, fr, p))
        else: self.erst = tuple(sorted(neu)); self.annahme.append((wert, L, M, fr)); self.vergeben.add(id(L)); m.zug[self.erst] = p
        self.L = list(neu)

def _p_listen(s, fr, a, par):
    d = fr["daten"]
    if a in ("annehmen", "gegenangebot", "ablehnen") and par.get("angebot") not in [x["id"] for x in d["angebote"]]: return "angebot_unbekannt"
    if a == "gegenangebot" and not any((par.get("forderung") or {}).get(k) for k in ARTEN + ("form",)): return "forderung_fehlt"
    if a == "anbieten":
        if par.get("ziel") not in ["+".join(x["liste"]) for x in d["moeglich"]]: return "ziel_unbekannt"
        if par.get("form", FORMEN[0]) not in FORMEN: return "form_ungueltig"
    try:
        if any(not 0 <= int((par.get("forderung") or par).get(k) or 0) <= 20 for k in ARTEN): return "zugestaendnis_ungueltig"
    except (TypeError, ValueError): return "zugestaendnis_ungueltig"
def _p_alte(s, fr, a, par): return "plaetze_ungueltig" if a == "gegenangebot" and not (isinstance(par.get("plaetze"), int) and 1 <= par["plaetze"] <= 20) else None
def _p_nachbessern(s, fr, a, par):
    try: return "forderung_fehlt" if a == "nachbessern" and not any(0 < int(par.get(k) or 0) <= 20 for k in ARTEN) else None
    except (TypeError, ValueError): return "zugestaendnis_ungueltig"
PRUEFER["liste_nachbessern"] = _p_nachbessern
PRUEFER.update(listen=_p_listen, alte_liste=_p_alte)

# ---- Liste vor Spielbeginn (454, Wunsch von Pascal vom 26. Dezember 2026) ----
# Der Januar 2015 liegt hinter dem Ereignis Listen, eine gegründete Partei könnte zur ersten Wahl nur allein antreten. Deshalb darf sie sich vor
# der ersten Woche einer Liste anschließen oder mit einer Partei eine neue bilden. Es gelten dieselben Summen wie beim Ereignis Listen, ohne
# verdeckten Wert und ohne Zugeständnisse. Eine Liste nimmt sie nur auf, wenn jede Partei darauf ja sagt
def _start_stand(s):
    """Block 3 auf den Start stellen, wie listenereignis.ereignis_listen vor der Verhandlung."""
    from .. import listenereignis as LE, waehler as W, politiker as PO
    V = LE.partei_anteile(s); V = {p: v for p, v in V.items() if v >= 0.3 or SP.ist(p)}
    LE.einstellen(s, V); B.CHANCE_REG.clear()
    if B.SPITZE_AEMTER: B.CHANCE_REG.update({p: PO._chance_reg(s, p) for p in V})
    B.ALT_LISTEN[:] = [list(ps) for ps in s.listen.values() if len(ps) > 1]; B.ALT_FORM.clear(); B.ALT_KEY.clear(); B.BEWEG_P.clear(); B.GRUND.clear()
    for ps in B.ALT_LISTEN:
        if all(p in W.SCHLUESSEL for p in ps): su = sum(W.SCHLUESSEL[p] for p in ps); B.ALT_KEY[tuple(sorted(ps))] = {p: W.SCHLUESSEL[p] / su for p in ps}
    return V
def _start_moeglich(s, p, V):
    m = Mensch(s); listen = [[x for x in ps if x in V] for ps in s.listen.values()]; listen = [L for L in listen if L]; L = next(L for L in listen if p in L); out = []
    for M in listen:
        if M is L or any(SP.ist(x) for x in M) or B.konflikt(L + M): continue
        will = {}
        for fr, name in ((True, FORMEN[0]), (False, FORMEN[1])):
            will[name] = min(v - _ja_grenze(x) for x, v in m._werte(L + M, fr).items()) >= 0
        if not any(will.values()): continue   # 14 nur Partner, die wirklich wollen
        out.append({"liste": M, "will": will, "sitze_allein": round(m._sitze(L, L, listen)), "sitze_gemeinsam": round(m._sitze(L, L + M, listen)), "sitze_liste": round(B.sitze([x for x in listen if x is not L and x is not M] + [L + M])[0].get(tuple(L + M), 0))})
    return sorted(out, key=lambda x: (-max(x["will"].values()), -x["sitze_gemeinsam"], x["liste"]))
def start_frage(s, p):
    """Nach der Gründung, vor der ersten Woche. Ohne Antwort tritt die Partei allein an."""
    alt = sys.argv; sys.argv = ["block3.py", "1"] + LI.REGELN
    try: mo = _start_moeglich(s, p, _start_stand(s))
    finally: sys.argv = alt
    if mo: SP.frage_spaeter(s, p, "startliste", "Listen", {"moeglich": mo}, ["allein", "antreten"], standard="allein", wochen=1, schluessel="startliste")
def _p_start(s, fr, a, par):
    if a != "antreten": return None
    x = next((x for x in fr["daten"]["moeglich"] if "+".join(x["liste"]) == par.get("ziel")), None)
    if x is None: return "ziel_unbekannt"
    return None if x["will"].get(par.get("form")) else "partner_will_nicht" if par.get("form") in FORMEN else "form_ungueltig"
PRUEFER["startliste"] = _p_start
@folge_von("startliste")
def _start_folge(s, fr, a, par):
    from .. import listenereignis as LE, waehler as W, gedaechtnis as GD
    from ..politiker import FRAKTION_DER_PARTEI as FP
    p = fr["partei"]
    if a != "antreten": return
    M = par["ziel"].split("+"); V = LE.partei_anteile(s); M = next(ps for ps in s.listen.values() if set(M) <= set(ps)); L = sorted(M + [p], key=lambda x: -V.get(x, 0)); su = sum(V.get(x, 0.0) for x in L) or 1.0; k = "+".join(sorted(L))
    from .. import modell as MM
    for m, ls in list(MM.LISTEN_MILIEU.items()):   # 460 die Liste behält ihren Kandidaten aus dem Milieu, auch unter neuem Namen
        MM.LISTEN_MILIEU[m] = ["+".join(L) if s.listen.get(n) == M else n for n in ls]
    s.listen = {n: list(ps) for n, ps in s.listen.items() if p not in ps and ps != M}; s.listen["+".join(L)] = L
    s.listen_form = dict(getattr(s, "listen_form", None) or {}, **{k: par["form"] == FORMEN[0]})
    sk = getattr(s, "listen_schluessel", None)
    if sk is None: sk = {"+".join(sorted(ps)): {x: W.SCHLUESSEL[x] / sum(W.SCHLUESSEL[y] for y in ps) for x in ps} for ps in s.listen.values() if len(ps) > 1 and all(x in W.SCHLUESSEL for x in ps)}
    s.listen_schluessel = dict(sk, **{k: {x: V.get(x, 0.0) / su for x in L}})
    for q in M:
        if FP.get(p) and FP.get(q): GD.aendern(s, FP[p], FP[q], 10); GD.aendern(s, FP[q], FP[p], 10)
    s.listen_neu = True   # 458 wie nach dem Ereignis Listen, sonst findet die Zählung keine Fraktion zu dieser Liste, und ihre Sitze fehlen bei der Bildung
    from .. import wahlkampf as WK
    if getattr(s, "wk", None): WK.listen_abgleichen(s, s.listen)   # 456 die neue Liste kann schon in der ersten Woche werben
    W.setze_listen(s.listen); s.chronik.append(((s.datum - datetime.timedelta(days=26)).isoformat(), f"{p} tritt mit {max(M, key=lambda x: V.get(x, 0))} auf einer gemeinsamen Liste an"))   # 10. Dezember 2014, wie die Liste von Awoda und Hatnua
    namen_fragen(s)

# ---- Name der gemeinsamen Liste (456, Wunsch von Pascal vom 26. Dezember 2026) ----
def namen_fragen(s):
    """Bildet ein Spieler eine neue gemeinsame Liste, nennt er sie selbst, der Name nach dem Konzept steht als Vorschlag da. Tritt er einer
    Liste bei, die schon einen Namen hat, behält sie ihn."""
    from .. import anzeige as AZ
    da = s.__dict__.setdefault("listen_benannt", {})
    for p in SP.alle():
        n, L = next(((n, L) for n, L in s.listen.items() if p in L), (p, [p])); k = "+".join(sorted(L))
        if len(L) < 2 or da.get(p) != k: SP.frage_weg(s, "listenname", partei=p)
        if len(L) < 2: da.pop(p, None); continue
        if da.get(p) == k: continue
        da[p] = k; name = AZ.liste("+".join(L))
        if "+" not in n or SP.planer(s, L) != p or name in AZ.listennamen_mit(s, p, False): continue
        SP.frage_spaeter(s, p, "listenname", "Listen", {"liste": list(L), "name": name, "bedeutung": AZ.partei_bedeutung(name)}, ["benennen"], standard="benennen", wochen=2, schluessel="listenname")
def _p_name(s, fr, a, par):
    from .. import anzeige as AZ
    from .gruendung import VERBOTEN, _BELEGT
    n = " ".join(str(par.get("name", fr["daten"]["name"]) or "").split()); p = fr["partei"]; L = fr["daten"]["liste"]
    if n == fr["daten"]["name"]: return None
    if not 2 <= len(n) <= 40 or set(n) & set(VERBOTEN): return "name_ungueltig"
    frei = {AZ.partei(x) for x in L} | AZ.listennamen_mit(s, p)
    from .. import waehler as W
    belegt = (AZ.namen_vergeben(s) | {str(x) for x in _BELEGT} | {AZ.partei(x) for x in W.PARTEIEN}) - frei
    return "name_vergeben" if n.lower() in {x.lower() for x in belegt} else None
PRUEFER["listenname"] = _p_name
@folge_von("listenname")
def _name_folge(s, fr, a, par):
    from .. import anzeige as AZ
    n = " ".join(str(par.get("name", fr["daten"]["name"]) or "").split()); L = next((L for L in s.listen.values() if fr["partei"] in L), [])
    if n != fr["daten"]["name"] and set(L) == set(fr["daten"]["liste"]): AZ.listenname_setzen(s, L, n)

def _fusion_profil(s, fr, par):
    """216 Typ, Zielmilieus und Position der neuen Partei mit den Bedingungen der Gründung. Gibt (Grund oder None, Typ, Ziele, Position)."""
    from .gruendung import TYPEN
    from ..parteien import ziele_grund, bruecke
    A = sys.modules["abgeleitet"]
    da = fr["daten"]
    if "typ" not in da: return None, None, None, None   # Frage aus einem älteren Spielstand
    typ = par.get("typ") or da["typ"]; ziele = list(par.get("ziele") or da["gewaehlt"]); pos = {}
    if typ != da["typ"] and typ not in TYPEN: return "typ_ungueltig", None, None, None
    if any(m not in da["ziele"] and m != da["chef_milieu"] for m in ziele) or len(set(ziele)) != len(ziele): return "ziele_ungueltig", None, None, None
    if par.get("haupt") and par["haupt"] not in ziele: return "haupt_ungueltig", None, None, None
    if typ != da["typ"] or set(ziele) != set(da["gewaehlt"]):
        if not 1 <= len(ziele) <= TYPEN.get(typ, 4): return "ziele_anzahl", None, None, None
        g = ziele_grund("Personen", ziele, None, da["chef_milieu"]) if typ == "Personen" else bruecke(ziele, lambda a, b: A.REL[a].get(b, 0)) if typ == "Brücke" else None
        if g: return g, None, None, None
    for a, (lo, hi) in da["spannen"].items():
        try: x = float((par.get("position") or {}).get(a, da["position"][a]))
        except (TypeError, ValueError): return "position_ungueltig", None, None, None
        pos[a] = max(lo, min(hi, x))
    return None, typ, ziele, pos

def _p_fusion(s, fr, a, par):
    from .. import anzeige as AZ, waehler as W
    from .gruendung import VERBOTEN, _BELEGT
    n = " ".join(str(par.get("name", fr["daten"]["name"]) or "").split())
    g = _fusion_profil(s, fr, par)[0]
    if g: return g
    if n == fr["daten"]["name"]: return None
    if not 2 <= len(n) <= 40 or set(n) & set(VERBOTEN): return "name_ungueltig"
    eigene = {AZ.partei(x) for x in (fr.get("intern") or {}).get("parteien", ())} | {v[1] for x in (fr.get("intern") or {}).get("parteien", ()) for v in AZ.namen_merken(s)["parteien"].get(x, ())} | {AZ.PARTEIEN[x]["name"] for x in (fr.get("intern") or {}).get("parteien", ()) if x in AZ.PARTEIEN}   # 132 die Namen der beiden sind erlaubt
    belegt = AZ.namen_vergeben(s) | {str(x) for x in _BELEGT} | {AZ.partei(x) for x in W.PARTEIEN}
    return "name_vergeben" if n.lower() in {x.lower() for x in belegt} - {x.lower() for x in eigene} else None
PRUEFER["fusionsname"] = _p_fusion
@folge_von("fusionsname")
def _fusion_folge(s, fr, a, par):
    n = " ".join(str(par.get("name", fr["daten"]["name"]) or "").split())
    from .. import anzeige as AZ, waehler as W
    import kern.modell as MM
    A = sys.modules["abgeleitet"]; p = fr["partei"]; _, typ, ziele, pos = _fusion_profil(s, fr, par)
    if typ:
        if typ != A.TYP.get(p): A.TYP[p] = typ; (MM.KLIENTEL.add if typ == "Klientel" else MM.KLIENTEL.discard)(p)
        MM.ZIELMILIEUS[p] = list(ziele); A.D["ZIEL"][p] = list(ziele)
        if par.get("haupt"): MM.HAUPTZIEL[p] = par["haupt"]
        for x, y in pos.items():
            if round(A.POS[p][x]) != round(y): W.M.D["positionen"][p][x] = y; A.POS[p][x] = y
        if getattr(s, "listen", None): W.setze_listen(s.listen)
    st = AZ.namen_merken(s); marke = f"Fusion {n}"
    st["parteien"].setdefault(p, [["", AZ.PARTEIEN[p]["name"] if p in AZ.PARTEIEN else p, None]]).append([s.datum.isoformat(), n, marke])
    if n not in st["vergeben"]: st["vergeben"].append(n)
    s.anzeigename = dict(getattr(s, "anzeigename", None) or {}, **{p: n}); s.melde(f"Die fusionierte Partei heißt nun {n}")

# ---- Stimmteilung ----
def stimmteilung(s, B_, listen, namen):
    """Erst wählen die Spieler, dann verteilen sich die übrigen wie immer. Ein Computer nimmt an, wenn beide Seiten einander mögen und er kein
    Abkommen hat, das ihm lieber ist (Doc Wie der Computer plant, Stimmteilungsabkommen)."""
    V = B.V; nm = {tuple(ps): n for n, ps in namen.items()}
    def bwl(X, Y): return sum(V[a] * V[b] * B.BW[(a, b)] for a in X for b in Y) / (sum(V[a] for a in X) * sum(V[b] for b in Y))
    def alle(X, Y): return all(sum(V[b] * B.BW[(a, b)] for b in Y) / sum(V[b] for b in Y) > 0 for a in X if not SP.ist(a))
    fest = []; belegt = set()
    for p in sorted(SP.alle(), key=SP.nummer):
        L = next((ps for ps in listen if p in ps), None)
        if L is None or tuple(L) in belegt or p != max((x for x in L if SP.ist(x)), key=lambda x: V[x]): continue
        rest = [ps for ps in listen if not any(SP.ist(x) for x in ps) and tuple(ps) not in belegt]
        paar = {}
        for X, Y in B.stimmteilung(rest): paar[X] = Y; paar[Y] = X
        opt = []; farben = {}; gruende = {}
        for M in listen:
            k = tuple(M)
            if M is L or k in belegt: continue
            if any(SP.ist(x) for x in M): farben[nm[k]] = "gelb"; gruende[nm[k]] = "entscheidet_selbst"
            else:
                v = bwl(M, L)
                # 228 eine unsichere Hürde ist kein Nein mehr. Wer schon einen sichereren Partner hat, bleibt bei ihm
                ich_eher = B.pfall(B.listenstimmen(L)[0]) < 0.5; par_eher = k in paar and B.pfall(B.listenstimmen(list(paar[k]))[0]) < 0.5
                gebunden = k in paar and (min(bwl(M, paar[k]), bwl(paar[k], M)) >= v and par_eher >= ich_eher or par_eher and not ich_eher)
                farben[nm[k]] = "gruen" if v > 0 and alle(M, L) and not gebunden else ("orange" if gebunden and v > 0 else "rot")
                gruende[nm[k]] = "sagt_ja" if farben[nm[k]] == "gruen" else "huerde_unsicher" if gebunden and par_eher and not ich_eher else "anderes_abkommen" if gebunden and v > 0 else "beziehung"   # 85
            opt.append(M)
        absage = None
        while True:   # 85 nach einem Nein folgt sofort das nächste Angebot an jemand anderen
            a, par = SP.frage_jetzt(p, "stimmteilung", "Stimmteilung", {"liste": nm[tuple(L)], "partner": [{"liste": n, "farbe": f, "grund": gruende[n]} for n, f in farben.items()], "absage": absage}, ["abschliessen", "keins"])
            if a == "keins": belegt.add(tuple(L)); break
            M = next(M for M in opt if nm[tuple(M)] == par["liste"]); ja = farben[par["liste"]] == "gruen"
            ms = [x for x in M if SP.ist(x)]
            if ms: ja = SP.frage_jetzt(max(ms, key=lambda x: V[x]), "stimmteilung_angebot", "Stimmteilung", {"von": nm[tuple(L)]}, ["annehmen", "ablehnen"])[0] == "annehmen"
            if ja:
                fest.append((tuple(L), tuple(M))); belegt.add(tuple(L)); belegt.add(tuple(M))
                s.melde(f"Stimmteilungsabkommen: {nm[tuple(L)]} und {nm[tuple(M)]}"); break
            s.melde(f"{nm[tuple(M)]} lehnt ein Stimmteilungsabkommen mit {nm[tuple(L)]} ab")
            absage = par["liste"]; farben[absage] = "rot"; gruende[absage] = "abgelehnt"
    return fest + B.stimmteilung([ps for ps in listen if tuple(ps) not in belegt])
def _p_stimm(s, fr, a, par):
    if a == "abschliessen" and next((x["farbe"] for x in fr["daten"]["partner"] if x["liste"] == par.get("liste")), None) in (None, "rot", "orange"): return "partner_will_nicht"
PRUEFER["stimmteilung"] = _p_stimm
