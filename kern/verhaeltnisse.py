"""v338 (Lücken 20 und 28, Doc Wie sich Verhältnisse ändern, Gegenreaktion, Laune und Tempo). Verschiebungen der Verhältnisse
zwischen Milieus mit Kommastellen, gerechnet wird mit dem gerundeten Wert, höchstens ±2. Ü: eine Verschiebung je Paar für alle
Anteile, Halbwertszeit ein Jahr (bei Kompromisslosen im Doc zwei)."""
import sys, os
from . import waehler as W, modell as MM
A = sys.modules["abgeleitet"]
JUEDISCH = ["Säkulares Zentrum", "Säkulare Peripherie", "Traditionelle", "Nationalreligiöse", "Ultraorthodoxe", "Russischsprachige"]
AR, DR = "Arabische Bürger", "Drusen"
# Diskriminierung durch ein Gesetz, das sich gegen ein Milieu als Gruppe richtet (Gesetz, Option) -> getroffene Milieus
DISKRIM = {("Durchsetzung gegen illegales Bauen", "Kaminitz-Gesetz"): [AR, DR], ("Nationalstaatsgesetz", "ja"): [AR, DR]}
_AUS = lambda: "verhaeltnisse" in os.environ.get("KT_AUS", "")

def neu(s):
    s.rel_basis = {(m, n): float(MM.VERHAELTNIS[(m, n)]) for m in W.MIL for n in W.MIL}
    s.rel_shift = {}

def _wert(s, m, n): return max(-2, min(2, round(s.rel_basis[(m, n)] + s.rel_shift.get((m, n), 0.0))))

def _anwenden(s):
    neu_ = False
    for m in W.MIL:
        for n in W.MIL:
            if m == n: continue
            v = _wert(s, m, n)
            if MM.VERHAELTNIS[(m, n)] != v:
                MM.VERHAELTNIS[(m, n)] = v; neu_ = True
                if m in MM.REL_MIL and n in MM.REL_MIL[m]: MM.REL_MIL[m][n] = v
                if m in A.REL and n in A.REL[m]: A.REL[m][n] = v; A.REL_GEN[0] += 1   # Laufzeit, Zwischenspeicher in block3 verfällt
    if neu_: W.setze_listen(getattr(s, "listen", None) or W._START_LISTEN); A.wr_leeren()

def schieben(s, paare, d):
    if _AUS(): return
    for m, n in paare:
        if m == n: continue
        for k in ((m, n), (n, m)): s.rel_shift[k] = s.rel_shift.get(k, 0.0) + d
    _anwenden(s)

def krieg(s):
    """Krieg mit Hamas oder Hisbollah, Aufstand in Judäa und Samaria, −1 zwischen den jüdischen Milieus und den arabischen
    Bürgern, dazu zwischen Drusen und arabischen Bürgern."""
    schieben(s, [(m, AR) for m in JUEDISCH] + [(DR, AR)], -1.0)

def unruhen(s, milieus):
    schieben(s, [(m, n) for i, m in enumerate(milieus) for n in milieus[i + 1:]], -1.0)

def diskriminierung_gesetz(s, g, dafuer_parteien):
    """Beim Beschluss. Empörung +30, Ärger 15 gegen die Regierung, −1 zum Milieu der Parteien, die dafür stimmten."""
    a, e = next(iter(A.G[g]["achsen"].items())) if A.G[g]["achsen"] else (None, None)
    if e is None or e["betrag"]: return
    opt = e["opts"][e["start"]][0]
    ziel = DISKRIM.get((g, opt))
    if not ziel: return
    for m in ziel:
        if hasattr(s, "empoerung"): s.empoerung[m] = min(100.0, s.empoerung.get(m, 0.0) + 30)
        s.reize.append([m, -15.0, "regierung", 0.0])
    mils = sorted({z for p in dafuer_parteien for z in (A.ZIEL.get(p) or [])})
    schieben(s, [(m, z) for m in ziel for z in mils if z not in ziel], -1.0)
    s.melde(f"Diskriminierung durch {g} ({opt}), getroffen {', '.join(ziel)}")

import os as _osv
# 308 (Eichrunde 1.2, Ziel 1) Ärger der Gegner bei Unruhen (5 und 7,5 für die Diskriminierung) auf die Hälfte (S). Zusammen 12,5 Punkte gegen die
# Regierung war fast so viel wie ein gebrochenes Versprechen, und es traf die Regierung, die hart durchgriff. Nach dem Mai 2021 verlor der
# Likud in den Umfragen nichts
UNRUHE_GEGNER = float(_osv.environ.get("KT_UNRUHE_GEGNER", "0.5"))
def diskriminierung_ereignis(s, m, f=1.0):
    """Polizeigewalt, Abriss, Unruhen. Empörung +15, Ärger 7,5 gegen die Regierung."""
    if hasattr(s, "empoerung"): s.empoerung[m] = min(100.0, s.empoerung.get(m, 0.0) + 15 * f)
    s.reize.append([m, -7.5 * f, "regierung", 0.0])
    if m == "Arabische Bürger":
        from . import land as _LD; _LD.stimmung_arab(s, 5.0)   # v338 (Befund 100) eigener Auslöser der Radikalisierung

def woche(s):
    f = 0.5 ** (1 / 52)
    for k in list(s.rel_shift):
        s.rel_shift[k] *= f
        if abs(s.rel_shift[k]) < 0.01: del s.rel_shift[k]
    if s.datum.toordinal() % 28 < 7: _anwenden(s)

def jahr(s):
    """Gemeinsame Regierung +0,2 je vollem Jahr. Dauerhaft folgt der Grundwert der Verschiebung mit 2,5 % im Jahr (Erstwähler)."""
    import datetime
    koal = s.regierung.get("koalition") or ()
    seit = getattr(s, "regierung_seit", None)
    if koal and seit and seit <= s.datum - datetime.timedelta(days=365):
        from .regierung import _V
        mil = [set(A.ZIEL.get(_V.HAUPT[f]) or []) for f in koal if f in _V.HAUPT]
        paare = set()
        for i, a in enumerate(mil):
            for b in mil[i + 1:]:
                paare |= {(m, n) for m in a for n in b if m != n}
        if paare: schieben(s, sorted(paare), 0.2)
    for k, v in list(s.rel_shift.items()):
        s.rel_basis[k] += 0.025 * v; s.rel_shift[k] = v * 0.975
    _anwenden(s)
