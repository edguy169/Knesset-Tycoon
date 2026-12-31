"""Fix 144 (1.1.3). In Koalitionsverhandlungen ist jede Partei einer gemeinsamen Fraktion ein eigener Partner, als gäbe es die Liste nicht,
mit eigenem Ja und Nein, eigenem Angebot, eigenen Forderungen und eigenen Ressorts. Dafür wird die Fraktion nur für die Verhandlung geteilt.
Danach bleibt sie bestehen, wenn alle ihre Parteien gleich stehen (alle in der Regierung oder alle draußen). Wer anders steht als die
Partei an der Spitze, verlässt die Fraktion (Punkt 49)."""
import contextlib
from . import spieler as SP, politiker as PO, listenereignis as LE
from .regierung import _V, setze_sitze

AKTIV = []   # die laufende Teilung, leer außerhalb einer Verhandlung

def _teilen(s):
    from . import finanzen as FI
    psz = FI.partei_sitze(s); teile = []
    for L in list(s.sitze):
        f = LE.FRAKTION_DER_LISTE.get(L)
        if not f or not s.sitze.get(L) or f not in _V.HAUPT: continue
        for p in [x for x in _V.MITGLIEDER.get(f) or [] if x != _V.HAUPT[f]]:
            n = min(int(round(psz.get(p, 0))), s.sitze[L] - 1)
            if n <= 0: continue
            merk = {"f": f, "p": p, "L": L, "n": n, "mitgl": list(_V.MITGLIEDER[f]), "alt_fp": LE.FRAKTION_DER_PARTEI.get(p)}
            fp = LE._fraktion_fuer([p], LE.partei_anteile(s)); name = p if p not in (s.listen or {}) else f"{p} (Fraktion)"
            merk.update(fp=fp, name=name, alt_name=(name in s.sitze, s.sitze.get(name), LE.FRAKTION_DER_LISTE.get(name)))
            s.sitze[L] -= n; s.sitze[name] = s.sitze.get(name, 0) + n; LE.FRAKTION_DER_LISTE[name] = fp; LE.FRAKTION_DER_PARTEI[p] = fp
            _V.MITGLIEDER[f] = [x for x in _V.MITGLIEDER[f] if x != p]
            merk["leute"] = [q for q in PO.aktive(s, p) if q.get("fraktion") == f]
            for q in merk["leute"]: q["fraktion"] = fp
            teile.append(merk)
    return teile

def _sitze_setzen(s):
    for f in _V.F: _V.SITZE[f] = 0
    setze_sitze(s.sitze)
    for L, n in s.sitze.items():
        f = LE.FRAKTION_DER_LISTE.get(L)
        if f and L not in LE.FRAKTION_DER_PARTEI: _V.SITZE[f] = n

def _zurueck(s, teile):
    for m in reversed(teile):
        f, p, L, n, name = m["f"], m["p"], m["L"], m["n"], m["name"]
        s.sitze[L] += n
        war, alt_n, alt_f = m["alt_name"]
        if war: s.sitze[name] = alt_n
        else: s.sitze.pop(name, None)
        if alt_f is None: LE.FRAKTION_DER_LISTE.pop(name, None)
        else: LE.FRAKTION_DER_LISTE[name] = alt_f
        if m["alt_fp"] is None: LE.FRAKTION_DER_PARTEI.pop(p, None)
        else: LE.FRAKTION_DER_PARTEI[p] = m["alt_fp"]
        _V.MITGLIEDER[f] = m["mitgl"]
        for q in m["leute"]: q["fraktion"] = f

@contextlib.contextmanager
def verhandlung(s):
    """Teilt die gemeinsamen Fraktionen und stellt sie am Ende genau wieder her. Verschachtelt ohne Wirkung."""
    if AKTIV: yield AKTIV[0]; return
    vorher = dict(_V.SITZE)
    teile = _teilen(s); AKTIV.append(teile)
    try:
        if teile:
            for f in {m["f"] for m in teile}: _V.SITZE[f] = vorher.get(f, 0) - sum(m["n"] for m in teile if m["f"] == f)   # auch bei mehreren Parteien
            for m in teile: _V.SITZE[m["fp"]] = m["n"]
        yield teile
    finally:
        AKTIV.clear()
        if teile:
            _zurueck(s, teile)
            for f in list(_V.SITZE): _V.SITZE[f] = vorher.get(f, 0)

def zusammen(s, r):
    """Ergebnis der Verhandlung auf die bestehenden Fraktionen. Liefert das Ergebnis, die Partei je Ressort und wer die Fraktion verlässt."""
    teile = AKTIV[0] if AKTIV else []
    if not teile or not r.get("combo"): return r, {}, []
    r = dict(r); combo = list(r["combo"]); tol = list(r.get("tolerierer") or ()); halter = dict(r.get("halter") or {}); je = {}; weg = []
    geteilt = {m["f"] for m in teile}; welle = [x[1:] for x in combo if x.startswith("~")]
    if welle: combo = [x for x in combo if not x.startswith("~")]; tol = tol or welle   # 61 mit Tolerierern stehen sie noch mit ~ in der Kombination
    for res, h in halter.items():
        if h in geteilt: je[res] = _V.HAUPT[h]
    lage = lambda f: "drin" if f in combo else ("tol" if f in tol else "draussen")
    for m in teile:
        f, p, fp = m["f"], m["p"], m["fp"]
        if lage(f) != lage(fp):
            weg.append((f, p, lage(fp)))
            for res, h in halter.items():
                if h == fp: je[res] = p
            continue
        for res, h in list(halter.items()):
            if h == fp: halter[res] = f; je[res] = p
        if fp in combo: combo.remove(fp)
        if fp in tol: tol.remove(fp)
        if r.get("kopf") == fp: r["kopf"] = f
        if r.get("gesetz") and r["gesetz"][0] == fp: r["gesetz"] = (f, r["gesetz"][1])
        if r.get("rot"): r["rot"] = tuple(f if x == fp else x for x in r["rot"])
    r.update(combo=tuple(combo) + (tuple("~" + x for x in tol) if welle else ()), halter=halter)
    if "tolerierer" in r: r["tolerierer"] = type(r["tolerierer"] or ())(tol)
    return r, je, weg

def trennen(s, weg):
    """Nach der Verhandlung, außerhalb der Teilung. Wer anders steht als die Spitze, verlässt die Fraktion."""
    from . import finanzen as FI
    for f, p, lage in weg:
        L = next((L for L, g in LE.FRAKTION_DER_LISTE.items() if g == f and s.sitze.get(L)), None)
        sp = getattr(s, "sitze_parteien", None) or FI.partei_sitze(s)
        if L: LE.fraktion_verlassen(s, p, L, f, sp, opposition=lage == "draussen")
