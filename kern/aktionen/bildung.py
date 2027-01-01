"""Regierungsbildung aus der Sicht der Spieler (Doc Ablauf der Regierungsbildung, Angebote und Antworten, Pokern). Die Rechnung liegt in
kern/vt/vtest.py (formation, formation_tol), dort sitzen Haken, die hier fragen. Rechnen für den Spieler entfällt, für die Computerparteien
gelten Summe, verdeckter Wert, Gegenangebot und Pokern unverändert."""
import sys
from .. import spieler as SP
from .. import regierung as RG
from ..regierung import _V as V
from . import folge_von, PRUEFER
A = sys.modules["abgeleitet"]

def _schl(c): return "+".join(c)

class Mensch:
    """Antworten der Spieler während einer Regierungsbildung. Eine Antwort gilt für alle Versuche dieser Bildung weiter, auch wenn sie neu
    ansetzt (etwa weil ein Partner lieber Neuwahlen will). Neu gefragt wird höchstens einmal je Woche und nur, wenn eine Koalition neu
    möglich wird, zu der er noch nicht ja gesagt hat (479)."""
    DAUER = 84   # Tage, danach ist es eine neue Bildung (drei Phasen zu 4 Wochen)
    def __init__(self, s):
        self.s = s
        m = getattr(s, "bildung_antworten", None); w = getattr(s, "wahlen_gezaehlt", 0)
        if not m or m["wahl"] != w or (s.datum - m["tag"]).days > self.DAUER or V.NUR[0]:
            m = s.bildung_antworten = {"tag": s.datum, "wahl": w, "marken": {}, "gesehen": {}, "empfehlung": {}, "forderung": {}}
        self.m = m
    def _lage(self, c, marks): return tuple(sorted((k, bool(x[0])) for k, x in marks[c].items() if not SP.in_fraktion(k.lstrip("~"))))
    def _neu(self, p, c, marks): return (p, c) not in self.m["marken"] or self.m["gesehen"].get((p, c)) != self._lage(c, marks)
    def ist(self, p): return SP.ist(p)
    def fuehrt(self, f): return SP.fuehrt(f)
    def beteiligt(self, f): return bool(SP.in_fraktion(f))

    # ---- Sondierung ----
    def _offen(self, p, marks):
        """Optionen, in denen die Partei vorkommt und nicht selbst verhandelt."""
        return [c for c in marks if c[0] != SP.fraktion(p) and V.NUR[0] in (None, c[0]) and any(x.lstrip("~") == SP.fraktion(p) for x in c)]
    def _fraktionsmeinung(self, f, c, halter=None, gesetz=None):
        """3, 4 Was die Computerparteien in der eigenen Fraktion zu dieser Koalition sagen, mit Grund."""
        P, T = V.teile(c); h = halter or V.standardangebot(c[0], P, mit_gesetz=False)["halter"]; out = {}
        for p in SP.mitglieder(f):
            if SP.ist(p) or p not in V.D["CHEFS"] or p == V.HAUPT.get(f): continue
            with V.als_mitglied(f, p):
                x = V.summe(f, c[0], P + (f,), h, gesetz, tol=(f,), tolq=[t for t in T if t != f])[0] if f in T else V.summe(f, c[0], P, h, gesetz, tolq=T)[0]
                ja = x >= V.GRENZE[V.D["CHEFS"][p]["anteil"]]
                out[p] = {"ja": bool(ja), "grund": None if ja else V.nein_grund("~" + f if f in T else f, c[0], c, h, gesetz)}
        return out
    def _fragen(self, p, marks, cs, anlass):
        f = SP.fraktion(p); alt = self.m["marken"]
        opt = [{"id": _schl(c), "kopf": c[0], "partner": [x for x in c[1:] if not x.startswith("~")], "tolerierer": [x[1:] for x in c if x.startswith("~")],
                "sitze": sum(V.SITZE.get(x, 0) for x in c if not x.startswith("~")), "rolle": "tolerieren" if "~" + f in c else "partner",
                "marke": alt.get((p, c), marks[c]["~" + f if "~" + f in c else f][0]), "andere": {k: bool(x[0]) for k, x in marks[c].items() if k.lstrip("~") != f}, "fraktion": self._fraktionsmeinung(f, c)} for c in cs]
        _, par = SP.frage_jetzt(p, "sondierung", "Regierungsbildung", {"optionen": opt, "anlass": "misstrauen" if V.NUR[0] else anlass, "vorfall": self._vorfall()}, ["festlegen"])
        neu = par.get("marken") or {}
        for o, c in zip(opt, cs): alt[(p, c)] = bool(neu.get(o["id"], o["marke"])); self.m.get("abgeleitet", set()).discard((p, c)); self.m["gesehen"][(p, c)] = self._lage(c, marks)
    def _vorfall(self):
        """171 warum gerade jetzt sondiert wird"""
        x = getattr(self.s, "regierung_vorfall", None)
        if V.NUR[0]: return dict(x, kopf=V.NUR[0]) if x and (self.s.datum - x["tag"]).days <= 60 else {"art": "mehrheit", "kopf": V.NUR[0]}
        W = V.WOCHEN[0]; return {"art": "wahl", "tag": W["tag"] if W else self.s.datum}
    def _eigene(self, p, marks):
        """511 Führt die eigene Fraktion die Verhandlung, sieht der Spieler vorher seine Sondierung mit dem Grund für jedes Nein."""
        f = SP.fraktion(p)
        if f not in V.KANDIDAT or V.NUR[0] or p in self.m.setdefault("eigene", []): return
        cs = [c for c in marks if c[0] == f]
        if not cs: return
        opt = []
        for c in cs:
            nein = {k: V.nein_grund(k, f, c) for k, x in marks[c].items() if k != f and not x[0] and not SP.in_fraktion(k.lstrip("~"))}
            opt.append({"id": _schl(c), "kopf": f, "partner": [x for x in c[1:] if not x.startswith("~")], "tolerierer": [x[1:] for x in c if x.startswith("~")],
                        "sitze": sum(V.SITZE.get(x, 0) for x in c if not x.startswith("~")), "rolle": "verhandelt", "marke": True,
                        "andere": {k: bool(x[0]) for k, x in marks[c].items() if k != f}, "gruende": nein, "fraktion": self._fraktionsmeinung(f, c)})
        SP.frage_jetzt(p, "sondierung", "Regierungsbildung", {"optionen": opt, "anlass": "eigene"}, ["festlegen"])
        self.m["eigene"].append(p)
    def marken(self, marks, umstellen=None):
        for p in sorted(SP.alle(), key=SP.nummer):
            f = SP.fraktion(p)
            if not V.SITZE.get(f): continue
            if SP.fuehrt(f) == p: self._eigene(p, marks)
            cs = self._offen(p, marks); neu = [c for c in cs if self._neu(p, c, marks)]
            if neu and self._darf(p, neu, marks): self._fragen(p, marks, self._lohnt(p, neu, marks), "sondierung")
            self._ableiten(p, cs, marks)
        self._setzen(marks)
    # 479 Je Woche höchstens eine Sondierung. Nach der ersten kommt eine weitere nur, wenn eine Koalition neu möglich ist, zu der der Spieler
    # noch nicht ja gesagt hat. Alles Übrige folgt aus seinen Antworten, verbindlich ist erst das Angebot
    def _offen_ja(self, p, c, marks):
        f = SP.fraktion(p); return all(bool(x[0]) for k, x in marks[c].items() if k.lstrip("~") != f)
    def _erste(self, p): return not any(q == p for q, _ in self.m["marken"])
    def _lohnt(self, p, cs, marks):
        return cs if self._erste(p) else [c for c in cs if self._offen_ja(p, c, marks) and not self.m["marken"].get((p, c), self._folgt(p, c))]
    def _darf(self, p, cs, marks):
        heute = self.s.datum.isoformat(); g = self.m.setdefault("gefragt_am", {})
        if g.get(p) == heute or not self._lohnt(p, cs, marks): return False
        g[p] = heute; return True
    def _folgt(self, p, c):
        """Ja, wenn er mit jeder Partei dieser Koalition schon in einer anderen regieren wollte."""
        f = SP.fraktion(p); gut = {x.lstrip("~") for (q, d), ja in self.m["marken"].items() if q == p and ja and (p, d) not in self.m.get("abgeleitet", ()) for x in d}
        return all(x.lstrip("~") in gut for x in c if x.lstrip("~") != f)
    def _ableiten(self, p, cs, marks):
        if self._erste(p): return
        ab = self.m.setdefault("abgeleitet", set()); neu = {c: self._folgt(p, c) for c in cs if (p, c) not in self.m["marken"]}
        for c, ja in neu.items(): self.m["marken"][(p, c)] = ja; self.m["gesehen"][(p, c)] = self._lage(c, marks); ab.add((p, c))
    def _setzen(self, marks):
        for c, m in marks.items():
            for k in list(m):
                f = k.lstrip("~"); ms = SP.in_fraktion(f)
                if not ms: continue
                if f == c[0] and SP.fuehrt(f): m[k] = (True, m[k][1]); continue   # als Verhandler wählt er selbst
                ja = all(self.m["marken"].get((p, c), False) for p in ms if f != c[0])
                if ja and len(ms) < len(SP.mitglieder(f)): ja = self._uebrige(f, k, c)
                m[k] = (ja, m[k][1])
    def _uebrige(self, f, k, c):
        """In einer gemeinsamen Fraktion rechnen die übrigen Mitglieder für sich."""
        if V.MEMO[0] is None: return self._uebrige_roh(f, k, c)
        return V._gemerkt(5, (f, k, c, tuple(V.SITZE.values()), V.SOND[0], V.LETZTER[0], V.NEIN_PREIS[0], tuple(V.KANDIDAT)), lambda: self._uebrige_roh(f, k, c))   # 287
    def _uebrige_roh(self, f, k, c):
        P, T = V.teile(c); h = V.standardangebot(c[0], P, mit_gesetz=False)["halter"]
        for p in SP.mitglieder(f):
            if SP.ist(p) or p not in V.D["CHEFS"]: continue
            with V.als_mitglied(f, p):
                x = V.summe(f, c[0], P + (f,), h, None, tol=(f,), tolq=[t for t in T if t != f])[0] if k.startswith("~") else V.summe(f, c[0], P, h, None, tolq=T)[0]
            if x < V.GRENZE[V.D["CHEFS"][p]["anteil"]]: return False
        return True
    def vor_versuch(self, nr, kopf, marks, gescheitert):
        """Vor einem weiteren Versuch darf der Spieler umstellen, wenn sich an den Optionen dieses Verhandlers mit ihm etwas geändert hat."""
        if nr > 1:
            for p in sorted(SP.alle(), key=SP.nummer):
                if not V.SITZE.get(SP.fraktion(p)): continue
                cs = [c for c in self._offen(p, marks) if c[0] == kopf and c not in gescheitert]
                neu = [c for c in cs if self._neu(p, c, marks)]
                if neu and self._darf(p, neu, marks): self._fragen(p, marks, self._lohnt(p, neu, marks), "versuch")
                self._ableiten(p, cs, marks)
        self._setzen(marks)

    # ---- Empfehlung ----
    def empfehlung(self, p, plan):
        if V.NUR[0]: return None   # beim Misstrauensvotum empfiehlt niemand
        e = self.m["empfehlung"]
        if p not in e and V.WOCHEN[0] and V.WOCHEN[0]["auftrag"] is not None: return None   # 186 der Auftrag ist vergeben, dafür ist es zu spät
        if p not in e:
            a, _ = SP.frage_jetzt(p, "empfehlung", "Regierungsbildung", {"kandidaten": list(V.KANDIDAT), "erste_wahl": {k: list(c) for k, c in plan.items()}},
                                  list(V.KANDIDAT) + (["selbst"] if SP.fuehrt(SP.fraktion(p)) else []) + ["niemand"])
            e[p] = a
        return e[p] if e[p] in V.KANDIDAT else None
    def empfehlungen(self, empf, plan):
        for f in V.F:
            p = SP.fuehrt(f)
            if p and V.SITZE.get(f) and f not in V.KANDIDAT: empf[f] = self.empfehlung(p, plan)
    def selbst(self, f): return self.m["empfehlung"].get(SP.fuehrt(f)) == "selbst"

    # ---- Partner und Tolerierer ----
    def antwort(self, f, kopf, P, T, halter, gesetz, anzahl, runde, nr):
        aus = "ja"; vor = self.m.setdefault("bescheid", {}); self.dagegen = getattr(self, "dagegen", {}); self.dagegen[f] = []
        if runde == 0:
            vor.pop(f, None); vor.pop("?" + f, None); letzte = V.VERSUCHE[-1] if V.VERSUCHE else None
            if letzte and f in letzte[1] and letzte[2] != "ok": vor[f] = "geplatzt"; vor["_" + f] = sorted(q for q, a_ in letzte[3].items() if a_ == "nein" and q != f)
        if not SP.fuehrt(f):   # das größere Mitglied der Fraktion ist ein Computer, es rechnet, der Spieler kann ablehnen
            x = V.summe(f, kopf, P, halter, gesetz, tolq=T)[0]; aus = "ja" if x >= 0 else ("gegen" if x >= -15 else "nein")
            if aus == "nein": return aus
        for p in SP.in_fraktion(f):
            a, par = SP.frage_jetzt(p, "angebot", "Koalition", {"kopf": kopf, "koalition": P, "tolerierer": T, "ressorts": [r for r, h in halter.items() if h == f], "gesetz": gesetz,
                                    "rotation": halter.get("_rot"), "ohne_gb": V.ohne_gb(kopf, P, halter), "verteilung": {r: h for r, h in halter.items() if not r.startswith("_")}, "runde": runde + 1, "versuch": nr,
                                    "aerger": aerger_farbe(f, P, T), "bruch": p != V.HAUPT.get(f), "bescheid": vor.get(f), "warum": vor.get("?" + f), "schuld": vor.get("_" + f) or [] if vor.get(f) == "geplatzt" else [], "gesperrt": gesperrt(kopf, f), "fraktion": self._fraktionsmeinung(f, tuple(P) + tuple("~" + t for t in T), halter, gesetz)}, ["annehmen", "ablehnen"] + (["gegenangebot"] if runde < 2 else []))
            if a == "ablehnen" and p != V.HAUPT.get(f): self.dagegen[f].append(p); continue   # 49 er bricht aus der Fraktion, die anderen bleiben
            if a == "ablehnen": return "nein"
            if a == "gegenangebot": aus = "gegen"; self.m["forderung"][f] = dict(par)
        return aus
    def tolerieren(self, t, kopf, P, T, gesetz, runde, nr):
        aus = "ja"
        for p in SP.in_fraktion(t):
            if runde == 0: self.__dict__.setdefault("tol_ford", {}).pop(t, None)
            merk = self.__dict__.setdefault("tol_merk", {}); k = (p, kopf, nr)   # 62 je Kandidat und Versuch nur eine Frage
            a = merk.get(k)
            if a is None:
                a, par_ = SP.frage_jetzt(p, "tolerieren", "Koalition", {"kopf": kopf, "koalition": P, "tolerierer": T, "gesetz": gesetz, "runde": runde + 1, "versuch": nr}, ["ja", "enthaltung", "nein"] + (["gegenangebot"] if runde < 2 and (gesetz or (None,))[0] != t else [])); merk[k] = a
                if a == "gegenangebot": self.__dict__.setdefault("tol_ford", {})[t] = par_["gesetz"]; merk.pop(k)
            if a == "gegenangebot": return "gegen"
            aus = {"ja": aus, "enthaltung": "ent" if aus == "ja" else aus, "nein": "nein"}[a]
        return aus
    def forderung(self, f, kopf, P, T, benannt, anzahl, gesetz, halter):
        """Gegenangebot eines Spielers an einen Computer. Er gibt nach, solange ihm diese Koalition mehr wert ist als
        die beste ohne diesen Spieler, beides mal der Chance, dass die übrigen mitmachen (450, Doc Pokern, Entscheidung des Computers). Hat der
        Spieler nichts verlangt (gemeinsame Fraktion), fordert der Computer an ihrer Spitze."""
        par = self.m["forderung"].pop(f, None)
        if par is None: return V.zugestehen(kopf, P, f, benannt, anzahl, gesetz, halter)
        z = fordern(kopf, P, f, par, benannt, anzahl, gesetz); warum = None if z is not None else "vergeben"
        wert = lambda h, g: float(V.summe(kopf, kopf, P, h, g, tolq=T)[0])
        if z is not None and wert(z[3], z[2]) < 0: z = None; warum = "zu_teuer"
        if z is not None and not V.kopf_genug(kopf, P, z[3]) and V.kopf_genug(kopf, P, halter): z = None; warum = "zu_teuer"   # 129
        if z is not None and wert(z[3], z[2]) * chance(kopf, P, T, z[3], z[2], f) < ohne_ihn(kopf, f): z = None; warum = "ohne_dich"
        if z is not None and V.s_partner(f, kopf, P, T, halter, gesetz) >= (5 if V.CH[f]["typ"] == "Strippenzieher" else 0):   # er hätte auch so ja gesagt, also gepokert (Doc Pokern, Zeile Groll)
            V.POKER_FORMATION.append((kopf, f, tuple(sorted({h for r, h in halter.items() if not r.startswith("_") and h not in (None, kopf, f) and z[3].get(r) == f}))))
        self.m.setdefault("bescheid", {})[f] = "ja" if z else "nein"; self.m["bescheid"]["?" + f] = warum   # 450 steht beim nächsten Angebot dabei
        return z

    # ---- Verhandler ----
    def verhandeln(self, kopf, nr, v, n, marks, opts, hv):
        with V.teilung() as teile_: return V.ganz(self._verhandeln(kopf, nr, v, n, marks, opts, hv, teile_))
    def _tol_gesetz(self, kopf, P, T, t, benannt, anzahl, gesetz, halter, hv):
        """195 Ein Tolerierer, der sonst nicht ja sagt, verlangt das Koalitionsgesetz, wenn er damit ja sagt."""
        if self.beteiligt(t):
            g = self.__dict__.get("tol_ford", {}).pop(t, None); return (benannt, anzahl, (t, g), halter) if g else None
        for g in V.PRIO.get(t) or []:
            if (t, g) != gesetz and V.s_tol(t, kopf, P, T, halter, (t, g)) + hv(t) >= 0: return benannt, anzahl, (t, g), halter
        return None
    def _zusammen(self, kopf, P, T, ford, benannt, anzahl, gesetz, halter, hv, antw):
        """187 Alle Forderungen zugleich. Liefert, welche sich mit den früheren nicht vertragen und wer danach nein sagt."""
        alt = (benannt, anzahl, gesetz, halter); jetzt = alt; nicht = []; ist = []
        for f, z in ford.items():
            n_ = _dazu(kopf, P, f, z, alt, *jetzt) if f not in T else ((jetzt[0], jetzt[1], z[2], jetzt[3]) if jetzt[2] == gesetz else None)
            if n_: jetzt = n_; ist.append(f)
            elif z: nicht.append(f)
        nein = [f for f in P[1:] if f not in ist and antw.get(f) == "ja" and not self.beteiligt(f) and V.s_partner(f, kopf, P, T, jetzt[3], jetzt[2]) + hv(f) < 0]
        return {"nicht": nicht, "danach_nein": nein}
    def _verhandeln(self, kopf, nr, v, n, marks, opts, hv, teile_):
        voll = {V.erweitern(c, teile_): c for c in opts}; opts = list(voll)   # jede Partei für sich, die Auswahl bleibt je Fraktion
        """Ein Versuch des Spielers als Verhandler. Er wählt eine übrige Option, baut die Angebote und bessert höchstens zweimal nach."""
        p = SP.fuehrt(kopf); liste = []; self.zuletzt = (None, None)   # 461 Koalition und Antworten dieses Versuchs, für die Nachrichten
        def eintrag(c):
            P, T = V.teile(c); a = V.standardangebot(kopf, P, mit_gesetz=not T); ch = 1.0; mein = {}
            if T: a["gesetz"] = V.gesetz_min(kopf, P, T, a["halter"])
            for f in P[1:] + T:
                if self.beteiligt(f): continue
                x = V.s_tol(f, kopf, P, T, a["halter"], a["gesetz"]) if f in T else V.s_partner(f, kopf, P, T, a["halter"], a["gesetz"])
                ch *= 1 - V.dreieck_cdf(-15 - x); mein[f] = {"ja": bool(x >= -15), "grund": None if x >= -15 else V.nein_grund("~" + f if f in T else f, kopf, c, a["halter"], a["gesetz"])}
            return ({"id": _schl(c), "meinung": mein, "partner": list(P[1:]), "tolerierer": list(T), "sitze": sum(V.SITZE[x] for x in P), "farbe": SP.farbe_chance(ch),
                          "vorschlag": _aussen(a["anzahl"], a["benannt"], a["gesetz"], kopf)})
        liste = [eintrag(c) for c in sorted(opts, key=lambda c: (-sum(V.SITZE.get(x.lstrip("~"), 0) for x in c), c))]
        eigene_f = {kopf} | {m["fp"] for m in teile_ if m["f"] == kopf}   # die eigene Fraktion ist immer dabei
        wahlbar = [f for f in sorted(V.F, key=lambda f: -V.SITZE.get(f, 0)) if V.SITZE.get(f) and f not in eigene_f and f in V.HAUPT]
        fuer_mich = [f for f, k in (V.WER[0] or {}).items() if k == kopf and f != kopf]
        w = V.WUNSCH[0]   # Misstrauensvotum, Partner und Angebot stehen schon fest
        if w: a, par = "versuchen", {"koalition": next((_schl(c) for c in opts if set(c[1:]) == set(w["partner"])), None), "angebot": w["angebot"]}
        else:
            for _ in range(40):
                a, par = SP.frage_jetzt(p, "verhandeln", "Verhandler", {"versuch": v, "von": n, "optionen": liste, "ressorts": A.RESSORTS, "waehlbar": wahlbar, "sitze_je": {f: V.SITZE.get(f, 0) for f in wahlbar + sorted(eigene_f)}, "eigene": sorted(eigene_f - {kopf}), "empfohlen": fuer_mich}, ["versuchen", "zusammenstellen", "verzichten"])
                if a != "zusammenstellen": break
                neu_ = (kopf,) + tuple(sorted(eigene_f - {kopf})) + tuple(f for f in wahlbar if f in par["partner"])   # 77 der Spieler wählt seine Partner selbst
                if set(neu_) not in [set(c_) for c_ in opts]: voll[neu_] = tuple(x for x in neu_ if x not in {m["fp"] for m in teile_}); opts.append(neu_)
                neu_ = next(c_ for c_ in opts if set(c_) == set(neu_)); liste = [dict(eintrag(neu_), selbst=True)] + [o for o in liste if o["id"] != _schl(neu_)]
        if a == "verzichten": return None
        c = next((c for c in opts if _schl(c) == par["koalition"]), None)
        if c is None: return None
        P, T = V.teile(c); V.set_reich(P)
        benannt, anzahl, gesetz = angebot_lesen(kopf, P, T, par.get("angebot"))
        gepokert = set(); erfuellt = set(); lieber_neuwahl = set(); tol_ford = {}; antw = {}; gefragt = set(); bez = []   # 472 kleinere Mitglieder gemeinsamer Fraktionen, jedes nennt seinen Preis einmal
        for runde in range(3):
            halter = V.verteilen(kopf, P[1:], anzahl, benannt); antw = {}; pokert = set()
            if runde == 0 and V.HAELT[0]: lieber_neuwahl = {f for f in V.HAELT[0](kopf, P, T, halter) if not self.beteiligt(f)}   # 191 sagt es gleich und nicht erst nach allen Zugeständnissen
            for f in P[1:]:
                if self.beteiligt(f): antw[f] = self.antwort(f, kopf, P, T, halter, gesetz, anzahl, runde, nr); continue
                x = V.s_partner(f, kopf, P, T, halter, gesetz) + hv(f); ja = 5 if V.CH[f]["typ"] == "Strippenzieher" else 0
                antw[f] = "ja" if x >= ja or f in erfuellt and x >= -15 else ("gegen" if x >= -15 else "nein")
                if f in lieber_neuwahl: antw[f] = "nein"; continue
                if f in gepokert and antw[f] == "gegen": antw[f] = "nein"   # seine Drohung war echt
                if V.POKER and runde == 0 and antw[f] == "ja" and f not in erfuellt and V.TYPGEW[V.CH[f]["typ"]][1] >= 1.5 and sum(V.SITZE[x] for x in P + T) - V.SITZE[f] < 61: antw[f] = "gegen"; pokert.add(f)
            for t in T:
                if self.beteiligt(t): antw["~" + t] = self.tolerieren(t, kopf, P, T, gesetz, runde, nr); continue
                x = V.s_tol(t, kopf, P, T, halter, gesetz) + hv(t); antw["~" + t] = "nein" if t in lieber_neuwahl else "ja" if x >= 0 else ("ent" if x >= -15 else "nein")
            tol_ford = {} if runde == 2 else {t: z for t in T if antw["~" + t] != "ja" and t not in lieber_neuwahl for z in [self._tol_gesetz(kopf, P, T, t, benannt, anzahl, gesetz, halter, hv)] if z}   # 195
            ja_s = sum(V.SITZE[x] for x in P) + sum(V.SITZE[t] for t in T if antw["~" + t] == "ja")
            nein_s = 120 - sum(V.SITZE[x] for x in P) - sum(V.SITZE[t] for t in T if antw["~" + t] != "nein")
            P, halter, los = V.abspringer(kopf, P, antw, teile_, halter)
            if los:
                antw = {f: a for f, a in antw.items() if f not in los}; ja_s = sum(V.SITZE[x] for x in P) + sum(V.SITZE[t] for t in T if antw["~" + t] == "ja")
                voll[tuple(x for x in c if x not in los)] = voll[c]; c = tuple(x for x in c if x not in los)
            weg = []
            if all(antw[f] == "ja" for f in P[1:]) and ja_s > nein_s:   # 472 die übrigen Parteien gemeinsamer Fraktionen
                bleibt = lambda ha, ge: all(self.beteiligt(f_) or V.s_partner(f_, kopf, P, T, ha, ge) + hv(f_) >= (5 if V.CH[f_]["typ"] == "Strippenzieher" else 0) for f_ in P[1:])
                for f_, q_ in [(f_, q_) for f_ in P[1:] if V.MITGLIED_PREIS for q_ in V._mitglieder(f_)]:
                    if q_ in gefragt or V._mitglied_wert(f_, q_, kopf, P, T, halter, gesetz) >= -15: continue
                    z_ = V.mitglied_preis(kopf, P, T, f_, q_, benannt, anzahl, gesetz, halter, bleibt); n_ = V.mitglied_sitze(q_)
                    if not z_: continue
                    gefragt.add(q_)
                    a, _ = SP.frage_jetzt(p, "mitglied_preis", "Verhandler", {"partei_m": q_, "fraktion_m": f_, "koalition": P, "forderung": _unterschied(f_, z_[0], benannt, anzahl, gesetz, halter), "reicht_ohne": sum(V.SITZE[x] for x in P) - n_ >= 61 and not T, "sitze": n_}, ["zahlen", "ablehnen"])
                    if a == "zahlen": benannt, anzahl, gesetz, halter = z_[0]; bez.append((f_, q_, z_[1]))
                _, _, weg, dagegen = V.mitglieder_klaeren(kopf, P, T, benannt, anzahl, gesetz, halter, bleibt, zahlt=False)
                if dagegen: antw[dagegen[0]] = "nein"; V.GEGANGEN[0] = {dagegen[1]}
            if all(antw[f] == "ja" for f in P[1:]) and ja_s > nein_s:
                V.VERSUCHE.append((kopf, voll[c], "ok", dict(antw)))
                return {"kopf": kopf, "combo": c, "halter": {r: x for r, x in halter.items() if not r.startswith("_")}, "gesetz": gesetz, "rot": halter.get("_rot"), "og": [V.HAUPT.get(x_, x_) for x_ in V.ohne_gb(kopf, P, halter)],
                        "poker": list(V.POKER_FORMATION), "stimmen": (ja_s, nein_s), "bezahlt": bez, "gekuendigt": weg}
            if any(antw[f] == "nein" for f in P[1:]) or runde == 2 or not (tol_ford or any(antw[f] == "gegen" for f in P[1:])): break
            ford = {}
            for f in [f for f in P[1:] if antw[f] == "gegen"]:
                if self.beteiligt(f) and f in self.m["forderung"]: ford[f] = fordern(kopf, P, f, self.m["forderung"].pop(f), benannt, anzahl, gesetz)
                else: ford[f] = V.zugestehen(kopf, P, f, benannt, anzahl, gesetz, halter)
            ford.update(tol_ford)
            zus = self._zusammen(kopf, P, T, ford, benannt, anzahl, gesetz, halter, hv, antw)   # 187 geht alles zugleich, und wer sagt dann nein
            a, par = SP.frage_jetzt(p, "nachbessern", "Verhandler", {"koalition": P, "tolerierer": T, "runde": runde + 1, "antworten": antw, "pokert": pokert,
                                    "fraktionen": {f: self._fraktionsmeinung(f, c, halter, gesetz) for f in P[1:] if not self.beteiligt(f)},
                                    "forderungen": {f: _unterschied(f, z, benannt, anzahl, gesetz, halter) for f, z in ford.items()}, "zusammen": zus, "angebot": _aussen(anzahl, benannt, gesetz, kopf)},
                                    ["nachgeben", "ablehnen", "neues_angebot", "abbrechen"])
            if a == "abbrechen": break
            if a == "neues_angebot": benannt, anzahl, gesetz = angebot_lesen(kopf, P, T, par.get("angebot")); gepokert |= pokert; continue
            alt_b, alt_n, alt_g, alt_h = benannt, anzahl, gesetz, halter
            geben = [f for f in (par.get("parteien") or list(ford)) if f in ford] if a == "nachgeben" else []
            for i, f in enumerate(geben):
                z = ford[f] if i == 0 else ((benannt, anzahl, ford[f][2], halter) if f in T and ford[f] else _dazu(kopf, P, f, ford[f], (alt_b, alt_n, alt_g, alt_h), benannt, anzahl, gesetz, halter))
                if not z: continue
                erfuellt.add(f)
                if f in pokert: V.POKER_FORMATION.append((kopf, f, tuple(sorted({halter[r] for r in halter if not r.startswith("_") and halter[r] not in (kopf, f) and z[3].get(r) == f}))))
                benannt, anzahl, gesetz, halter = z
            gepokert |= pokert - set(geben)
        V.VERSUCHE.append((kopf, voll[c], dict(antw), dict(antw))); self.zuletzt = (voll[c], antw)
        return None

def _dazu(kopf, P, f, z, alt, benannt, anzahl, gesetz, halter):
    """187 Die gezeigte Forderung von f auf das inzwischen geänderte Angebot. None, wenn sie sich mit dem schon Zugestandenen nicht verträgt."""
    if not z: return None
    ab, an_, ag, ah = alt; nb, nan, ng = dict(benannt), dict(anzahl), gesetz
    for r, h in z[0].items():
        if ab.get(r) == h: continue
        if r == "_og":
            h = tuple(dict.fromkeys((*(nb.get(r) or ()), f)))
            if len(h) > V.OHNE_GB: return None
            nb[r] = h; continue
        if r != "_rot" and nb.get(r) not in (None, kopf, f) or r == "_rot" and nb.get(r) not in (None, h): return None
        nb[r] = h
    mehr = z[1].get(f, 0) - an_.get(f, 0)
    if mehr: nan[f] += mehr; nan[kopf] -= mehr
    if z[2] != ag:
        if ng != ag: return None   # das eine Koalitionsgesetz ist schon vergeben
        ng = z[2]
    if nan[kopf] < 1: return None
    return nb, nan, ng, V.verteilen(kopf, P[1:], nan, nb)

def aerger_farbe(f, P, T=()):
    """Erwarteter Ärger der eigenen Wähler über diese Partner als Farbe, gemessen am Anteil der Sitze (Vorschlag, S 2, 7 und 15 %)."""
    x = (V.aerger_sitze(f, [q for q in P if q != f]) + V.HALB * V.aerger_sitze(f, [q for q in T if q != f])) / max(1, V.SITZE.get(f, 0))
    return "gruen" if x < 0.02 else ("gelb" if x < 0.07 else ("orange" if x < 0.15 else "rot"))

def _aussen(anzahl, benannt, gesetz, kopf):
    return {"anzahl": {f: n for f, n in anzahl.items() if f != kopf}, "benannt": {r: f for r, f in benannt.items() if not r.startswith("_")}, "gesetz": gesetz, "rotation": benannt.get("_rot"), "ohne_gb": list(benannt.get("_og") or ())}

def angebot_grund(kopf, P, T, ang):
    """Grund, warum ein Angebot nicht geht, sonst None."""
    if ang is None: return None
    if not isinstance(ang, dict): return "angebot_ungueltig"
    n = ang.get("anzahl") or {}; b = ang.get("benannt") or {}; g = ang.get("gesetz"); rot = ang.get("rotation")
    if any(f not in P[1:] or not isinstance(x, int) or x < 0 for f, x in n.items()): return "anzahl_ungueltig"
    if any(r not in A.RESSORTS or f not in P for r, f in b.items()): return "ressort_ungueltig"
    with RG.mit_regeln(): std = V.standardangebot(kopf, P, mit_gesetz=False)["anzahl"]
    soll = {f: n.get(f, std[f]) for f in P[1:]}
    if sum(soll.values()) > len(A.RESSORTS) - 1: return "zu_viele_ressorts"
    if any(sum(1 for x in b.values() if x == f) > soll[f] for f in P[1:]): return "zu_viele_benannt"
    if g is not None and (len(g) != 2 or g[0] not in P + T or g[1] not in A.G or A.haltung(V.HAUPT[g[0]], g[1]) == 0): return "gesetz_ungueltig"
    og = ang.get("ohne_gb") or []
    if len(set(og)) > V.OHNE_GB: return "zu_viele_ohne_gb"
    if any(f not in P[1:] or soll[f] for f in og): return "ressort_ungueltig"
    if rot is not None and (len(rot) != 2 or kopf not in rot or rot[0] == rot[1] or any(x not in P for x in rot)): return "rotation_ungueltig"
    return None

def angebot_lesen(kopf, P, T, ang):
    """Angebot der Oberfläche in die Form der Rechnung, was fehlt, kommt aus dem Standardangebot."""
    std = V.standardangebot(kopf, P)
    if not ang: return dict(std["benannt"]), dict(std["anzahl"]), std["gesetz"]
    n = {f: (ang.get("anzahl") or {}).get(f, std["anzahl"][f]) for f in P[1:]}; n[kopf] = len(A.RESSORTS) - sum(n.values())
    b = dict(ang["benannt"]) if ang.get("benannt") is not None else {}
    if ang.get("ohne_gb"): b["_og"] = tuple(dict.fromkeys(ang["ohne_gb"]))
    if ang.get("rotation"): b["_rot"] = tuple(ang["rotation"])
    return b, n, (tuple(ang["gesetz"]) if ang.get("gesetz") else None)

def chance(kopf, P, T, halter, gesetz, ohne=None):
    """Chance, dass die übrigen Partner nicht ablehnen, aus ihren öffentlichen Summen wie bei der Wahl der Option."""
    ch = 1.0
    for g in P[1:]:
        if g != ohne: ch *= 1 - V.dreieck_cdf(-15 - V.s_partner(g, kopf, P, T, halter, gesetz))
    return float(ch)
def ohne_ihn(kopf, f):
    """Wert der besten anderen Koalition des Verhandlers ohne f mal ihrer Chance, 0, wenn er keine hat, bei der alle ja sagen."""
    best = 0.0
    teile_ = V.TEILEN[0][2]() if V.TEILEN[0] else []; f = next((m["f"] for m in teile_ if m["fp"] == f), f)
    for c, m in (V._MARKS or {}).items():
        if c[0] != kopf or f in c or "~" + f in c or c in V._GESCH[0] or not all(x[0] for x in m.values()): continue
        P, T = V.teile(V.erweitern(c, teile_)); a = V.standardangebot(kopf, P)
        # 7 ein Ausweg zählt nur, wenn die Computerpartner zu einem Standardangebot auch ja sagen und keine rote Linie dazwischen liegt
        if V.rote_linie(P) or any(not SP.in_fraktion(g) and V.s_partner(g, kopf, P, T, a["halter"], a["gesetz"]) < (5 if V.CH[g]["typ"] == "Strippenzieher" else 0) for g in P[1:]): continue
        best = max(best, float(V.summe(kopf, kopf, P, a["halter"], a["gesetz"], tolq=T)[0]) * chance(kopf, P, T, a["halter"], a["gesetz"]))
    return best

def gesperrt(kopf, f):
    """Ressorts, die der Verhandler nie abgibt (Doc, sein eigenes wichtigstes, auch nicht im Gegenangebot). Ein Spieler entscheidet selbst."""
    return [] if SP.fuehrt(kopf) else V.wichtig(kopf)[:1]

def fordern(kopf, P, f, par, benannt, anzahl, gesetz):
    """Eine bestimmte Forderung eines Spielers, gebaut wie in vtest.zugestehen. par nennt ressort, gesetz, gewicht oder rotation, auch
    mehreres zusammen. ressorts nennt alle Ressorts, die er am Ende haben will (450, Paket)."""
    nb, nan, ng = dict(benannt), dict(anzahl), gesetz; r = par.get("ressort"); alle = par.get("ressorts")
    if alle:
        if any(nb.get(x) not in (None, kopf, f) for x in alle): return None   # schon einem anderen versprochen
        for x in [x for x, h in nb.items() if h == f]: nb.pop(x)
        for x in alle: nb.pop(x, None); nb[x] = f
        nan[kopf] += nan[f] - len(alle); nan[f] = len(alle)
    if r in A.RESSORTS:
        if nb.get(r) not in (None, kopf, f): return None   # schon einem anderen versprochen
        nb.pop(r, None); nb[r] = f
        if sum(1 for x in nb.values() if x == f) > nan[f]: nan[f] += 1; nan[kopf] -= 1
    if par.get("gesetz") in A.G: ng = (f, par["gesetz"])
    if par.get("gewicht"): nan[f] += 1; nan[kopf] -= 1
    if par.get("ohne_gb"):
        og = V.ohne_gb(kopf, P, benannt); f_hat = f in V.verteilen(kopf, P[1:], nan, nb).values()
        if f_hat or f not in og and len(og) >= V.OHNE_GB: return None
        nb["_og"] = tuple(dict.fromkeys((*og, f)))
    if par.get("rotation"): nb["_rot"] = (f, kopf) if par["rotation"] == "zuerst" else (kopf, f)
    if nan[kopf] < 1 or (nb, nan, ng) == (benannt, anzahl, gesetz): return None
    return nb, nan, ng, V.verteilen(kopf, P[1:], nan, nb)

def _unterschied(f, z, benannt, anzahl, gesetz, halter):
    """Was ein Partner verlangt, für die Anzeige."""
    if not z: return {}
    d = {"ressorts": sorted(r for r, h in z[3].items() if h == f and halter.get(r) != f)}
    if z[2] != gesetz: d["gesetz"] = z[2][1]
    if z[1].get(f, 0) > anzahl.get(f, 0) and not d["ressorts"]: d["gewicht"] = True
    if f in (z[0].get("_og") or ()) and f not in (benannt.get("_og") or ()): d["ohne_gb"] = True
    if z[0].get("_rot") != benannt.get("_rot"): d["rotation"] = z[0]["_rot"]
    return d

# ---- Prüfung der Antworten vor der Rechnung ----
def _p_sondierung(s, fr, a, par):
    m = par.get("marken") or {}; ids = {o["id"] for o in fr["daten"]["optionen"]}
    return None if isinstance(m, dict) and set(m) <= ids and all(isinstance(x, bool) for x in m.values()) else "marken_ungueltig"
def _p_verhandeln(s, fr, a, par):
    if a == "verzichten": return None
    if a == "zusammenstellen":
        d = fr["daten"]; ps = par.get("partner"); kopf = SP.fraktion(fr["partei"])
        if not isinstance(ps, (list, tuple)) or any(x not in d["waehlbar"] for x in ps): return "partei_unbekannt"
        return None if sum(d["sitze_je"].get(x, 0) for x in set(ps) | {kopf} | set(d["eigene"])) >= 61 else "keine_mehrheit"
    o = next((o for o in fr["daten"]["optionen"] if o["id"] == par.get("koalition")), None)
    if o is None: return "koalition_unbekannt"
    return angebot_grund(SP.fraktion(fr["partei"]), (SP.fraktion(fr["partei"]),) + tuple(o["partner"]), tuple(o["tolerierer"]), par.get("angebot"))
def _p_nachbessern(s, fr, a, par):
    if a == "neues_angebot": return angebot_grund(SP.fraktion(fr["partei"]), tuple(fr["daten"]["koalition"]), tuple(fr["daten"]["tolerierer"]), par.get("angebot") or {})
    if a == "nachgeben" and any(f not in fr["daten"]["forderungen"] for f in par.get("parteien") or []): return "partei_unbekannt"
def _p_angebot(s, fr, a, par):
    if a != "gegenangebot": return None
    d = fr["daten"]; alle = par.get("ressorts"); hat = set(d.get("ressorts") or [])
    if alle is not None:
        if not isinstance(alle, (list, tuple)) or not alle or len(set(alle)) != len(alle) or any(x not in A.RESSORTS or (x in (d.get("gesperrt") or []) and x not in hat) for x in alle): return "ressort_ungueltig"
        if fr["art"] == "eintritt" and not (hat <= set(alle) and set(alle) - hat <= set(d.get("frei") or [])): return "ressort_ungueltig"
    if not (alle and set(alle) != hat) and not any(par.get(k) for k in ("ressort", "gesetz", "gewicht", "rotation", "ohne_gb")): return "forderung_fehlt"
    if par.get("ressort") and par["ressort"] not in A.RESSORTS: return "ressort_ungueltig"
    if par.get("gesetz") and (par["gesetz"] not in A.G or A.haltung(fr["partei"], par["gesetz"]) == 0): return "gesetz_ungueltig"
    if par.get("rotation") and par["rotation"] not in ("zuerst", "danach"): return "rotation_ungueltig"
def _p_tolerieren(s, fr, a, par):
    if a == "gegenangebot" and (par.get("gesetz") not in A.G or A.haltung(fr["partei"], par["gesetz"]) == 0): return "gesetz_ungueltig"
PRUEFER.update(tolerieren=_p_tolerieren, sondierung=_p_sondierung, verhandeln=_p_verhandeln, nachbessern=_p_nachbessern, angebot=_p_angebot, eintritt=_p_angebot)
