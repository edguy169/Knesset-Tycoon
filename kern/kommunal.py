"""Kommunalwahlen und Ratskoalitionen (Kommunalwahlen und Regionen, Kommunale Koalitionen). Konzept v325.
Koalitionen aus dem Test Startkoalitionen v3 (Pokern, Regierungswille 1,5). Wahl je Partei als eigene Liste aus dem Wählermodell (Ü)."""
import sys, json, itertools, random, os, datetime, math
import os as _os_fad; OHNE_BW60_K = "rot_kommunal" in (_os_fad.environ.get("KT_AUS") or "").split(",")   # 104 (Pascal, 31. Dezember 2026) rote Linie ist rote Linie, egal wo.
import numpy as np
A = sys.modules["abgeleitet"]
VAR = "poker"; RWF = 1.5
def dreieck_cdf(x):
    w = 10.0
    if x <= -w: return 0.0
    if x >= w: return 1.0
    return (x + w) ** 2 / (2 * w * w) if x <= 0 else 1 - (w - x) ** 2 / (2 * w * w)
D = A.D; POS, ST, TYP, REL, MIL = A.POS, A.ST, A.TYP, A.REL, A.MIL
WZ = A.WZ; SPAN = json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "spannen.json"), encoding="utf-8"))
if "russ_gewichte" in (os.environ.get("KT_AUS") or "").split(","): SPAN["Russischsprachige"]["R"][2] = 1.0; SPAN["Russischsprachige"]["N"][2] = 0.0   # 214, alte Stufen
LISTE = {"Likud": "Likud", "Awoda": "Zionistische Union", "Hatnua": "Zionistische Union", "Hadash": "Vereinte Liste", "Ra'am": "Vereinte Liste",
         "Balad": "Vereinte Liste", "Ta'al": "Vereinte Liste", "Yesh Atid": "Yesh Atid", "Kulanu": "Kulanu", "Jüdisches Heim": "Jüdisches Heim",
         "Tkuma": "Jüdisches Heim", "Shas": "Shas", "Yisrael Beiteinu": "Yisrael Beiteinu", "UTJ": "UTJ", "Meretz": "Meretz", "Otzma": "Yachad", "Yachad": "Yachad"}
CHEFS = dict(D["CHEFS"])
GRENZE = {"pragmatisch": -25, "prinzipientreu": -15, "kompromisslos": -5}
ALPHA = 0.05
TG = {"Loyalist": (1, 1, 1), "Karrierist": (0.5, 2, 1), "Egoist": (0.5, 1.5, 1.5), "Überzeugter": (2, 0.5, 0.5), "Volkstribun": (1, 0.5, 2), "Strippenzieher": (1, 1.5, 1)}

def _wz(p):
    L = LISTE.get(p, p)
    return WZ.get(L) or {m: (1.0 / len(A.ZIEL.get(p, [1])) if m in A.ZIEL.get(p, []) else 0.0) for m in MIL}
def _chef(p):
    """v338 (Lücke 134) die kommunalen Chefs sind die aktuellen Parteichefs, aus den Politikern des laufenden Spiels."""
    from .finanzen import _S
    s = _S[0] if _S else None
    if s is not None and getattr(s, "politiker", None):
        from . import politiker as _PO
        ch = _PO.chef(s, p)
        if ch: return {"typ": ch["typ"], "anteil": ch["anteil"], "nachtragend": ch.get("nachtragend", "normal"), "name": ch["name"]}
    return A.D["CHEFS"].get(p) or CHEFS.get(p) or D["CHEFS"].get(p) or {"typ": "Loyalist", "anteil": "prinzipientreu"}
def lager_gleich(p, q):
    """210 (Auftrag von Pascal vom 8. Dezember 2026, 19:56 Uhr, Punkt 2). Auch in den Städten ist das Lager politisch, zwei
    Parteien stehen im selben Lager, wenn ihre Fraktionen es in der Regierungsbildung tun (207, Tabelle der Lager im Land). Hat eine
    der beiden keine Fraktion im Land (örtliche Liste), gilt das Verhältnis der Wählerschaften wie bisher. KT_AUS=lager_stadt"""
    if p == q: return True
    import os as _os_k
    if "lager_stadt" not in (_os_k.environ.get("KT_AUS") or "").split(","):
        try:
            from .politiker import FRAKTION_DER_PARTEI as _FP
            from .regierung import _V
            fp, fq = _FP.get(p), _FP.get(q)
            if fp is not None and fq is not None and (fp, fq) in _V.LAGER: return fp == fq or bool(_V.LAGER[(fp, fq)])
        except Exception: pass
    return lagerwert(p, q) >= 0
def lagerwert(p, q):
    a, b = _wz(p), _wz(q)
    # Laufzeit: Glieder mit Anteil 0 tragen genau 0 bei und werden übersprungen, Reihenfolge und Ergebnis bleiben gleich
    s = 0.0; bl = [(n, b[n]) for n in MIL if b[n]]
    for m in MIL:
        am = a[m]
        if not am: continue
        r = REL[m]
        for n, bn in bl: s += am * bn * r[n]
    return s
def bw(p, q):
    if p == q: return 100
    d, k = A.achsabstand(p, q)
    fk = 2 / 3 if A.TYP.get(p) == "Klientel" else 1.0   # v338 (Lücke 123) Klientelparteien zählen die Achsen zu 2/3
    g = 0.0   # v338 (Lücke 274) dazu das Gedächtnis der Fraktionen
    from .finanzen import _S
    sp = _S[0] if _S else None
    if sp is not None:
        from .politiker import FRAKTION_DER_PARTEI as _FPg
        fp, fq = _FPg.get(p), _FPg.get(q)
        if fp and fq and fp != fq: g = (getattr(sp, "gedaechtnis", {}) or {}).get((fp, fq), 0.0)
    return max(-100, min(100, 100 - fk * (100 * d + (30 if k else 0)) + 20 * lagerwert(p, q) + g))

POK = [0, 0, 0]
class Rat:
    vize = None   # Partei, der der Bürgermeister den Vizeposten zugesagt hat
    def __init__(self, name, sitze, fraktionen, kopf, stadt):
        self.name, self.stadt = name, stadt
        self.U = []; self.S = {}; self.M = {}; self.sitze = dict(sitze)
        frei = dict(sitze)
        for fr in fraktionen:
            n = sum(frei.pop(p, 0) for p in fr)
            if n: key = "+".join(fr); self.U.append(key); self.S[key] = n; self.M[key] = [p for p in fr if sitze.get(p)] or fr
        for p, n in frei.items():
            if n: self.U.append(p); self.S[p] = n; self.M[p] = [p]
        # v338 (Lücke 262) der Bürgermeister verhandelt auch, wenn seine Partei im Rat keine Sitze hat
        if kopf and stadt and not any(kopf in self.M[u] for u in self.U):
            self.U.append(kopf); self.S[kopf] = 0; self.M[kopf] = [kopf]
        self.N = sum(self.S.values())
        self.H = {u: max(self.M[u], key=lambda p: sitze.get(p, 0)) for u in self.U}
        self.kopf = [u for u in self.U if kopf in self.M[u]][0] if kopf else None
    def BW(self, u, v): return bw(self.H[u], self.H[v])
    def lager(self, u, v): return u == v or lager_gleich(self.H[u], self.H[v])   # 210, Lager politisch
    def aerger(self, u, andere):
        zs = _wz(self.H[u]); s = 0.0
        for q in andere:
            zq = _wz(self.H[q]); pq = POS[self.H[q]]
            for m in MIL:
                r = sum(zq[n] * REL[m][n] for n in MIL)
                if r < 0: s += zs[m] * (-r) * ALPHA * self.S[u]
                sach = sum(lvl * min(1.0, max(lo - pq[a], pq[a] - hi, 0) / 50) for a, (lo, hi, lvl) in SPAN[m].items() if lvl)   # v338 (Lücke 287) gestaffelt bis 50 wie national
                s += zs[m] * sach * ALPHA * self.S[u]
        if TYP[self.H[u]] == "Klientel": s *= 0.5
        return s
    def summe(self, u, kopf, combo, halter):
        p = self.H[u]; typ = _chef(p)["typ"]
        rw = {"Klientel": 20, "Brücke": 20, "Programm": 0, "Personen": 0, "Protest": -20}[TYP[p]]
        rw += {"Karrierist": 10, "Strippenzieher": 5, "Loyalist": 0, "Egoist": 0, "Überzeugter": -5, "Volkstribun": -10}[typ]
        rw += 10 if (u == kopf or self.lager(u, kopf)) else -10
        s = rw * RWF
        if u != kopf and self.stadt:
            anteil = self.S[u] / sum(self.S[x] for x in combo)
            if VAR in ('anspruch', 'poker'):
                # Anspruch hat nur der größte Partner, wie bei der Verteilung nach Rang; die übrigen erwarten nichts
                gross = max(combo[1:], key=lambda x: self.S[x])
                erw = anteil * 20 if u == gross else 0.0
                s += 5 * ((20 if halter == u else 0) - erw) * TG[typ][1]
            elif VAR == 'ohne_abzug': s += 5 * max(0, (20 if halter == u else 0) - anteil * 20) * TG[typ][1]
            else: s += 5 * ((20 if halter == u else 0) - anteil * 20) * TG[typ][1]
        if u != kopf: b = self.BW(u, kopf); s += b / 10 if b > 0 else b / 5
        if u == kopf and not self.stadt: s += 50 * (3 if typ == "Egoist" else TG[typ][1])
        for q in combo:
            if q not in (u, kopf) and self.BW(u, q) < 0: s += self.BW(u, q) / 5
        s -= 0.5 * 5 * self.aerger(u, [q for q in combo if q != u]) * TG[typ][2]
        # v338 (Lücke 244) Groll des Chefs gegen den Verhandler zählt wie national, durch 4 abgezogen, ab 60 rote Linie. Verhandler
        # ist der Bürgermeister, in den Restregionen der Chef der verhandelnden Partei (Ü)
        if u != kopf:
            g_ = self._groll(u, kopf)
            if g_ >= 60: return -999
            s -= g_ / 4
        return s
    def _groll(self, u, kopf):
        c_ = self.__dict__.setdefault("_gc", {})
        if (u, kopf) not in c_: c_[(u, kopf)] = self._groll_roh(u, kopf)
        return c_[(u, kopf)]
    def _groll_roh(self, u, kopf):
        from .finanzen import _S
        sp = _S[0] if _S else None
        if sp is None or not getattr(sp, "politiker", None): return 0.0
        from . import politiker as _PO
        cu = _PO.chef(sp, self.H[u])
        vh = None
        if self.stadt and getattr(self, "region", None):
            bm = (getattr(sp, "buergermeister", {}) or {}).get(self.region)
            if bm: vh = bm["name"]
        if vh is None:
            ck = _PO.chef(sp, self.H[kopf]); vh = ck["name"] if ck else None
        # v338 (Abweichung 244, Doc 4742) nur der Groll aus kommunalem Pokern zählt, nicht der aus der nationalen Politik
        return float((cu.get("groll_kommunal") or {}).get(vh, 0.0)) if (cu and vh and cu["name"] != vh) else 0.0
    def grenze(self, u): return GRENZE[_chef(self.H[u])["anteil"]]
    def austritt(self, kopf, c, h):
        """98 (Pascal) Eine Fraktion im Rat verhandelt gemeinsam, ihre stärkste Partei führt. Will eine andere darin auf keinen Fall, geht sie allein
        in die Opposition, und nur diese Fraktion zerbricht. Gibt die Parteien, die gehen. Spieler entscheiden selbst."""
        out = []
        for u in c[1:]:
            if len(self.M[u]) < 2: continue
            alt = self.H[u]
            for p in self.M[u]:
                if p == alt or SP.ist(p): continue
                self.H[u] = p
                try: x = self.summe(u, kopf, c, h)
                finally: self.H[u] = alt
                if x < GRENZE[_chef(p)["anteil"]] - 10: out.append((u, p))
        return out
    def reicht(self, kopf, c, h):
        weg = self.austritt(kopf, c, h); return (sum(self.S[x] for x in c) - sum(self.sitze.get(p, 0) for _, p in weg)) * 2 > self.N
    def kombis(self, kopf):
        rest = [u for u in self.U if u != kopf]; out = []
        for n in range(0, len(rest) + 1):
            for c in itertools.combinations(rest, n):
                combo = (kopf,) + c; s = sum(self.S[x] for x in combo)
                if s * 2 <= self.N: continue
                if sum(1 for x in c if (s - self.S[x]) * 2 > self.N) > 1: continue
                if not OHNE_BW60_K and any(bw(p, q) < -60 for a in combo for b in combo if a != b for p in self.M[a] for q in self.M[b]): continue   # 39 jede Partei beider Listen zählt   # FAD, Messschalter KT_AN=ohne_bw60
                out.append(combo)
        return out
    def angebote(self, combo):
        # Standardangebot wie Block 2: der eine Posten geht an die größte Partei der Koalition, ist das der Kopf, behält ihn seine Partei
        if not self.stadt: return [None]
        if self.vize:   # 484 zugesagt für eine gemeinsame Liste oder für die Unterstützung bei der Bürgermeisterwahl
            u = next((u for u in combo if self.vize in self.M[u]), None)
            if u: return [None if u == combo[0] else u]
        g = max(combo, key=lambda x: (self.S[x], x == combo[0]))
        if g == combo[0] and len(combo) > 1 and any(self.summe(u, combo[0], combo, None) < self.grenze(u) for u in combo[1:]):
            # bevor es an einem Punkt scheitert, bietet der Bürgermeister dem größten Partner den Vizeposten an
            u2 = max(combo[1:], key=lambda x: self.S[x])
            if all(self.summe(u, combo[0], combo, u2) >= self.grenze(u) for u in combo[1:]): return [u2]
        return [None if g == combo[0] else g]
    def _mensch(self, u):
        """Partei des Spielers, der hier entscheidet, sonst None."""
        if not SP.MENSCHEN: return None
        return next((p for p in self.M[u] if SP.ist(p)), None)
    def _entscheidet(self, u, c):
        """Der Spieler antwortet selbst, wo ohne ihn die Mehrheit fehlt (Doc Kommunalwahlen, Zeile Spieler), sonst rechnet seine Partei."""
        return bool(self._mensch(u)) and (sum(self.S[x] for x in c) - self.S[u]) * 2 <= self.N
    def _fragen(self, u, kopf, c, h, runde):
        a, _ = SP.frage_jetzt(self._mensch(u), "rat_angebot", "Stadtrat", {"stadt": getattr(self, "region", None), "kopf": kopf, "koalition": c, "vize": h, "runde": runde + 1,
                              "rat": self.N, "regional": not self.stadt, "sitze": {x: self.S[x] for x in c}, "parteien": {x: list(self.M[x]) for x in c}, "meine": u},   # 466
                              ["annehmen", "ablehnen"] + (["vize_verlangen"] if self.stadt and h != u and runde < 2 else []))
        return {"annehmen": "ja", "ablehnen": "nein", "vize_verlangen": "gegen"}[a]
    def _bilden_spieler(self, kopf, n, opts, rnd):
        """Der Spieler stellt den Bürgermeister und verhandelt, 3 Versuche mit höchstens 2 Runden Gegenangeboten."""
        p = self._mensch(kopf); verdeckt = {}; opts = sorted(opts, key=lambda c: (-sum(self.S[x] for x in c), c))
        def hv(u):
            if u not in verdeckt: verdeckt[u] = 0.5 * (rnd.uniform(-10, 10) + rnd.uniform(-10, 10))
            return verdeckt[u]
        for v in range(n):
            if not opts: break
            liste = []
            for c in opts:
                h = self.angebote(c)[0]; ch = 1.0
                for u in c[1:]:
                    if not self._entscheidet(u, c): ch *= 1 - dreieck_cdf(-15 - self.summe(u, kopf, c, h))
                liste.append({"id": "|".join(c), "partner": list(c[1:]), "sitze": sum(self.S[x] for x in c), "farbe": SP.farbe_chance(ch), "vize": h})
            a, par = SP.frage_jetzt(p, "rat_verhandeln", "Stadtrat", {"stadt": self.region, "versuch": v + 1, "von": n, "rat": self.N, "optionen": liste}, ["versuchen", "verzichten"])
            if a == "verzichten": return None
            c = next(c for c in opts if "|".join(c) == par["koalition"]); h = par["vize"] if "vize" in par else self.angebote(c)[0]; gepokert = set()
            if h == kopf: h = None
            for runde in range(3):
                antw = {}; pokert = set()
                for u in c[1:]:
                    if self._entscheidet(u, c): antw[u] = self._fragen(u, kopf, c, h, runde); continue
                    x = self.summe(u, kopf, c, h) + hv(u); ja = 5 if _chef(self.H[u])["typ"] == "Strippenzieher" else 0
                    antw[u] = "ja" if x >= ja else ("gegen" if x >= -15 and h != u and u not in gepokert else "nein")
                    if runde == 0 and h != u and antw[u] == "ja" and TG[_chef(self.H[u])["typ"]][1] >= 1.5 and (sum(self.S[x] for x in c) - self.S[u]) * 2 <= self.N: antw[u] = "gegen"; pokert.add(u)
                if all(a_ == "ja" for a_ in antw.values()): return kopf, c, h, v + 1
                geg = [u for u in c[1:] if antw[u] == "gegen"]
                if any(a_ == "nein" for a_ in antw.values()) or runde == 2 or not geg: break
                a, par = SP.frage_jetzt(p, "rat_nachgeben", "Kommunalwahl", {"stadt": self.region, "koalition": c, "vize": h, "verlangen": geg, "pokert": pokert, "antworten": antw}, ["nachgeben", "ablehnen", "andere_koalition"])
                if a == "andere_koalition": break
                if a == "nachgeben":
                    u = par.get("partei") if par.get("partei") in geg else geg[0]
                    if u in pokert: self.poker.append((kopf, u, h))
                    h = u
                gepokert |= pokert - {h}
        return None
    def bilden(self, seed):
        rnd = random.Random(seed); verdeckt = {}; self.poker = []   # v338 (Abweichung 59) (Verhandler, Pokernder, Anspruch)
        koepfe = [(self.kopf, 3)] if self.stadt else [(u, n) for u, n in zip(sorted(self.U, key=lambda x: -self.S[x])[:2], (3, 2))]
        eigen = {}
        if not self.stadt:
            for k2, _ in koepfe:
                eigen[k2] = any(all(self.summe(u, k2, c, None) >= self.grenze(u) for u in c[1:]) for c in self.kombis(k2))
        for kopf, n in koepfe:
            if self.S[kopf] * 2 > self.N: return kopf, (kopf,), kopf, 0
            marks = {}
            for c in self.kombis(kopf):
                if any(eigen.get(x) for x in c[1:]): continue
                h = self.angebote(c)[0]
                marks[c] = all(self._entscheidet(u, c) or self.summe(u, kopf, c, h) >= self.grenze(u) for u in c[1:]) and self.reicht(kopf, c, h)
            if not self.stadt and not any(marks.values()):   # 25 die Sperre der anderen eigenen Mehrheit fällt, wenn sonst niemand regieren könnte
                for c in self.kombis(kopf):
                    h = self.angebote(c)[0]; marks[c] = all(self._entscheidet(u, c) or self.summe(u, kopf, c, h) >= self.grenze(u) for u in c[1:]) and self.reicht(kopf, c, h)
            gescheitert = set()
            if SP.MENSCHEN and self.stadt and self._mensch(kopf):
                r_ = self._bilden_spieler(kopf, n, [c for c, ok in marks.items() if ok], rnd)
                if r_: return r_
                continue
            for v in range(n):
                best = None
                for c, ok in marks.items():
                    if not ok or c in gescheitert: continue
                    for h in self.angebote(c):
                        own = self.summe(kopf, kopf, c, h); ch = 1.0
                        for u in c[1:]: ch *= 1 - dreieck_cdf(-15 - self.summe(u, kopf, c, h))
                        cand = (max(own, 0.1) * ch, own, c, h)
                        if best is None or cand[:2] > best[:2]: best = cand
                if not best or best[0] <= 0: break
                _, own, c, h = best
                def hv(u):
                    if (u, kopf) not in verdeckt: verdeckt[(u, kopf)] = 0.5 * (rnd.uniform(-10, 10) + rnd.uniform(-10, 10))
                    return verdeckt[(u, kopf)]
                ok = False; gepokert = set()
                def unverzichtbar(u):
                    return (sum(self.S[x] for x in c) - self.S[u]) * 2 <= self.N
                for runde in range(3):
                    antw = {}
                    for u in c[1:]:
                        if self._entscheidet(u, c): antw[u] = self._fragen(u, kopf, c, h, runde); continue
                        s = self.summe(u, kopf, c, h) + hv(u)
                        ja = 5 if _chef(self.H[u])["typ"] == "Strippenzieher" else 0
                        antw[u] = "ja" if s >= ja else ("gegen" if s >= -15 else "nein")
                        # Pokern (S): ein machtbewusster Chef (Ämtergewicht ab 1,5) verlangt den Posten, wenn der Bürgermeister ohne ihn keine Option hat
                        if VAR == 'poker' and runde == 0 and h not in gepokert and self.stadt and h != u and antw[u] == "ja" and TG[_chef(self.H[u])["typ"]][1] >= 1.5 and unverzichtbar(u):
                            antw[u] = "gegen"; gepokert.add(u); POK[0] += 1
                    if all(a == "ja" for a in antw.values()): ok = True; break
                    if any(a == "nein" for a in antw.values()) or runde == 2: break
                    geg = [u for u in c[1:] if antw[u] == "gegen" and h != u]
                    if not geg or not self.stadt: break
                    if VAR == 'poker':
                        # Erwartungswert (S): die Drohung eines Pokernden ist echt mit der Wahrscheinlichkeit, dass seine Summe ohne Posten
                        # unter 0 liegt, geschätzt aus der öffentlichen Summe. Ist sie echt, bleibt dem Bürgermeister nur die Alternative ohne ihn
                        alt = 0.0
                        for c2, m2 in marks.items():
                            if not m2 or c2 in gescheitert or c2 == c or any(x in c2 for x in gepokert): continue
                            h3 = self.angebote(c2)[0]; ch3 = 1.0
                            for u in c2[1:]: ch3 *= 1 - dreieck_cdf(-15 - self.summe(u, kopf, c2, h3))
                            alt = max(alt, max(self.summe(kopf, kopf, c2, h3), 0.1) * ch3)
                        def ev(hh):
                            ch = 1.0
                            for u in c[1:]:
                                if u in gepokert: continue
                                su = self.summe(u, kopf, c, hh) + hv(u)
                                ch *= 1.0 if su >= (5 if _chef(self.H[u])["typ"] == "Strippenzieher" else 0) else (0.5 if su >= -15 else 0.0)
                            echt = 1.0
                            for u in sorted(gepokert):
                                if u != hh: echt *= 1 - (1 - dreieck_cdf(-self.summe(u, kopf, c, hh)))
                            return max(self.summe(kopf, kopf, c, hh), 0.1) * ch * echt + (1 - echt) * alt
                        opts = [hh for hh in [h] + geg if self.summe(kopf, kopf, c, hh) >= 0 or hh == h]
                        hb = max(opts, key=lambda hh: (ev(hh), hh in gepokert))
                        if hb not in gepokert:
                            # abgelehnt: jeder Pokernde gibt nach (echte Summe ab seiner Ja-Grenze) oder geht, dann ist der Versuch vorbei
                            if any(self.summe(u, kopf, c, hb) + hv(u) < (5 if _chef(self.H[u])["typ"] == "Strippenzieher" else 0) for u in gepokert): break
                            gepokert.clear()
                        if hb in gepokert: POK[1] += 1; gepokert.clear(); self.poker.append((kopf, hb, h))
                        h = hb
                        continue
                    h2 = max(geg, key=lambda x: self.S[x])
                    if self.summe(kopf, kopf, c, h2) < 0: break   # Gegenangebot nur, solange der Verhandler nicht unter 0 fällt
                    h = h2
                if ok:
                    pass
                    return kopf, c, h, v + 1
                pass
                gescheitert.add(c)
        return None, None, None, None

STADT = {"Jerusalem": ({"Likud":6,"Kulanu":2,"Yesh Atid":4,"Meretz":2,"Jüdisches Heim":1,"Otzma":2,"Shas":5,"UTJ":9}, [], "Likud"),
 "Tel Aviv-Jaffa": ({"Likud":5,"Kulanu":2,"Yesh Atid":7,"Awoda":4,"Meretz":7,"Jüdisches Heim":1,"Shas":1,"UTJ":1,"Hadash":3}, [["Shas","Jüdisches Heim","UTJ"]], "Yesh Atid"),
 "Bnei Brak": ({"Shas":6,"UTJ":19}, [], "UTJ"),
 "Rischon LeZion": ({"Likud":4,"Kulanu":9,"Yesh Atid":7,"Awoda":3,"Jüdisches Heim":1,"Shas":2,"Yisrael Beiteinu":1}, [], "Kulanu"),
 "Petach Tikwa": ({"Likud":7,"Kulanu":3,"Yesh Atid":8,"Jüdisches Heim":3,"Shas":3,"UTJ":2,"Yisrael Beiteinu":1}, [], "Kulanu"),
 "Netanja": ({"Likud":10,"Kulanu":5,"Awoda":1,"Jüdisches Heim":2,"Shas":4,"UTJ":1,"Yisrael Beiteinu":2}, [], "Likud"),
 "Haifa": ({"Likud":2,"Kulanu":5,"Yesh Atid":7,"Awoda":4,"Meretz":2,"Jüdisches Heim":1,"Shas":2,"UTJ":2,"Yisrael Beiteinu":3,"Hadash":2,"Balad":1}, [["Shas","UTJ"]], "Yesh Atid"),
 "Nazareth": ({"Hadash":10,"Balad":2,"Ra'am":7}, [], "Ra'am"),
 "Aschdod": ({"Likud":5,"Kulanu":7,"Yesh Atid":2,"Awoda":1,"Shas":4,"UTJ":4,"Yisrael Beiteinu":4}, [], "Kulanu"),
 "Be'er Scheva": ({"Likud":5,"Kulanu":14,"Jüdisches Heim":2,"Shas":3,"Yisrael Beiteinu":3}, [], "Kulanu")}

from . import waehler as W, spieler as SP
from .sitze import bader_ofer
NAME = {"Restregion Jerusalem": "Jerusalemer Berge", "Restregion Tel Aviv": "Gusch Dan", "Restregion Zentrum": "Scharon und Schefela",
        "Restregion Haifa": "Karmel", "Restregion Nord": "Galiläa und Golan", "Restregion Süd": "Negev", "Westjordanland": "Judäa und Samaria"}
RATSGROESSE = {"Jerusalem": 31, "Tel Aviv-Jaffa": 31, "Haifa": 31, "Rischon LeZion": 27, "Petach Tikwa": 27, "Netanja": 25, "Aschdod": 27,
               "Be'er Scheva": 27, "Bnei Brak": 25, "Nazareth": 19, "Restregion Jerusalem": 27}
BEZIRK = {"Haifa": (["Haifa", "Restregion Haifa"], (2016, 3)), "Nord": (["Nazareth", "Restregion Nord"], (2016, 3)),
          "Jerusalem": (["Jerusalem", "Restregion Jerusalem"], (2017, 6)), "Süd": (["Aschdod", "Be'er Scheva", "Restregion Süd"], (2018, 2)),
          "Zentrum": (["Rischon LeZion", "Petach Tikwa", "Netanja", "Restregion Zentrum"], (2018, 9)),
          "Tel Aviv": (["Tel Aviv-Jaffa", "Bnei Brak", "Restregion Tel Aviv"], (2018, 11)), "Judäa und Samaria": (["Westjordanland"], (2019, 10))}
STAEDTE = list(STADT)
HUERDE_RAT = 0.75   # (Doc) Hürde der Stadträte als Anteil der Stimmen für einen Sitz, im Editor änderbar (kern/editor.py)

# Folgeauftrag zu v33, Punkt C (Entscheidung von Pascal). Zwei Modi der Kommunalwahlen. Realistisch (Standard, Grundlage aller Messungen),
# gewählt wird nur in den 10 Großstädten, alle am selben Tag wie echt, Oktober 2018, dann alle fünf Jahre (die letzte vor dem Start war
# im Oktober 2013). Keine Regionalräte, kein Vorsitz eines Regionalrats, keine Koalitionsrunden in den Restregionen. Die 17 Regionen
# bleiben für Wähler, Kennzahlen, Wahlkampf, Sicherheitslage und Wohnpreise. Arcade ist der bisherige Stand mit Regionalräten und
# gestaffelten Terminen nach Bezirk (KT_KOMMUNAL=arcade). Die Auswahl gehört auf den Bildschirm zum Spielstart
MODUS = "arcade" if (os.environ.get("KT_KOMMUNAL") or "").strip().lower() == "arcade" else "realistisch"
REALISTISCH = MODUS == "realistisch"
TERMIN_REAL = datetime.date(2018, 10, 30)   # echter Wahltag 2018 (Dienstag, 30. Oktober 2018)
_BEZIRK_ARCADE = BEZIRK; _BEZIRK_REAL = {"Großstädte": (list(STADT), (2018, 10))}
if REALISTISCH: BEZIRK = _BEZIRK_REAL
def modus_setzen(name):
    """Auswahl beim Spielstart (kern/api.py, Option kommunal), „bezirk“ ist Arcade, „ein_tag“ realistisch. Gilt für das nächste neue Spiel."""
    global MODUS, REALISTISCH, BEZIRK
    MODUS = "arcade" if name in ("bezirk", "arcade") else "realistisch"; REALISTISCH = MODUS == "realistisch"
    BEZIRK = _BEZIRK_REAL if REALISTISCH else _BEZIRK_ARCADE

START_KOAL = {"Jerusalem": ("Likud", "Kulanu", "UTJ"), "Tel Aviv-Jaffa": ("Yesh Atid", "Kulanu", "Meretz"), "Bnei Brak": ("UTJ",),
    "Rischon LeZion": ("Kulanu", "Awoda", "Shas"), "Petach Tikwa": ("Kulanu", "Likud", "Yesh Atid"), "Netanja": ("Likud", "Shas"),
    "Haifa": ("Yesh Atid", "Likud", "Awoda", "Yisrael Beiteinu"), "Nazareth": ("Ra'am", "Hadash"),
    "Aschdod": ("Kulanu", "Shas", "Yisrael Beiteinu"), "Be'er Scheva": ("Kulanu",),
    "Restregion Jerusalem": ("Likud", "Kulanu", "Jüdisches Heim", "Shas", "Yisrael Beiteinu"),
    "Restregion Tel Aviv": ("Awoda", "Yesh Atid", "Kulanu", "Yisrael Beiteinu"), "Restregion Zentrum": ("Awoda", "Yesh Atid", "Kulanu", "Yisrael Beiteinu"),
    "Restregion Haifa": ("Likud", "Yesh Atid", "Kulanu", "Yisrael Beiteinu"), "Restregion Nord": ("Likud", "Shas", "Yesh Atid", "Kulanu", "Yisrael Beiteinu"),
    "Restregion Süd": ("Likud", "Shas", "Kulanu", "Yisrael Beiteinu"), "Westjordanland": ("Likud", "Kulanu", "Shas", "UTJ")}
_P, _K, _N, _V_ = "prinzipientreu", "pragmatisch", "kompromisslos", "versöhnlich"
START_VIZE = {   # Rat: (Name, Partei, Milieu, Anteil, Typ, nachtragend, Jahrgang, Bekanntheit, Beliebtheit)
    "Jerusalem": ("Yitzhak Rosenberg", "UTJ", "Ultraorthodoxe", _P, "Überzeugter", "normal", 1967, 3, 49),
    "Tel Aviv-Jaffa": ("Amit Barak", "Meretz", "Säkulares Zentrum", _P, "Loyalist", "normal", 1973, 1, 58),
    "Bnei Brak": ("Yisrael Goldstein", "UTJ", "Ultraorthodoxe", _P, "Loyalist", _V_, 1979, 3, 52),
    "Rischon LeZion": ("Ofer Yemini", "Shas", "Traditionelle", _P, "Loyalist", _V_, 1975, 7, 45),
    "Petach Tikwa": ("Hila Eldar", "Yesh Atid", "Säkulares Zentrum", _K, "Karrierist", "normal", 1970, 8, 60),
    "Netanja": ("Chaim Halberstam", "Shas", "Ultraorthodoxe", _P, "Karrierist", "normal", 1978, 7, 52),
    "Haifa": ("Ron Weiss", "Awoda", "Säkulares Zentrum", _N, "Überzeugter", "nachtragend", 1977, 7, 44),
    "Nazareth": ("Youssef Khatib", "Hadash", "Arabische Bürger", _K, "Egoist", "nachtragend", 1973, 4, 43),
    "Aschdod": ("Yisrael Halberstam", "Shas", "Ultraorthodoxe", _P, "Karrierist", "normal", 1974, 8, 56),
    "Be'er Scheva": ("Yosef Yemini", "Kulanu", "Traditionelle", _P, "Karrierist", _V_, 1967, 2, 53),
    "Restregion Jerusalem": ("Yossi Gabay", "Likud", "Säkulare Peripherie", _P, "Karrierist", _V_, 1967, 2, 51),
    "Restregion Tel Aviv": ("Amit Rosen", "Awoda", "Säkulares Zentrum", _N, "Loyalist", "nachtragend", 1972, 8, 58),
    "Restregion Zentrum": ("Shira Segal", "Awoda", "Säkulares Zentrum", _P, "Loyalist", _V_, 1973, 4, 51),
    "Restregion Haifa": ("Zion Ben-Shimon", "Likud", "Traditionelle", _P, "Überzeugter", _V_, 1971, 3, 45),
    "Restregion Nord": ("Nissim Amar", "Likud", "Säkulare Peripherie", _P, "Überzeugter", "normal", 1975, 9, 42),
    "Restregion Süd": ("Zion Yemini", "Likud", "Traditionelle", _P, "Loyalist", _V_, 1973, 2, 57),
    "Westjordanland": ("Hagit Ben-David", "Likud", "Säkulare Peripherie", _K, "Volkstribun", "nachtragend", 1970, 6, 60)}

AMTSINHABER = json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "amtsinhaber_start.json"), encoding="utf-8"))
START_FRAKTIONEN_REST = {   # v338 (Lücke 240) Doc Tabelle Startsitze der Regionalräte, Spalte Fraktionen
    "Restregion Jerusalem": [["Awoda", "Hatnua", "Meretz"], ["Hadash", "Ra'am", "Balad"]],
    "Restregion Tel Aviv": [["Awoda", "Hatnua"], ["Jüdisches Heim", "Otzma"], ["Shas", "UTJ"]],
    "Restregion Zentrum": [["Awoda", "Hatnua"], ["Shas", "UTJ"], ["Hadash", "Ra'am", "Balad"]],
    "Restregion Haifa": [["Awoda", "Hatnua"], ["Jüdisches Heim", "Otzma"], ["Shas", "UTJ"], ["Hadash", "Ta'al"]],
    "Restregion Nord": [["Awoda", "Hatnua", "Meretz"], ["Jüdisches Heim", "Otzma"], ["Shas", "UTJ"], ["Hadash", "Ta'al"]],
    "Restregion Süd": [["Awoda", "Hatnua", "Meretz"], ["Shas", "UTJ"], ["Hadash", "Ta'al"], ["Ra'am", "Balad"]],
    "Westjordanland": [["Awoda", "Hatnua", "Meretz"]]}

def _termin(j, m):
    d = datetime.date(j, m, 1)
    while d.weekday() != 1: d += datetime.timedelta(days=1)    # erster Dienstag im Monat (Ü)
    return d

def neu(s):
    rest = json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "rest_start.json"), encoding="utf-8"))
    s.raete = {k: dict(v[0]) for k, v in STADT.items()}
    if not REALISTISCH:   # Punkt C, Regionalräte nur im Modus Arcade
        for k, v in rest.items(): s.raete["Westjordanland" if k == "Judäa und Samaria" else k] = dict(v)
    s.buergermeister = {}
    for p in json.load(open(os.path.join(os.path.dirname(__file__), "..", "daten", "personen2015.json"), encoding="utf-8")):
        if "ürgermeister" in str(p[2]):
            s.buergermeister[p[4]] = {"name": p[1], "partei": p[0], "bek": 100, "bel": p[8]}   # lokal kennt ihn jeder (v318)
    s.ratskoalition = {r: (STADT[r][2] if r in STADT else None) for r in s.raete}
    # v338 (Lücke 125, Doc Startkoalitionen nach den Kommunalwahlen 2013) Koalitionen und Amtsinhaber Vize oder Vorsitz
    s.ratskoalition.update({r: tuple(c) for r, c in START_KOAL.items() if r in s.raete})
    from . import politiker as _PO
    for r, (name, partei, m, an, typ, nt, jg, bek, bel) in START_VIZE.items():
        if r not in s.raete or _PO.person(s, name): continue
        lo = {ax: W.M.D["spannen"][m][ax][:2] for ax in "SNRWF"}
        rnd = s.zufall
        # Position wie beim Bedarf, Partei plus zwei Würfe von je −15 bis +15 je Achse, begrenzt auf die Spanne des Milieus
        pos = {ax: max(lo[ax][0], min(lo[ax][1], A.POS[partei][ax] + rnd.uniform(-15, 15) + rnd.uniform(-15, 15))) for ax in "SNRWF"}
        fest = AMTSINHABER.get(NAME.get(r, r)) or AMTSINHABER.get(r)   # v338 (Lücke 246) Positionen stehen in den Daten
        if fest and fest.get("name") == name and fest.get("pos"): pos = {ax: float(fest["pos"][ax]) for ax in "SNRWF"}
        q = dict(name=name, partei=partei, posten="Vize" if r in STAEDTE else "Vorsitz", milieu=m, heimat=r, jahrgang=jg, typ=typ,
                 anteil=an, nachtragend=nt, bek=bek, bel=bel, pos=pos, status="aktiv",
                 amt="Vize-Bürgermeister" if r in STAEDTE else "Vorsitz Regionalrat", chef=False, max_bek=bek, groll_partei={},
                 groll_person={}, fraktion=_PO.FRAKTION_DER_PARTEI.get(partei), lebenslauf=[], ausreisser_nie=True)
        q.setdefault("ruhe", float(bel)); q.setdefault("abnutzung", 0.0); s.politiker.append(q)
    for b, (regs, (j, m)) in BEZIRK.items(): s.termine["kommunal " + b] = TERMIN_REAL if REALISTISCH else _termin(j, m)
    # v338 (Lücke 240, Doc Startsitze der Stadträte und Regionalräte) gemeinsame Listen von 2013 starten als Fraktion, die letzte
    # Wahl gilt am fiktiven Termin fünf Jahre vor dem ersten im Spiel, so zählt der kommunale Verdruss schon bei der ersten Wahl
    s.kommunal_listen = {r: [list(f) for f in STADT[r][1]] for r in STADT}
    s.kommunal_listen.update({r: [list(f) for f in fl] for r, fl in START_FRAKTIONEN_REST.items() if r in s.raete})
    s.kommunal_letzte = {}
    for b, (regs, _) in BEZIRK.items():
        t = s.termine["kommunal " + b]
        for r in regs:
            if r not in s.raete: continue
            koal = s.ratskoalition.get(r) or ()
            s.kommunal_letzte[r] = (datetime.date(2013, 10, 22) if REALISTISCH else datetime.date(t.year - 5, t.month, t.day), {p for p, n in s.raete[r].items() if n and p not in koal})   # Punkt C, echte Wahl 22. Oktober 2013

# v338 (Lücke 52) Faktor der Beteiligung je Milieu bei Kommunalwahlen (S): arabische Bürger wählen in ihren Gemeinden eher,
# das Säkulare Zentrum seltener als bei der Knesset
FAKTOR_KOMMUNAL = {"Säkulares Zentrum": 0.45, "Säkulare Peripherie": 0.7, "Traditionelle": 0.65, "Nationalreligiöse": 0.85,
                   "Ultraorthodoxe": 0.9, "Russischsprachige": 0.55, "Arabische Bürger": 1.35, "Drusen": 1.45}   # v338 (Abweichung 52) Doc Tabelle

def _stimmen(r, faktor=1.0, s=None, raus=()):
    """Stimmen je Partei in der Region, jede Partei als eigene Liste (Ü: Anteil der Partei innerhalb ihrer nationalen Liste)."""
    M = W.M; R = M.R; D = M.D; Rg = D["regionen"][r]
    if W._WN.AN:   # 100, die Stadt rechnet selbst, ohne die landesweiten Söge
        _oe = W._WN.oertlich(r)
        if _oe is not None: R = dict(R, share_P=_oe)
    st = np.zeros(len(W.PARTEIEN))
    # v338 (Lücke 126) im Wählermodell zählt der lokale Kandidat wie ein Spitzenkandidat mit lokalen Werten, statt des Chefs.
    # Amtierender Bürgermeister oder Vorsitz des Regionalrats in seiner Region mit Bekanntheit 100 und Beliebtheit +10
    dk = np.zeros(len(W.PARTEIEN)); leute_ = {}
    if s is not None:
        from . import politiker as _PO
        bm = (s.buergermeister or {}).get(r)
        for j, p in enumerate(W.PARTEIEN):
            ch = _PO.chef(s, p)
            if bm and bm["partei"] == p: bek, bel = 100, min(100, bm["bel"] + 10)
            else:
                vz = q = None
                vz = next((q for q in _PO.aktive(s, p) if q.get("heimat") == r and q.get("amt") == "Vorsitz Regionalrat"), None)
                q = kandidat(s, p, r, groll=False)
                if vz and q is vz: bek, bel = 100, min(100, vz["bel"] + 10)
                elif q: bek, bel = max(HERAUS[0], q["bek"]), q["bel"]
                else: bek, bel = HERAUS
            cb, cl = (ch["bek"], ch["bel"]) if ch else (HERAUS[0], HERAUS[1])
            leute_[j] = (bm or {}).get("name") if bm and bm["partei"] == p else (q["name"] if q else None), bek, bool(bm and bm["partei"] == p) or bool(vz and q is vz), ch
            dk[j] = W.P["eta"] * ((bel - 50) / 50 * bek / 100 - (cl - 50) / 50 * cb / 100)
    for g, (m, a) in enumerate(W.GRUPPEN):
        k = Rg["wb"] * Rg["anteile"][m] * D["anteile"][m][a]
        if k <= 0: continue
        bet = min(0.95, D["beteiligung"][m][a] * FAKTOR_KOMMUNAL.get(m, 1.0) * faktor * (_vk(s, r, m) if s is not None else 1.0))
        sh = np.asarray(R["share_P"][g], dtype=float)
        if len(sh) < len(W.PARTEIEN): sh = np.concatenate([sh, np.zeros(len(W.PARTEIEN) - len(sh))])   # neue Partei vor dem nächsten Modelllauf
        if s is not None and W._WN.AN:   # 69 und 100, vor Ort zählt die Beliebtheit im Milieu, der Kandidat statt des Chefs
            for j, (nm, bek, amt_, ch) in leute_.items():
                q = _PO.person(s, nm) if nm else None
                bel = min(99.0, W._WN.beliebtheit(q, m) + (10 if amt_ else 0)) if q else HERAUS[1]
                cb, cl = (ch["bek"], W._WN.beliebtheit(ch, m)) if ch else HERAUS[:2]
                dk[j] = W.P["eta"] * ((bel - 50) / 50 * bek / 100 - (cl - 50) / 50 * cb / 100)
        if s is not None and dk.any():
            tot0 = sh.sum(); sh = sh * np.exp(W.P["cw_" + a] * dk); sh = sh / (sh.sum() or 1) * tot0
        if raus:
            # v338 (Lücke 136) wer verzichtet, dessen Wähler wählen unter den antretenden Parteien nach dem Modell, wer keine Partei
            # in seiner Schmerzgrenze findet, bleibt zu Hause (Ü über die Ziehungen des Modells)
            J = [W.PARTEIEN.index(x) for x in raus if x in W.PARTEIEN]
            if J:
                ok = W.V["ok"][g]; wts = W.V["wts"][g]; keep = [j for j in range(len(W.PARTEIEN)) if j not in J]
                hatte = ok[J].any(0); bleibt = ok[keep].any(0)
                f_ok = float((hatte * bleibt * wts).sum() / max(1e-9, (hatte * wts).sum()))
                weg = sh[J].sum(); sh = sh.copy(); sh[J] = 0.0
                rest = sh.sum()
                if rest > 0: sh = sh + sh / rest * weg * f_ok
        if s is not None and getattr(s, "wk_kommunal", None):
            # v338 (Lücke 53 Rest) kommunaler Wahlkampf, Zuspruch als Nutzenbonus (Logit, neu normiert), Mobilisierung auf die Stimmen
            from . import wahlkampf_kommunal as WKK
            zm = [WKK.bonus(s, r, p, m) for p in W.PARTEIEN]
            if any(z or mo for z, mo in zm):
                sh = sh * np.exp([z for z, _ in zm]); sh = sh / (sh.sum() or 1) * np.asarray(R["share_P"][g]).sum()
                sh = sh * (1 + np.array([mo for _, mo in zm]))
        st += k * bet * sh
    return {p: float(v) for p, v in zip(W.PARTEIEN, st) if v > 0}

def _vk(s, r, m):
    """v338 (Abweichung 52, Doc Verdruss Wirkung) Beteiligung = Grundwert minus (Grundwert minus Untergrenze) mal Verdruss durch 100,
    der nationale steckt schon in der Beteiligung, der kommunale kommt dazu, zusammen höchstens 100. Als Faktor auf die Beteiligung."""
    vk = getattr(s, "verdruss_kommunal", {}).get((r, m), 0.0)
    if not vk: return 1.0
    from . import themen as _TH
    vn = getattr(s, "verdruss", {}).get(m, 0.0); vk = min(vk, max(0.0, 100 - vn))
    b0 = sum(v for a, v in s.bet0[m].items() if a != "boykott") / max(1, len([a for a in s.bet0[m] if a != "boykott"]))
    unter = _TH.UNTERGRENZE[m] / 100
    return max(0.0, 1 - max(0.0, b0 - unter) * vk / 100 / max(1e-6, b0))

def verdruss_kommunal(s, r, sitze, koal):
    """v338 (Abweichung 52, Doc Verdruss Kommunal) merkt sich nach der Wahl, welche Listen Sitze gewonnen haben und nicht in der
    Ratskoalition sitzen. Abgerechnet wird beim Ereignis Listen der nächsten Kommunalwahl (verdruss_bilanz)."""
    s.kommunal_letzte = getattr(s, "kommunal_letzte", {})
    s.kommunal_letzte[r] = (s.datum, {p for p, n in sitze.items() if n and p not in (koal or ())})

def verdruss_bilanz(s, r, v, listen):
    """Beim Ereignis Listen einer Kommunalwahl. Bilanz plus 30 mal den Stimmenanteil des Milieus an Listen, die zuletzt Sitze gewannen und
    nicht in der Ratskoalition saßen (nur wenn die Wahl mindestens 6 Monate her ist). Zerfall plus 30 mal den Anteil der alten
    gemeinsamen Liste, Vereinigung minus 15 mal den gemeinsamen Anteil. Abbau wie die Empörung, halbiert in zwei Jahren (Ü je Wahl)."""
    vk = s.__dict__.setdefault("verdruss_kommunal", {})
    alt = getattr(s, "kommunal_letzte", {}).get(r)
    alte_listen = (getattr(s, "kommunal_listen", {}) or {}).get(r) or []
    if alt:
        jahre = (s.datum - alt[0]).days / 365
        for k in [k for k in vk if k[0] == r]: vk[k] *= 0.5 ** (jahre / 2)
    R = W.M.R; Rg = W.M.D["regionen"][r]
    for m in W.MIL:
        anteil = {}; tot = 0.0
        for g, (mm, a) in enumerate(W.GRUPPEN):
            if mm != m: continue
            k = W.M.D["anteile"][m][a]
            sp = R["share_P"][g]
            for j, p in enumerate(W.PARTEIEN[:len(sp)]): anteil[p] = anteil.get(p, 0.0) + k * float(sp[j]); tot += k * float(sp[j])   # neue Partei vor dem nächsten Modelllauf
        if tot <= 0: continue
        sh = {p: x / tot for p, x in anteil.items()}
        d = 0.0
        if alt and (s.datum - alt[0]).days >= 182: d += 30 * sum(sh.get(p, 0) for L in sorted(alt[1]) for p in L.split("+"))
        neu_l = [set(l) for l in listen]
        for al in alte_listen:
            al = set(al) if not isinstance(al, str) else set(al.split("+"))
            if len(al) > 1 and not any(al <= nl for nl in neu_l): d += 30 * sum(sh.get(p, 0) for p in sorted(al))   # Zerfall
        for nl in neu_l:
            if len(nl) > 1 and not any(nl <= (set(al) if not isinstance(al, str) else set(al.split("+"))) for al in alte_listen):
                d -= 15 * sum(sh.get(p, 0) for p in sorted(nl))   # Vereinigung
        if d: vk[(r, m)] = max(0.0, min(100.0, vk.get((r, m), 0.0) + d))

def spieler_plan(s, r, p):
    """Was ein Spieler für die Wahl in dieser Stadt festgelegt hat, antreten, liste_mit, kandidat und abkommen."""
    return (getattr(s, "kommunal_spieler", None) or {}).get((p, r), {})

def alte_listen(s, r, v):
    """484 Womit die Verhandlung vor Ort beginnt, als erstes Angebot an ihre Mitglieder. Zuerst die gemeinsamen Listen der letzten Wahl dort,
    dann die gemeinsamen Listen im Land (Doc Gemeinsame Listen kommunal, nationale Partner zuerst, ein Automatismus ist es nicht). Spieler
    verhandeln selbst."""
    out = []; weg = set()
    vor = (getattr(s, "kommunal_letzte_listen", None) or {}).get(r)
    if vor is None: vor = [[f, True] for f in (getattr(s, "kommunal_listen", None) or {}).get(r) or []]
    land = [[ps, (getattr(s, "listen_form", None) or {}).get("+".join(sorted(ps)), True)] for ps in (getattr(s, "listen", None) or W._START_LISTEN).values()]
    for ps, form in vor + land:
        L = [p for p in ps if p in v and p not in weg and not SP.ist(p)]
        if len(L) > 1: out.append((L, form)); weg |= set(L)
    return out

def ereignis_orte(s, regs, rnd):
    """Ereignis Listen für alle Orte eines Termins, an der Frist für die Listen (247, 34 Tage). Erst verhandeln alle wie vor einer Knessetwahl (484),
    danach verzichtet, wer allein keine Aussicht hat, und wer antritt, stellt einen Bürgermeisterkandidaten oder unterstützt einen."""
    from . import kommunal_listen as KL
    umfragen = {}; orte = []; lag = KL.lager(s)
    for r in regs:
        n = RATSGROESSE.get(r, 31); wahr = _stimmen(r, s=s); tot = sum(wahr.values()) or 1
        # Umfrage mit Messfehler wie die öffentliche Umfrage, 1.000 Befragte je Region (Ü)
        umf = {p: max(0.0, x / tot + rnd.gauss(0, 1.4 * ((x / tot) * (1 - x / tot) / 1000) ** 0.5)) * tot for p, x in wahr.items()}
        for p in SP.alle():
            if p in W.PARTEIEN: umf.setdefault(p, 0.0)
        umfragen[r] = umf; v = {p: max(0.05, 100 * x / tot) for p, x in umf.items() if x / tot >= 0.005 or SP.ist(p)}
        orte.append(KL.Ort(s, r, v, n, r in STAEDTE, HUERDE_RAT, rnd.randrange(10 ** 9), lag, alte_listen(s, r, v)))
    offen = KL.verhandeln(s, orte); s.kommunal_spieler = getattr(s, "kommunal_spieler", None) or {}
    fest = {o.r: _listen_fest(s, o, umfragen[o.r]) for o in orte}
    for p in sorted(SP.alle(), key=SP.nummer): spieler_antreten(s, p, orte, umfragen, fest, offen)
    for o in orte: _abschluss(s, o, umfragen[o.r], fest[o.r])

def _listen_fest(s, o, umf):
    """Ergebnis der Verhandlung in einem Ort, die Listen mit ihrem Bürgermeisterkandidaten (Partei). Einen Kandidaten stellt jede Liste ab 10 %
    in der Umfrage vor Ort und die des Amtsinhabers. Ihn stellt die Partei an der Spitze der Liste."""
    listen, form = o.ergebnis; tot = sum(umf.values()) or 1; bm = (s.buergermeister.get(o.r) or {}).get("partei"); out = []
    da = {x for L in listen for x in L}
    for L in [list(L) for L in listen] + [[p] for p in umf if p not in da]:
        k = tuple(sorted(L)); zug = [(art, geb, x) for (k_, x), l in o.zug.items() if k_ == k for art, geb in l]
        spitze = next((x for art, _, x in reversed(zug) if art == "spitze"), None) or (bm if bm in L else max(L, key=lambda x: umf.get(x, 0)))
        x = sum(umf.get(p, 0) for p in L) / tot
        out.append({"liste": sorted(L, key=lambda p: (p != spitze, -umf.get(p, 0))), "spitze": spitze, "anteil": x, "form": form.get(k, True) if len(L) > 1 else None,
                    "kandidat": spitze if o.stadt and (x >= 0.10 or bm in L or SP.ist(spitze)) else None, "vize": next(((geb, x_) for art, geb, x_ in reversed(zug) if art == "zusage"), None),
                    "platz": {x_: m for (k_, x_), m in o.platz.items() if k_ == k}})
    return out
def aussichtslos(l, n): return l["anteil"] < HUERDE_RAT / n and l["anteil"] < 0.10   # 75 % einer Sitzquote (Lücke 136)

def _bm_wert(bel, bek): return PERSON * (bel - 50) / 50 * bek / 100
def amtsinhaber_ab(s, r):
    """102 Stellt die Partei des Bürgermeisters jemand anderen auf? Der Spieler bestimmt das selbst. Eine Computerpartei tut es, wenn ihr bester
    Mann vor Ort nach den Werten der Bürgermeisterwahl mehr Zug hat als der Amtsinhaber mit Amtsbonus."""
    bm = s.buergermeister.get(r) or {}; p = bm.get("partei")
    if r not in STAEDTE or p not in W.PARTEIEN: return False
    if SP.ist(p): k = spieler_plan(s, r, p).get("kandidat"); return bool(k) and k != bm.get("name")
    q = kandidat(s, p, r, groll=False)
    return q is not None and _bm_wert(q["bel"], max(HERAUS[0], q["bek"])) > _bm_wert(min(100, bm.get("bel", 50) + 10), 100) + AMTSBONUS
def _amtsinhaber_absetzen(s, r, kandidaten_):
    """102 Zur Frist der Listen. Der Abgesetzte nimmt es übel wie jeder Übergangene. Ein Ministerium danach macht es wieder gut (politiker.aemter)."""
    from . import politiker as _PO
    ab = s.__dict__.setdefault("bm_ab", {}); ab.pop(r, None); bm = s.buergermeister.get(r) or {}; p = bm.get("partei")
    if p not in kandidaten_ or not amtsinhaber_ab(s, r): return
    ab[r] = bm["name"]; alt = _PO.person(s, bm["name"]); ch = _PO.chef(s, p); neu = kandidat(s, p, r, groll=False)
    if alt and ch and alt is not ch:
        g = 15 * _PO.UEBERG[alt["typ"]] * _PO.ANTF[alt["anteil"]]; _PO.groll_person(alt, ch["name"], g); alt["abgesetzt"] = [ch["name"], g]
    s.melde(f"{p} lässt Bürgermeister {bm['name']} in {r} nicht wieder antreten" + (f", neu ist {neu['name']}" if neu else ""))

def spieler_antreten(s, p, orte, umfragen, fest, offen):
    """487 Nach den Listen, alle Orte in einem Fenster. Was aus den Listen wurde, antreten oder nicht, wer vor Ort kandidiert, und in den Städten
    ob die Partei einen eigenen Bürgermeisterkandidaten stellt (ab 10 %) oder jemanden unterstützt. Für die Unterstützung kann sie den
    Vizeposten verlangen, die andere Seite sagt sofort ja oder nein."""
    nein = {}; vorher = {}
    for lauf in range(4):
        d = []
        for o in orte:
            l = next(x for x in fest[o.r] if p in x["liste"]); allein = len(l["liste"]) == 1; n = o.n
            kan = [x for x in fest[o.r] if x["kandidat"] and x is not l and not aussichtslos(x, n)] if o.stadt else []
            d.append({"stadt": o.r, "hat_bm": o.stadt, "liste": l["liste"], "spitze": l["spitze"], "form": l["form"], "aussicht": SP.farbe_chance(1 - _pfall(l["anteil"], n)),
                      "ergebnisse": offen.get((p, o.r), []) if not lauf else [], "ueberboten": o.m.weg_.get(p, []) if not lauf else [],
                      "verzicht": allein, "eigener": bool(l["kandidat"] == p), "partner_kandidat": l["kandidat"] if l["kandidat"] and l["kandidat"] != p else None,
                      "leute": ([s.buergermeister[o.r]["name"]] if o.stadt and (s.buergermeister.get(o.r) or {}).get("partei") == p else []) + [q["name"] for q in kandidaten(s, p, o.r)] + [NAMENLOS] if l["spitze"] == p else [],   # wer antreten kann, für die Städte und die Spitze der Liste
                      "andere": [{"partei": x["kandidat"], "liste": x["liste"], "person": _name_kandidat(s, o.r, x["kandidat"]), "amt": (s.buergermeister.get(o.r) or {}).get("partei") == x["kandidat"]} for x in sorted(kan, key=lambda x: -x["anteil"])] if l["spitze"] == p or not l["kandidat"] else [],
                      "abgelehnt": nein.get(o.r), "wahl": vorher.get(o.r),
                      "bm": {k: (s.buergermeister.get(o.r) or {}).get(k) for k in ("name", "partei")} if o.stadt and (s.buergermeister.get(o.r) or {}).get("name") else None})
        _, par = SP.frage_jetzt(p, "kommunal_antreten", "KommunalListen", {"orte": d}, ["festlegen"])
        w = {o.r: dict((par.get("orte") or {}).get(o.r) or {}) for o in orte}; nein = {}
        for o in orte:
            x = w[o.r]; q = x.get("stuetzt")
            if q and x.get("vize") and not _vize_ja(p, q, fest[o.r], o): nein[o.r] = q; x["vize"] = False
        vorher = w
        if not nein: break
    for o in orte:
        x = w[o.r]; l = next(y for y in fest[o.r] if p in y["liste"]); plan = {"antreten": bool(x.get("antreten", True)) or len(l["liste"]) > 1}
        if x.get("kandidat"): plan["kandidat"] = x["kandidat"]
        if o.stadt and (l["spitze"] == p or not l["kandidat"]):
            if x.get("stuetzt") or not l["kandidat"] or x.get("eigener") is False: plan["stuetzt"] = x.get("stuetzt") or None; l["kandidat"] = None
            if x.get("vize") and plan.get("stuetzt"): plan["vize"] = True
        if len(l["liste"]) == 1 and not plan["antreten"]: l["kandidat"] = None
        s.kommunal_spieler[(p, o.r)] = plan; _kandidatur_zusagen(s, o.r, p)

def _pfall(x, n):
    """Chance einer Liste mit dem Anteil x, an der Hürde des Rats zu scheitern, mit derselben Unsicherheit wie in der Verhandlung."""
    from .listen import _B
    return 0.5 * (1 + math.erf((100 * HUERDE_RAT / n - 100 * x) / (_B.sd(100 * x) * math.sqrt(2))))
def _name_kandidat(s, r, partei):
    bm = s.buergermeister.get(r) or {}
    if bm.get("partei") == partei and not amtsinhaber_ab(s, r): return bm.get("name")
    q = kandidat(s, partei, r, groll=False); return q["name"] if q else None
def _vize_ja(p, q, listen, o):
    """487 Den Vizeposten gibt ein Kandidat für eine Unterstützung her, wenn sie ihm so viel bringt, wie die Zusage kostet. Dieselben Werte wie in
    der Verhandlung, das Amt 50 mal den Zuwachs an Chance, die Zusage 10 mal die Chance. Mit Feinden schließt er kein Geschäft."""
    from .listen import _B
    an = {x["kandidat"]: 100 * x["anteil"] for x in listen if x["kandidat"] and p not in x["liste"]}; plus = 100 * next(x["anteil"] for x in listen if p in x["liste"])
    if q not in an or bw(q, p) < 0: return False
    chance = lambda y: _B.prang(y, [z for k, z in an.items() if k != q])[0]
    ohne, mit = chance(an[q]), chance(an[q] + plus)
    return 50 * (mit - ohne) >= 10 * mit

def _abschluss(s, o, umf, fest):
    r = o.r; plan_ = lambda p: spieler_plan(s, r, p)
    raus = [p for l in fest for p in l["liste"] if (not plan_(p).get("antreten", True) if SP.ist(p) and len(l["liste"]) == 1 else aussichtslos(l, o.n) and not any(SP.ist(x) for x in l["liste"]))]
    v = dict(umf)
    if raus:
        v = _stimmen(r, s=s, raus=tuple(raus))
        for p in raus: v.pop(p, None)
    # wer erst durch die Stimmen anderer dazukommt oder in der Umfrage auf 0 lag, bleibt draußen wie bisher
    bleibt = [l for l in fest if not any(p in raus for p in l["liste"])]
    listen = [[p for p in l["liste"]] for l in bleibt]; v = {p: v.get(p, 0.0) for l in listen for p in l}
    verdruss_bilanz(s, r, v, listen)   # v338 (Abweichung 52) beim Ereignis Listen
    s.__dict__.setdefault("kommunal_plan", {})[r] = (set(v), [list(l) for l in listen])
    s.__dict__.setdefault("kommunal_form", {})[r] = {tuple(sorted(l["liste"])): bool(l["form"]) for l in bleibt if len(l["liste"]) > 1}
    s.__dict__.setdefault("kommunal_platz", {})[r] = {tuple(sorted(l["liste"])): dict(l["platz"]) for l in bleibt if l["platz"]}
    hilfe = {p: l["kandidat"] for l in bleibt for p in l["liste"] if l["kandidat"] and p != l["kandidat"]}
    vize = {l["vize"][0]: l["vize"][1] for l in bleibt if l["vize"]}
    for p in SP.alle():
        x = plan_(p); l = next((l for l in fest if p in l["liste"]), None)
        if l is not None:   # 490 was daraus wurde, als Nachricht und für die Übersicht der Städte
            weg = [y["partner"] for y in o.m.verlauf.get(p, []) if y["ergebnis"] != "angenommen" and not set(y["partner"]) <= set(l["liste"])]; weg = [q for i, q in enumerate(q for y in weg for q in y) if q not in [z for y in weg for z in y][:i]]
            s.__dict__.setdefault("kommunal_verlauf", {})[(p, r)] = [dict(y) for y in o.m.verlauf.get(p, [])]
            fehlen = ", ".join(q for q in weg if q not in l["liste"]); L = "+".join(l["liste"])
            if len(l["liste"]) > 1: s.melde(f"Listen {r}: {L} treten gemeinsam an, " + ("mit gemeinsamer Fraktion" if l["form"] else "ohne gemeinsame Fraktion") + (f", nicht dabei {fehlen}" if fehlen else ""))
            elif p in raus: s.melde(f"Listen {r}: {p} tritt nicht an" + (f", nicht dabei {fehlen}" if fehlen else ""))
            else: s.melde(f"Listen {r}: {p} bleibt für sich" + (f", nicht dabei {fehlen}" if fehlen else ""))
            if x.get("vize"): s.melde(f"{x['stuetzt']} sagt {p} den Vizeposten in {r} zu"); _vize_fenster(s, r, x['stuetzt'], p, False)
        if "stuetzt" in x: hilfe[p] = x["stuetzt"]
        if x.get("vize"): vize[x["stuetzt"]] = p
        for l in bleibt:
            if x.get("stuetzt") is not None and l["spitze"] == p: hilfe.update({y: x["stuetzt"] for y in l["liste"]})
    s.__dict__.setdefault("kommunal_bm", {})[r] = {"kandidaten": [l["kandidat"] for l in bleibt if l["kandidat"]], "hilfe": hilfe, "vize": vize}
    _amtsinhaber_absetzen(s, r, s.kommunal_bm[r]["kandidaten"])

def _kandidatur_zusagen(s, r, p):
    """Wem beim Anwerben die Kandidatur in seiner Stadt zugesagt war, der bekommt sie jetzt oder +60 Groll wie bei jeder gebrochenen Zusage."""
    from . import politiker as _PO
    for z in [z for z in getattr(s, "zusagen", []) if z.get("art") == "Kandidatur" and z.get("partner") == p]:
        q = _PO.person(s, z["person"])
        if q is not None and q["status"] == "aktiv" and q["partei"] == p and q.get("heimat") != r: continue
        s.zusagen = [x for x in s.zusagen if x is not z]; k = kandidat(s, p, r, groll=False); ch = _PO.chef(s, p)
        if q is None or q["partei"] != p or q["status"] != "aktiv" or ch is None: continue
        if k is not q or not spieler_plan(s, r, p).get("antreten", True) or (s.buergermeister.get(r) or {}).get("partei") == p and not amtsinhaber_ab(s, r):
            _PO.groll_person(q, ch["name"], 60 * _PO.UEBERG[q["typ"]] * _PO.ANTF[q["anteil"]]); s.melde(f"{p} bricht die Zusage an {q['name']}, in {r} zu kandidieren")

def spieler_stimmteilung(s, regs):
    for p in sorted(SP.alle(), key=SP.nummer):
        orte = []
        for r in regs:
            ls = _listen_teilung(s, r); eig = next((l for l in ls if p in l), None)
            if eig is None: continue
            pt = ["+".join(l) for l in ls if l is not eig and not any(SP.ist(x) for x in l) and all(bw(a, b) > 0 for a in l for b in eig)]
            plan = s.kommunal_plan[r]; v_ = {x: y for x, y in _stimmen(r, s=s, raus=tuple(q for q in W.PARTEIEN if q not in plan[0])).items() if x in plan[0]}; tot_ = sum(v_.values()) or 1
            sicher_ = lambda l: sum(v_.get(x, 0.0) for x in l) / tot_ > 1.5 * HUERDE_RAT / RATSGROESSE.get(r, 31)
            orte.append({"stadt": r, "partner": pt, "antwort": {q: ("huerde_eigen" if not sicher_(eig) else "sagt_ja" if sicher_(q.split("+")) else "huerde_unsicher") for q in pt}})   # 85 Antwort mit Grund schon bei der Wahl
        orte = [o for o in orte if o["partner"]]
        if not orte: continue
        _, par = SP.frage_jetzt(p, "kommunal_stimmteilung", "KommunalStimmteilung", {"orte": orte}, ["festlegen"])
        for r, l in (par.get("orte") or {}).items(): s.kommunal_spieler[(p, r)] = dict(spieler_plan(s, r, p), abkommen=l)

def _listen_teilung(s, r):
    plan = (getattr(s, "kommunal_plan", {}) or {}).get(r)
    if plan is None: return []
    v = {p: x for p, x in _stimmen(r, s=s, raus=tuple(p for p in W.PARTEIEN if p not in plan[0])).items() if p in plan[0]}; tot = sum(v.values()) or 1
    ls = [tuple(x for x in l if x in v) for l in plan[1]]
    return [l for l in ls if l and sum(v[x] for x in l) / tot > 0.75 / RATSGROESSE.get(r, 31)]

def stimmteilung_kommunal(s, r, rnd):
    """v338 (Abweichung 52) Ereignis Stimmteilungsabkommen 2 Wochen vor der Kommunalwahl, eigene Entscheidung je Region nach der
    Umfrage vor Ort (Ü 1.000 Befragte). Gleiche Regel wie bei der Knesset, nur Listen, die die Hürde sicher schaffen (Ü ab dem
    Anderthalbfachen), nach höchstem gegenseitigem Beziehungswert, höchstens ein Partner je Liste."""
    plan = (getattr(s, "kommunal_plan", {}) or {}).get(r)
    if plan is None: return
    n = RATSGROESSE.get(r, 31); antreten, listen = plan
    raus = tuple(p for p in W.PARTEIEN if p not in antreten)
    wahr = {p: x for p, x in _stimmen(r, s=s, raus=raus).items() if p in antreten}; tot = sum(wahr.values()) or 1
    umf = {p: max(0.0, x / tot + rnd.gauss(0, 1.4 * ((x / tot) * (1 - x / tot) / 1000) ** 0.5)) for p, x in wahr.items()}
    ls = [tuple(x for x in l if x in umf) for l in listen]; ls = [l for l in ls if l]
    sicher = [l for l in ls if sum(umf[x] for x in l) > 1.5 * HUERDE_RAT / n]
    def bwl(a, b): return sum(umf[x] * umf[y] * bw(x, y) for x in a for y in b) / max(1e-9, sum(umf[x] for x in a) * sum(umf[y] for y in b))
    paare = []; frei = set(sicher)
    if SP.MENSCHEN:   # Abkommen der Spieler zuerst, ohne eigene Wahl gibt es keines
        for p in sorted(SP.alle(), key=SP.nummer):
            eig = next((l for l in ls if p in l), None); ziel = next((l for l in ls if "+".join(l) == spieler_plan(s, r, p).get("abkommen")), None)
            if eig is None: continue
            if ziel in frei: paare.append((eig, ziel)); frei.discard(ziel)
            frei.discard(eig)
    while True:
        cand = [(min(bwl(a, b), bwl(b, a)), a, b) for a in frei for b in frei if a < b]
        cand = [c for c in cand if c[0] > 0]
        if not cand: break
        _, a, b = max(cand); paare.append((a, b)); frei -= {a, b}
    s.__dict__.setdefault("kommunal_abk", {})[r] = paare
    if paare: s.melde(f"Stimmteilung {r}: " + ", ".join("+".join(a) + " und " + "+".join(b) for a, b in paare))

def wahl_region(s, r, rnd):
    n = RATSGROESSE.get(r, 31)
    plan = (getattr(s, "kommunal_plan", {}) or {}).pop(r, None)
    if plan is None: ereignis_orte(s, [r], rnd); plan = s.kommunal_plan.pop(r)
    antreten, listen = plan
    raus = tuple(p for p in W.PARTEIEN if p not in antreten)
    v = {p: x for p, x in _stimmen(r, s=s, raus=raus).items() if p in antreten}
    listen = [[p for p in l if p in v] for l in listen]; listen = [l for l in listen if l]
    for p in v:
        if not any(p in l for l in listen): listen.append([p])
    tot = sum(v.values())
    lv = {"+".join(l): sum(v[x] for x in l) for l in listen}
    # v338 (Lücke 52, Abweichung 52) Stimmteilung kommunal als eigene Entscheidung beim Ereignis 2 Wochen vorher
    if r not in (getattr(s, "kommunal_abk", {}) or {}): stimmteilung_kommunal(s, r, rnd)
    abk = []
    for a_, b_ in (s.kommunal_abk.pop(r, None) or []):
        la = next((L for L in lv if set(L.split("+")) & set(a_)), None); lb = next((L for L in lv if set(L.split("+")) & set(b_)), None)
        if la and lb and la != lb: abk.append((la, lb))
    ls = bader_ofer(lv, threshold=HUERDE_RAT / n, seats=n, agreements=abk); vorher = dict(s.raete.get(r) or {})
    sitze = {}; fraktionen = []
    for name, k in ls.items():
        if not k: continue
        teile = name.split("+")
        if len(teile) > 1:
            if (getattr(s, "kommunal_form", {}) or {}).get(r, {}).get(tuple(sorted(teile)), True): fraktionen.append(teile)   # v338 (Lücke 182)
            # Plätze nach Stimmenanteil der Partner (Ü)
            st = sum(v[x] for x in teile); rest = k
            je = {}
            for i, x in enumerate(sorted(teile, key=lambda y: -v[y])):
                z = round(k * v[x] / st) if i < len(teile) - 1 else rest
                z = min(z, rest); rest -= z; je[x] = z
            oben = max(teile, key=lambda y: v[y])
            for x, m in ((getattr(s, "kommunal_platz", None) or {}).get(r, {}).get(tuple(sorted(teile))) or {}).items():   # 484 zugesagte Plätze wie national (Lücke 51)
                if x in je and x != oben and je[oben] > m: je[x] += m; je[oben] -= m
            for x, z in je.items():
                if z: sitze[x] = sitze.get(x, 0) + z
        else: sitze[name] = k
    s.kommunal_listen = getattr(s, "kommunal_listen", {}); s.kommunal_listen[r] = fraktionen
    s.__dict__.setdefault("kommunal_letzte_listen", {})[r] = [[list(l), bool((getattr(s, "kommunal_form", {}) or {}).get(r, {}).get(tuple(sorted(l)), True))] for l in listen if len(l) > 1]   # 484 erstes Angebot beim nächsten Mal
    from . import finanzen as _FI; _FI.kommunal_wahlgeld(s, r, dict(s.raete.get(r) or {}), sitze)   # v338 (Abweichung 84)
    s.raete[r] = sitze
    if SP.MENSCHEN: _ergebnis_merken(s, r, v, tot, lv, ls, listen, sitze, vorher, n, abk)
    s.__dict__.setdefault("kommunal_voll", {})[r] = {"datum": s.datum, "groesse": n, "bm": [], "listen": sorted(   # 516 das ganze Ergebnis zum Ansehen
        ([list(l), lv["+".join(l)] / tot, ls.get("+".join(l), 0), sum(vorher.get(x, 0) for x in l)] for l in listen), key=lambda y: -y[1])}
    out = f"Kommunalwahl {r}: " + ", ".join(f"{p} {k}" for p, k in sorted(ls.items(), key=lambda x: -x[1]) if k)
    kopf = None
    if r in STAEDTE:
        sieger, ant, stich = buergermeisterwahl(s, r, v, tot)
        if stich:
            # v338 (Abweichung 52) die Stichwahl hat eine eigene Frist von 2 Wochen, nur die Listen der beiden werben, beide bekommen
            # 10 kommunale Einheiten. Die Ratskoalition entsteht nach der Stichwahl, weil der Bürgermeister verhandelt
            tag = s.datum + datetime.timedelta(weeks=2)
            s.__dict__.setdefault("stichwahl", {})[r] = dict(tag=tag, paar=tuple(stich), v=dict(v), tot=tot, sitze=dict(sitze), fraktionen=[list(f) for f in fraktionen])
            from . import wahlkampf_kommunal as _WKK; _WKK.stichwahl_start(s, r, stich, tag)
            s.melde(out + f". Stichwahl {stich[0]} gegen {stich[1]} am {tag.isoformat()} (Beteiligung 0,88)"); _abend(s, r, (stich, tag))
            return
        kopf = sieger
        out += f". Bürgermeister {s.buergermeister[r]['name']} ({sieger}, {ant * 100:.0f} %)"
    s.melde(out); _abend(s, r)
    _rat_bilden(s, r, sitze, fraktionen, kopf, rnd)

def _abend(s, r, stich=None):
    """99 Wahlabend je Ort, an dem ein Spieler antritt. Erst das ganze Ergebnis, danach die Verhandlung im Rat. stich ist (Paar, Tag), wenn eine Stichwahl folgt."""
    if not SP.MENSCHEN: return
    x = s.kommunal_voll[r]
    for p in sorted(SP.alle(), key=SP.nummer):
        if not any(p in l[0] for l in x["listen"]): continue
        SP.frage_jetzt(p, "kommunal_abend", "Kommunalwahl", {"stadt": r, "groesse": x["groesse"], "datum": x["datum"], "listen": [[list(l), round(100 * a, 1), k, k - alt] for l, a, k, alt in x["listen"]],
                       "bm": [{"datum": g["datum"], "sieger": g["sieger"], "kandidaten": [[n, q, round(100 * a, 1)] for n, q, a in g["kandidaten"]]} for g in x["bm"]], "stichwahl": {"paar": list(stich[0]), "tag": stich[1]} if stich else None}, ["weiter"])

def _ergebnis_merken(s, r, v, tot, lv, ls, listen, sitze, vorher, n, abk):
    """491 Ergebnis der eigenen Partei mit dem, was für einen Sitz nötig war, für Nachricht und Tabelle."""
    alt = (getattr(s, "kommunal_ergebnis", None) or {}).get(r); noetig = {}
    for p in SP.alle():
        L = next((l for l in listen if p in l), None)
        if L is None: continue
        k = "+".join(L); a, b = 0.0, 1.0   # kleinster Anteil, mit dem die Liste einen Sitz bekommen hätte, die anderen Stimmen gleich
        rest = {x: y for x, y in lv.items() if x != k}; su = sum(rest.values()) or 1.0
        for _ in range(18):
            m = (a + b) / 2; x = bader_ofer(dict(rest, **{k: su * m / max(1e-9, 1 - m)}), threshold=HUERDE_RAT / n, seats=n, agreements=abk).get(k, 0)
            if x: b = m
            else: a = m
        noetig[p] = b
        s.melde(f"Ergebnis {r}: {k} {100 * lv[k] / tot:.1f} % der Stimmen, {ls.get(k, 0):d} von {n:d} Sitzen, davon {p} {sitze.get(p, 0):d}, vorher {vorher.get(p, 0):d}")
    s.__dict__.setdefault("kommunal_ergebnis", {})[r] = {"datum": s.datum, "anteil": {p: x / tot for p, x in v.items()}, "listen": [[list(l), lv["+".join(l)] / tot, ls.get("+".join(l), 0), bool((getattr(s, "kommunal_form", {}) or {}).get(r, {}).get(tuple(sorted(l)), True)) if len(l) > 1 else None] for l in listen],
        "sitze": dict(sitze), "vorher": vorher, "noetig": noetig, "groesse": n, "alt": {k_: alt[k_] for k_ in ("datum", "anteil", "listen")} if alt else None}

def _poker_groll(s, r, rat):
    """v338 (Abweichung 59) Groll aus dem Pokern kommunal. Gibt der Verhandler nach, +15 von ihm gegen den Chef der pokernden Partei,
    dazu +15 vom Verlierer gegen den Verhandler, kommunal der Politiker der Partei mit Anspruch, der Vize geworden wäre. Verhandler
    ist der Bürgermeister, in den Restregionen der Chef der stärksten Partei (Ü). Faktoren von Typ und Anteil wie beim Übergangen."""
    from . import politiker as _PO
    for kopf, pok, anspr in getattr(rat, "poker", []):
        bm = (s.buergermeister or {}).get(r)
        vh = _PO.person(s, bm["name"]) if (bm and rat.stadt) else _PO.chef(s, rat.H.get(kopf))
        cp = _PO.chef(s, rat.H.get(pok))
        if vh and cp and vh is not cp:
            w_ = 15 * _PO.UEBERG[vh["typ"]] * _PO.ANTF[vh["anteil"]]; _PO.groll_person(vh, cp["name"], w_)
            vh.setdefault("groll_kommunal", {})[cp["name"]] = min(100.0, vh.get("groll_kommunal", {}).get(cp["name"], 0.0) + w_)
        pa = rat.H.get(anspr)
        lok = [q for q in _PO.aktive(s, pa) if q.get("heimat") == r and not q.get("amt") and not q.get("chef") and not q.get("kein_kommunal") and q["bek"] <= 50] if pa else []
        if lok and vh:
            q = max(lok, key=_PO.pw)
            if q is not vh:
                w_ = 15 * _PO.UEBERG[q["typ"]] * _PO.ANTF[q["anteil"]]; _PO.groll_person(q, vh["name"], w_)
                q.setdefault("groll_kommunal", {})[vh["name"]] = min(100.0, q.get("groll_kommunal", {}).get(vh["name"], 0.0) + w_)

def stichwahl_woche(s, rnd):
    """v338 (Abweichung 52) fällige Stichwahlen, danach die Ratskoalition."""
    ende = s.datum + datetime.timedelta(days=6)
    for r, d in list((getattr(s, "stichwahl", None) or {}).items()):
        if d["tag"] > ende: continue
        s.stichwahl.pop(r)
        sieger, ant, _ = buergermeisterwahl(s, r, d["v"], d["tot"], nur=d["paar"])
        s.melde(f"Stichwahl {r}: Bürgermeister {s.buergermeister[r]['name']} ({sieger}, {ant * 100:.0f} %)")
        if r in (getattr(s, "kommunal_voll", None) or {}): _abend(s, r)
        if d.get("nachwahl"): _nach_neuwahl(s, r, d["sitze"], d["fraktionen"], sieger, rnd); continue
        _rat_bilden(s, r, d["sitze"], d["fraktionen"], sieger, rnd)

def _rat_bilden(s, r, sitze, fraktionen, kopf, rnd):
    rat = Rat(NAME.get(r, r), sitze, [f for f in fraktionen if sum(sitze.get(x, 0) for x in f)], kopf if (kopf in sitze or r in STAEDTE) else None, r in STAEDTE)
    rat.region = r; rat.vize = (((getattr(s, "kommunal_bm", None) or {}).get(r) or {}).get("vize") or {}).get(kopf)
    if r in STAEDTE and rat.kopf is None:
        s.ratskoalition[r] = None; s.melde(f"Rat {r}: Bürgermeister ohne Sitze, keine Ratskoalition (Ü)"); return
    k, c, h, v_ = rat.bilden(rnd.randrange(10 ** 9))
    fuehrt_ = None
    if not c and r not in STAEDTE and sitze: fuehrt_ = max(sitze, key=lambda x: sitze[x]); c = (fuehrt_,); k = None   # 25 sonst führt die stärkste Liste
    if c and k is not None:
        for u, p in rat.austritt(k, c, h):   # 98
            rest = [x for x in rat.M[u] if x != p]; rat.M[u] = rest; neu_u = "+".join(rest)
            rat.S[neu_u] = rat.S.pop(u) - sitze.get(p, 0); rat.M[neu_u] = rat.M.pop(u); rat.H[neu_u] = rat.H.pop(u)
            c = tuple(neu_u if x == u else x for x in c); h = neu_u if h == u else h
            fr_ = (getattr(s, "kommunal_listen", None) or {}).get(r) or []
            s.__dict__.setdefault("kommunal_listen", {})[r] = [g for g in ([x for x in f if x != p] if p in f else list(f) for f in fr_) if len(g) > 1]
            s.melde(f"{p} verlässt die gemeinsame Fraktion im Rat von {r}, {neu_u} geht in die Ratskoalition")
    s.ratskoalition[r] = c
    try:   # FAD Messung, Ratskoalitionen mit einem Paar unter Beziehungswert −60
        _p60 = [(a, b, round(rat.BW(a, b))) for a in (c or ()) for b in (c or ()) if a < b and min(rat.BW(a, b), rat.BW(b, a)) < -60]
        if _p60: s.__dict__.setdefault("rat_bw60", []).append([str(s.datum), r, list(c), _p60])
    except Exception: pass
    _poker_groll(s, r, rat)
    verdruss_kommunal(s, r, sitze, c)   # v338 (Lücke 52)
    # v338 (Lücken 52, 65) Vize-Bürgermeister in den Städten, Vorsitz des Regionalrats in den Restregionen, aus dem Personal vor Ort
    from . import politiker as _PO
    spitze = {} if r in STAEDTE else {x: kandidat(s, x, r, groll=False) for x in {y for z_ in sitze for y in z_.split("+")}}   # 453 wer die Liste angeführt hat
    for q in s.politiker:
        if q.get("amt") in ("Vize-Bürgermeister", "Vorsitz Regionalrat") and q.get("heimat") == r: q["amt"] = None
    # v338 (Lücken 275, 276) in Restregionen bekommt den Vorsitz der Kopf, der eine Mehrheit findet, nur ohne Koalition die stärkste
    # Partei. In Städten behält die Partei des Bürgermeisters den Vize, wenn er ihn nicht vergibt und sie Sitze hat
    if r in STAEDTE:
        partei_v = h
        if partei_v is None and c and kopf and sitze.get(kopf): partei_v = kopf
        if rat.vize and sitze.get(rat.vize):
            if c and h is None and any(rat.vize in rat.M[u] for u in c[:1]): partei_v = rat.vize
            elif partei_v is None or rat.vize not in partei_v.split("+"): _vize_bruch(s, r, kopf, rat.vize)
    else:
        partei_v = (rat.H.get(k, k) if (c and k) else None) or (max(sitze, key=lambda x: sitze[x]) if sitze else None)
    if partei_v:
        lok = [q for q in _PO.aktive(s, partei_v) if q.get("heimat") == r and not q.get("amt") and not q.get("chef") and q["bek"] <= 50]
        # v338 (Lücke 63) fehlt Personal vor Ort, liefert der Bedarf ein Mitglied aus der Stadt oder Restregion
        # 453 (Entscheidung von Pascal vom 26. Dezember 2026) der Vorsitz gehört dem, der die Liste angeführt hat, wie bei der Knesset
        if _PO.haredisch(partei_v.split("+")[0]):   # 103
            lok = [q for q in lok if q.get("milieu") == "Ultraorthodoxe"]; spitze = {x: q for x, q in spitze.items() if q and q.get("milieu") == "Ultraorthodoxe"}
        q = next((spitze[x] for x in partei_v.split("+") if spitze.get(x)), None) or (max(lok, key=_PO.pw) if lok else _PO.bedarf(s, partei_v.split("+")[0], region=r, regierung=True))
        q["amt"] = "Vize-Bürgermeister" if r in STAEDTE else "Vorsitz Regionalrat"
        mp = next((x for x in partei_v.split("+") if SP.ist(x)), None)
        if mp:   # 86 der Spieler wählt selbst, ohne Antwort bleibt der Vorschlag
            wer = [q] + sorted((p_ for p_ in _PO.aktive(s, mp) if p_ is not q and p_.get("heimat") == r and not p_.get("amt") and not p_.get("chef")), key=_PO.pw, reverse=True)[:8]
            SP.frage_spaeter(s, mp, "vizeamt", "Stadtrat", {"ort": r, "amt": q["amt"], "kopf": kopf, "kandidaten": [p_["name"] for p_ in wer], "info": _info(wer)}, [p_["name"] for p_ in wer], standard=q["name"], wochen=2, schluessel=f"vize_{r}")
    s.melde(f"Rat {r}: keine Mehrheit, {fuehrt_} führt" if fuehrt_ else f"Rat {r}: " + ("+".join(c) + (f", Vize {h}" if h else "") if c else "keine Koalition"))

def _info(leute):
    """173 zu jeder Person, die zur Wahl steht, die wichtigsten Werte"""
    return {q["name"]: [round(q["bek"]), round(q["bel"])] for q in leute}
def rat_verlassen(s, r, p):
    """174 Eine Partei verlässt die Koalition im Rat, etwa nach einer gebrochenen Zusage."""
    c = s.ratskoalition.get(r) or ()
    neu = tuple(x for x in c if p not in x.split("+")); rat = s.raete.get(r) or {}
    if not c or len(neu) == len(c) or p in c[0].split("+"): return False
    s.ratskoalition[r] = neu; n = sum(rat.get(x, sum(rat.get(y, 0) for y in x.split("+"))) for x in neu)
    s.melde(f"{p} verlässt die Ratskoalition in {r}" + ("" if n * 2 > sum(rat.values()) else ", ohne Mehrheit")); return True
def _vize_bruch(s, r, kopf, p):
    """484 Zugesagt war der Vizeposten, bekommen hat ihn jemand anderes. +60 Groll wie bei jeder gebrochenen Zusage, er zählt nur vor Ort."""
    from . import politiker as _PO
    bm = _PO.person(s, (s.buergermeister.get(r) or {}).get("name")); q = _PO.chef(s, p)
    if bm and q and bm is not q:
        w_ = 60 * _PO.UEBERG[q["typ"]] * _PO.ANTF[q["anteil"]]; _PO.groll_person(q, bm["name"], w_)
        q.setdefault("groll_kommunal", {})[bm["name"]] = min(100.0, q.get("groll_kommunal", {}).get(bm["name"], 0.0) + w_)
    s.melde(f"{kopf} bricht die Zusage an {p}, den Vizeposten in {r} abzugeben")
    if not SP.ist(p) and bm and q and q.get("groll_kommunal", {}).get(bm["name"], 0.0) >= 80: rat_verlassen(s, r, p)   # 174 dieselbe Möglichkeit wie der Spieler, ab der Grenze, ab der sich auch ein Flügel abspaltet
    _vize_fenster(s, r, kopf, p, True)

def _vize_fenster(s, r, geber, p, bruch):
    """24 Zusage und Bruch um den Vizeposten bekommen ein eigenes Fenster."""
    for x in (geber, p):
        if SP.ist(x): SP.frage_spaeter(s, x, "vizeinfo", "Stadtrat", {"ort": r, "geber": geber, "partner": p, "bruch": bruch, "buergermeister": (s.buergermeister.get(r) or {}).get("name")}, ["ok"] + (["verlassen"] if bruch and x == p else []), standard="ok", wochen=4, schluessel=f"vi {r} {int(bruch)}")

PERSON = 2.0      # (S) Bürgermeisterwahl doppelt so personenlastig wie die Knessetwahl
AMTSBONUS = 0.5   # (S) Nutzen des Amtsinhabers
HERAUS = (40, 50) # (S) Bekanntheit und Beliebtheit eines Herausforderers vor Ort

def neuer_buergermeister(s, r, partei):
    """Der neue Bürgermeister ist eine Person (Regionales Personal). Hat die Partei einen Politiker aus der Stadt ohne Amt,
    wird er es, sonst entsteht einer aus dem stärksten Milieu der Partei in der Stadt (Werte wie der Herausforderer, S).
    Den Namen bekommt er mit den fiktiven Namen in Schritt 11."""
    from . import politiker as PO
    alt = s.buergermeister.get(r)
    if alt:
        q = PO.person(s, alt["name"])
        if q and q.get("amt") == "Bürgermeister": q["amt"] = None
    # v338 (Lücke 186) Bürgermeister wird der Kandidat, der angetreten ist (ohne Amt, höchstens Bekanntheit 50, nicht Chef, nicht gesperrt)
    q = kandidat(s, partei, r, groll=False)
    if q is None:
        Rg = W.M.D["regionen"][r]
        ziel = A.ZIEL.get(partei) or list(Rg["anteile"])
        m = max(ziel, key=lambda x: Rg["anteile"].get(x, 0))
        lo = {ax: W.M.D["spannen"][m][ax][:2] for ax in "SNRWF"}
        pos = {ax: max(lo[ax][0], min(lo[ax][1], A.POS[partei][ax])) for ax in "SNRWF"}
        q = dict(name=f"Bürgermeister {partei} {r} {s.datum.year}", partei=partei, posten="Bürgermeister", milieu=m, heimat=r,
                 jahrgang=s.datum.year - 50, typ="Karrierist", anteil="pragmatisch", nachtragend="normal", bek=HERAUS[0] // 2,
                 bel=HERAUS[1], pos=pos, status="aktiv", amt=None, chef=False, max_bek=0, groll_partei={}, groll_person={},
                 fraktion=PO.FRAKTION_DER_PARTEI.get(partei))
        q.setdefault("ruhe", float(q.get("bel", 50))); q.setdefault("abnutzung", 0.0); s.politiker.append(q)
    q["amt"] = "Bürgermeister"; (getattr(s, "bm_ab", None) or {}).pop(r, None)
    s.buergermeister[r] = {"name": q["name"], "partei": partei, "bek": 100, "bel": q["bel"]}

def waehlt(r):
    """Gibt es in diesem Ort eine Kommunalwahl, in den Restregionen nur im Modus Arcade."""
    return r in STAEDTE or bool(r) and not REALISTISCH
def kandidaten(s, partei, r):
    """Wer für die Partei in der Stadt antreten kann, in einer Restregion auch der amtierende Vorsitz des Regionalrats."""
    from . import politiker as _PO
    return [q for q in _PO.aktive(s, partei) if q.get("heimat") == r and not q.get("chef") and (q.get("amt") == "Vorsitz Regionalrat" or not q.get("amt") and q["bek"] <= 50)
            and not (q.get("sperre_bis") and s.datum.isoformat() < q["sperre_bis"])]   # Gesperrte kandidieren nicht

def kandidat(s, partei, r, groll=True):
    """v338 (Lücke 126, Doc Kandidat bei Kommunalwahlen und Übergangen) kandidieren kann, wer kein Amt hat, aus der Region kommt und
    höchstens Bekanntheit 50 hat, der Chef nie. Der Chef wählt nach seinem Führungsstil wie bei Ämtern. Wer nach Rang Anspruch
    hatte und übergangen wird, bekommt +15 Groll gegen den Chef mal Typ und Anteil."""
    from . import politiker as _PO
    lok = kandidaten(s, partei, r)
    if not lok: return None
    ch = _PO.chef(s, partei); rang = sorted(lok, key=lambda x: -_PO.pw(x))
    if SP.ist(partei) and spieler_plan(s, r, partei).get("kandidat") == NAMENLOS: return None   # 210
    if SP.ist(partei):   # der Spieler wählt, ohne Wahl nach dem Politikerwert
        w_ = spieler_plan(s, r, partei).get("kandidat"); rang.sort(key=lambda q: 0 if q["name"] == w_ else 1 if q.get("amt") else 2)
    elif rang[0].get("amt") or any(q.get("amt") for q in rang): rang.sort(key=lambda q: 0 if q.get("amt") else 1)   # der amtierende Vorsitz tritt wieder an
    elif ch and ch["typ"] in ("Karrierist", "Volkstribun"):
        rang.sort(key=lambda q: 0 if (q["milieu"], q["anteil"]) == (ch["milieu"], ch["anteil"]) else 1)
    elif ch and ch["typ"] == "Egoist":
        rang.sort(key=lambda q: 1 if _PO.pw(q) >= 0.8 * _PO.pw(ch) and q["typ"] != "Loyalist" else 0)
    q = rang[0]
    if groll and ch:
        for x in lok:
            if x is not q and _PO.pw(x) > _PO.pw(q): _PO.groll_person(x, ch["name"], 15 * _PO.UEBERG[x["typ"]] * _PO.ANTF[x["anteil"]])
    return q

def _unterstuetzung(v, namen, fest=None):
    """v338 (Abweichung 52) Parteien ohne Chance unterstützen den Kandidaten des eigenen Lagers, den mit dem höchsten
    Beziehungswert (Ü, ihre Wähler zählen beim Anteil seiner Partei mit)."""
    hilfe = {}
    for p in v:
        if p in namen or p not in W.PARTEIEN: continue
        if fest and p in fest and (fest[p] is None or fest[p] in namen):   # 484, 487 Partner auf der Liste und was ein Spieler festgelegt hat
            if fest[p]: hilfe[p] = fest[p]
            continue
        lag = [q for q in namen if lager_gleich(p, q)]
        if lag: hilfe[p] = max(lag, key=lambda q: bw(p, q))
    return hilfe

def _runde_merken(s, r, ant, namen, sieger):
    """516 Ein Wahlgang der Bürgermeisterwahl mit allen Kandidaten und Anteilen, ohne Wirkung auf die Rechnung."""
    x = (getattr(s, "kommunal_voll", None) or {}).get(r)
    if x is not None: x["bm"].append({"datum": s.datum, "kandidaten": [[namen.get(p), p, float(a)] for p, a in sorted(ant.items(), key=lambda y: -y[1])], "sieger": sieger})

def buergermeisterwahl(s, r, v, tot, nur=None):
    """Wahl zwischen Personen (v327). Nutzen je Wählergruppe = ln(Anteil seiner Partei in der Gruppe) plus PERSON mal
    Kandidatenwert wie bei der Knesset (eta mal (Beliebtheit minus 50) durch 50 mal Bekanntheit durch 100, nach Anteil gewichtet),
    dazu der Amtsbonus. Gewählt mit 40 %, sonst Stichwahl der beiden Besten."""
    M = W.M; R = M.R; D = M.D; Rg = D["regionen"][r]; P = W.P
    if W._WN.AN:   # 100
        _oe = W._WN.oertlich(r)
        if _oe is not None: R = dict(R, share_P=_oe)
    bm = s.buergermeister.get(r)
    plan = (getattr(s, "kommunal_bm", None) or {}).get(r)   # 484 wer kandidiert, steht seit der Frist für die Listen fest
    kand = {p: (HERAUS[0], HERAUS[1], False) for p, x in v.items() if (p in plan["kandidaten"] if plan else x / tot >= 0.10)}
    # v338 (Lücke 52) Kandidaten aus dem Personal, der bekannteste Politiker der Partei aus der Stadt ohne Amt, sonst der Herausforderer
    from . import politiker as _PO
    namen = {}
    for p in list(kand):
        q = kandidat(s, p, r)
        if q: kand[p] = (max(HERAUS[0], q["bek"]), q["bel"], False); namen[p] = q["name"]
    # v338 (Lücke 126) der amtierende Bürgermeister hat in seiner Stadt Bekanntheit 100 und Beliebtheit +10 (Amtsbonus)
    ab = bool(bm) and (getattr(s, "bm_ab", None) or {}).get(r) == bm["name"]   # 102 die eigene Partei stellt jemand anderen auf
    if bm and not ab and bm["partei"] in W.PARTEIEN and (plan is None or bm["partei"] in kand or not kand or not SP.ist(bm["partei"]) and bm["partei"] not in plan["hilfe"]): kand[bm["partei"]] = (100, min(100, bm["bel"] + 10), True)
    if bm and bm["partei"] in kand and kand[bm["partei"]][2]: namen[bm["partei"]] = bm["name"]
    if nur: kand = {p: kand[p] for p in nur if p in kand}   # v338 (Abweichung 52) Stichwahl nur der beiden
    ps = list(kand); J = [W.PARTEIEN.index(p) for p in ps]
    from . import wahlkampf_kommunal as _WKK
    namen_p = dict(namen)
    def runde(namen):
        st = np.zeros(len(namen)); idx = [ps.index(n) for n in namen]
        hilfe = _unterstuetzung(v, namen, plan and plan["hilfe"])
        for g, (m, a) in enumerate(W.GRUPPEN):
            k = Rg["wb"] * Rg["anteile"][m] * D["anteile"][m][a] * D["beteiligung"][m][a] * FAKTOR_KOMMUNAL.get(m, 1.0) * _vk(s, r, m)
            if k <= 0: continue
            sp = np.asarray(R["share_P"][g])
            if len(sp) < len(W.PARTEIEN): sp = np.concatenate([sp, np.zeros(len(W.PARTEIEN) - len(sp))])
            U = []
            for i in idx:
                bek, bel, amt = kand[ps[i]]
                if W._WN.AN:   # 69
                    q_ = _PO.person(s, namen_p[ps[i]]) if namen_p.get(ps[i]) else None
                    if q_: bel = min(99.0, W._WN.beliebtheit(q_, m) + (10 if amt else 0))
                an_ = sp[J[i]] + sum(sp[W.PARTEIEN.index(x)] for x, q in hilfe.items() if q == ps[i])
                zus_ = _WKK.bonus(s, r, ps[i], m)[0]   # v338 (Abweichung 52) Zuspruch aus dem Wahlkampf vor Ort
                U.append(np.log(an_ + 0.005) + PERSON * P["cw_" + a] * P["eta"] * (bel - 50) / 50 * bek / 100 + (AMTSBONUS if amt else 0.0) + zus_)
            U = np.array(U); e = np.exp(U - U.max()); st += k * e / e.sum()
        return dict(zip(namen, st / st.sum()))
    if nur is None:
        # v338 (Abweichung 66) unterlegene Spitzenkandidaten merken sich ihre Kandidatur für das regionale Personal
        for x in [q for q in _PO.aktive(s) if q.get("heimat") == r and q.get("kommunal_kandidat")]: x["kommunal_kandidat"] = False
        for p_ in ps:
            q_ = kandidat(s, p_, r, groll=False)
            if q_: q_["kommunal_kandidat"] = True
        ant = runde(ps); reihe = sorted(ant, key=lambda p: -ant[p])
        if ant[reihe[0]] < 0.40 and len(reihe) > 1:
            s.__dict__.setdefault("bm_kandidaten", {})[r] = list(ps)
            _runde_merken(s, r, ant, namen, None)
            return None, ant[reihe[0]], reihe[:2]
    else: ant = runde(ps); reihe = sorted(ant, key=lambda p: -ant[p])
    sieger = reihe[0]
    alle = (getattr(s, "bm_kandidaten", {}) or {}).pop(r, None) or ps
    # v338 (Lücke 98, Abweichung 98) jeder Kandidat bekommt +5, wenn er Bürgermeister wird, −3, wenn er verliert
    from . import beliebtheit as _BE
    person = {}
    for p_ in alle:
        q_ = _PO.person(s, bm["name"]) if bm and bm["partei"] == p_ else kandidat(s, p_, r, groll=False)
        if q_: person[p_] = q_
    if not bm or bm["partei"] != sieger:
        neuer_buergermeister(s, r, sieger)
        if sieger not in person: person[sieger] = _PO.person(s, s.buergermeister[r]["name"])
    namen[sieger] = s.buergermeister[r]["name"]; _runde_merken(s, r, ant, namen, sieger)
    for p_, q_ in person.items():
        if q_: _BE.stoss(q_, 5 if p_ == sieger else -3)
    return sieger, ant[sieger], None

# 247 (ER, von Pascal entschieden, Folgeauftrag zu v30). Das Ereignis Listen kommunal liegt wie bei der Knesset an der echten Frist.
# Die Listen für die Kommunalwahl am 31. Oktober 2023 waren am 27. und 28. September 2023 einzureichen (Wikipedia, 2024 Israeli
# municipal elections), also 34 Tage vor der Wahl. Vorher 16 Wochen. Schalter KT_AUS=listen_kommunal_frist
LISTEN_FRIST_K = datetime.timedelta(weeks=16) if "listen_kommunal_frist" in (__import__("os").environ.get("KT_AUS") or "").split(",") else datetime.timedelta(days=34)
NAMENLOS = "namenlos"   # 210 ein Kandidat ohne Namen, die Person entsteht erst, wenn er gewinnt
def verwaist(s, rnd):
    """210 (von Pascal entschieden). Ein Bürgermeister, der stirbt oder sein Amt verliert, wird in einer Neuwahl ersetzt, mit der Frist für die
    Listen (34 Tage). Einen Vorsitz im Regionalrat besetzt die Partei des Vorgängers neu, hat sie niemanden, entsteht jemand nach ihren Regeln."""
    from . import politiker as _PO
    nw = s.__dict__.setdefault("nachwahl", {})
    for r, b in list(s.buergermeister.items()):
        if r in nw or r in (getattr(s, "stichwahl", None) or {}) or not b: continue
        q = _PO.person(s, b["name"])
        if q is not None and q.get("status") == "aktiv" and q.get("amt") == "Bürgermeister": continue
        if q is None: continue
        t = next((s.termine.get("kommunal " + bz) for bz, (regs, _) in BEZIRK.items() if r in regs), None); tag = s.datum + LISTEN_FRIST_K
        s.buergermeister.pop(r); s.__dict__.setdefault("nachwahl_vorher", {})[r] = b["partei"]
        if t and t <= tag + datetime.timedelta(days=7): continue   # die reguläre Wahl steht ohnehin an
        nw[r] = tag; s.melde(f"Neuwahl des Bürgermeisters in {r} am {tag.isoformat()}, das Amt von {b['name']} ist frei")
        for p in SP.alle():
            if p not in W.PARTEIEN: continue
            leute = sorted((x for x in kandidaten(s, p, r)), key=lambda x: -_PO.pw(x)); andere = [x for x, n in sorted((s.raete.get(r) or {}).items(), key=lambda y: -y[1]) if n and x != p]
            SP.frage_spaeter(s, p, "bm_nachwahl", "Kommunalwahl", {"stadt": r, "tag": tag, "leute": [x["name"] for x in leute], "info": _info(leute), "andere": andere},
                             [x["name"] for x in leute] + [NAMENLOS, "nicht"] + ["stuetzen:" + x for x in andere], standard=leute[0]["name"] if leute else NAMENLOS, wochen=4, schluessel=f"nachwahl_{r}")
    ende = s.datum + datetime.timedelta(days=6)
    for r, tag in list(nw.items()):
        if tag > ende: continue
        nw.pop(r); v = _stimmen(r, s=s); tot = sum(v.values()) or 1; hilfe = {}; antritt = []
        for p, x in v.items():
            pl = (getattr(s, "nachwahl_plan", None) or {}).pop((p, r), None) or {}
            if SP.ist(p):
                s.kommunal_spieler = getattr(s, "kommunal_spieler", None) or {}; s.kommunal_spieler[(p, r)] = {"kandidat": pl.get("kandidat")}
                if pl.get("stuetzt"): hilfe[p] = pl["stuetzt"]
                elif not pl.get("nicht"): antritt.append(p)
            elif x / tot >= 0.10: antritt.append(p)
        antritt += [q for q in hilfe.values() if q in v and q not in antritt and not SP.ist(q)]
        if not antritt: antritt = [max(v, key=v.get)]
        s.__dict__.setdefault("kommunal_bm", {})[r] = {"kandidaten": antritt, "hilfe": {p: q for p, q in hilfe.items() if q in antritt}, "vize": {}}
        s.__dict__.setdefault("kommunal_voll", {}).setdefault(r, {"datum": s.datum, "groesse": RATSGROESSE.get(r, 31), "bm": [], "listen": []})["bm"] = []
        sieger, ant, stich = buergermeisterwahl(s, r, v, tot)
        sitze = dict(s.raete.get(r) or {}); fr_ = [list(f) for f in (getattr(s, "kommunal_listen", None) or {}).get(r) or []]
        if stich:
            t2 = s.datum + datetime.timedelta(weeks=2)
            s.__dict__.setdefault("stichwahl", {})[r] = dict(tag=t2, paar=tuple(stich), v=dict(v), tot=tot, sitze=sitze, fraktionen=fr_, nachwahl=True)
            from . import wahlkampf_kommunal as _WKK; _WKK.stichwahl_start(s, r, stich, t2)
            s.melde(f"Neuwahl {r}: Stichwahl {stich[0]} gegen {stich[1]} am {t2.isoformat()}"); continue
        s.melde(f"Neuwahl {r}: Bürgermeister {s.buergermeister[r]['name']} ({sieger}, {ant * 100:.0f} %)")
        _nach_neuwahl(s, r, sitze, fr_, sieger, rnd)
    if not REALISTISCH:
        for r, sitze in s.raete.items():
            if r in STAEDTE or not sitze: continue
            da = [q for q in s.politiker if q.get("heimat") == r and q.get("amt") == "Vorsitz Regionalrat"]
            if any(q["status"] == "aktiv" for q in da) or not da: continue
            alt = da[-1]
            for q in da: q["amt"] = None
            p = alt.get("partei") or max(sitze, key=lambda x: sitze[x])
            if p not in W.PARTEIEN: continue
            q = kandidat(s, p, r, groll=False) or _PO.bedarf(s, p, region=r, regierung=True); q["amt"] = "Vorsitz Regionalrat"
            s.melde(f"{q['name']} ({p}) übernimmt den Vorsitz im Regionalrat {r} nach {alt['name']}")

def _nach_neuwahl(s, r, sitze, fraktionen, sieger, rnd):
    """Stellt eine andere Partei den Bürgermeister, sucht er sich eine neue Mehrheit im Rat, sonst bleibt die alte."""
    if sieger != (getattr(s, "nachwahl_vorher", None) or {}).pop(r, None): _rat_bilden(s, r, sitze, fraktionen, sieger, rnd)

def woche(s, rnd):
    verwaist(s, rnd); stichwahl_woche(s, rnd)
    ende = s.datum + datetime.timedelta(days=6)
    for b, (regs, _) in BEZIRK.items():
        t = s.termine.get("kommunal " + b)
        if t and s.datum <= t - LISTEN_FRIST_K <= ende:   # v338 (Lücke 182) Ereignis Listen kommunal, 247 nach der echten Frist
            ereignis_orte(s, regs, rnd)
        if t and s.datum <= t - datetime.timedelta(weeks=2) <= ende:   # v338 (Abweichung 52) Ereignis Stimmteilungsabkommen
            if SP.MENSCHEN: spieler_stimmteilung(s, regs)
            for r in regs: stimmteilung_kommunal(s, r, rnd)
        if t and s.datum <= t <= ende:
            for r in regs: wahl_region(s, r, rnd)
            try: s.termine["kommunal " + b] = datetime.date(t.year + 5, t.month, t.day)
            except ValueError: s.termine["kommunal " + b] = datetime.date(t.year + 5, t.month, 28)   # 288, ein verschobener Termin am 29. Februar

# 288 (FY, Folgeauftrag zu v34, Entscheidung 8). Für die Knessetwahl gibt es keinen Auslöser, der das Gesetz Wahlen verschieben einbringt.
# Im Krieg (Überfall oder großer Einsatz, Umfang groß oder Kontrolle) verschiebt die Regierung die Kommunalwahl, die in den nächsten
# 6 Monaten ansteht, um 4 Monate (Vorbild Oktober 2023, verschoben auf den 27. Februar 2024, breite Mehrheit). Je Termin einmal.
# Schalter KT_AUS=krieg_kommunal
KRIEG_FRIST = datetime.timedelta(days=183); KRIEG_DAUER = datetime.timedelta(days=122)
def krieg_verschieben(s):
    if "krieg_kommunal" in (__import__("os").environ.get("KT_AUS") or "").split(","): return
    E = getattr(s, "einsatz", None)
    gross = bool(E and E.get("umfang") in ("groß", "Kontrolle"))
    neu_einsatz = gross and not s.__dict__.get("_krieg_einsatz_alt", False)
    s._krieg_einsatz_alt = gross
    ueberfall = any(k == "okt7" or k.startswith("ueberfall_") for k, v in s.status.items()
                    if isinstance(v, datetime.date) and 0 <= (s.datum - v).days < 7)
    if not (neu_einsatz or ueberfall): return
    erledigt = s.__dict__.setdefault("kommunal_krieg", set())
    for k_, t_ in list(s.termine.items()):
        if not k_.startswith("kommunal ") or not t_ or (k_, t_) in erledigt: continue
        if s.datum < t_ <= s.datum + KRIEG_FRIST:
            neu = t_ + KRIEG_DAUER; erledigt.add((k_, neu)); s.termine[k_] = neu
            s.melde(f"Wegen des Krieges wird die Kommunalwahl ({k_[9:]}) auf {neu.isoformat()} verschoben")
