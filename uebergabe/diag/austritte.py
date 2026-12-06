"""Was löst den Austritt eines Partners aus der Koalition aus. Ein Lauf bis Ende 2026, jede Änderung der Zufriedenheit eines Partners
wird mit ihrer Quelle (Codezeile) mitgeschrieben, dazu je Quartal Verdruss, Empörung, Gruppengroll und Zufriedenheit.
Ohne Eingriff ins Spiel, der Lauf bleibt gleich (das Wörterbuch der Zufriedenheit schreibt nur mit).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/austritte.py Startwert   (schreibt /tmp/austritte/Startwert.json)"""
import sys, os, json, datetime, linecache
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, koalition as KO
import kern.vt.vtest as _V
D = datetime.date
LOG = []; JETZT = [None]
def quelle():
    f = sys._getframe(2)
    z = linecache.getline(f.f_code.co_filename, f.f_lineno).strip()
    fn = f.f_code.co_name
    for k, n in (("max(-0.5, min(0.5", "Erholung"), ("5 * stf", "Empörung der Zielmilieus"), ("= 0.0", "Loyalist, Flügel mit Groll 80"),
                 ("+= 10 if", "eigenes Gesetz beschlossen"), ("-= 10", "Gesetz am Partner gescheitert"), ("+= v", "Abstimmung gegen die eigene Position"),
                 ("= -1", "rote Linie (schwarz)"), ("max(0.0, min(100.0", "Begrenzung 0 bis 100"), ("+ v)", "Eingriff des Ministerpräsidenten ins Ressort"),
                 ("- 20)", "Haushalt mit Defizit über 3 %"), ("+ 20)", "Haushalt mit Überschuss"), ("-= 2", {"proteste": "Protest im Zielmilieu wegen eines Beschlusses", "proteste_kennzahlen": "Protest im Zielmilieu wegen einer Kennzahl"}.get(fn, "Protest " + fn)),
                 ("-= 5", "Ministerpräsident setzt beim Einsatz seine Option durch"), ("- 15)", "neue Haltung des Kopfes gegen den Partner"),
                 ("+ d)", "Skandal oder Verfahren beim Partner"), ("- 30)", {"_kg_bruch": "Koalitionsgesetz gebrochen", "nachverhandlung": "Nachverhandlung, Bedingung verloren", "misstrauen": "Nachverhandlung, Bedingung verloren", "woche": "Rotation gebrochen"}.get(fn, "minus 30 " + fn)),
                 ("60 + ", "Startwert"), ("= 60.0", "Startwert")):
        if k in z: return n
    return fn + ": " + z[:50]
class Z(dict):
    def __setitem__(s_, k, v):
        alt = s_.get(k)
        LOG.append((JETZT[0], k, alt, float(v), quelle() if alt is not None else "Startwert"))
        dict.__setitem__(s_, k, v)
def main(sw):
    s = spiel.neues_spiel(sw); n0 = 0; ereignisse = []; quartal = []; wahlen = []; reg_seit = {}
    while s.datum < D(2026, 12, 28):
        if type(getattr(s, "zufrieden", None)) is dict:
            z = Z(); dict.update(z, s.zufrieden); s.zufrieden = z
            for k, v in z.items(): LOG.append((str(s.datum), k, None, float(v), "Startwert")); reg_seit[k] = str(s.datum)
        JETZT[0] = str(s.datum); vor = dict(getattr(s, "zufrieden", {}) or {}); koal_vor = tuple(s.regierung.get("koalition") or ())
        sz_vor = KO.sitze_f(s) if koal_vor else {}
        anreiz_vor = dict(getattr(s, "anreiz", None) or {})
        spiel.woche(s)
        for d, x in s.chronik[n0:]:
            art = None
            if "verlässt die Koalition, um Neuwahlen" in x: art = "Neuwahl erzwingen"
            elif "verlässt die Koalition" in x: art = "Zufriedenheit auf Stufe 4"
            elif " wirft " in x and "aus der Regierung" in x: art = "Rauswurf"
            elif "bringt das Auflösungsgesetz ein" in x: art = "Auflösungsgesetz"
            elif x.startswith("Knessetwahl"): wahlen.append(d)
            if not art: continue
            q = x.split(" verlässt")[0] if "verlässt" in x else (x.split(" wirft ")[1].split(" aus der")[0] if art == "Rauswurf" else x.split(" bringt")[0])
            seit = max([t for t, k, a, n, w in LOG if k == q and w == "Startwert"] or [""])
            summe = {}; letzte = {}
            for t, k, a, n, w in LOG:
                if k != q or t < seit or a is None: continue
                summe[w] = summe.get(w, 0.0) + (n - a)
                if (D.fromisoformat(d) - D.fromisoformat(t)).days <= 182: letzte[w] = letzte.get(w, 0.0) + (n - a)
            start = next((n for t, k, a, n, w in reversed(LOG) if k == q and w == "Startwert"), None)
            ereignisse.append(dict(datum=d, art=art, partei=q, start=start, vorher=vor.get(q), seit=seit, summe={k: round(v, 1) for k, v in summe.items()},
                                   halbjahr={k: round(v, 1) for k, v in letzte.items()}, kopf=koal_vor[0] if koal_vor else None,
                                   mehrheit=sum(sz_vor.get(f, 0) for f in koal_vor), anreiz=round(anreiz_vor.get(q, 0.0), 1),
                                   typ=_V.CH.get(q, {}).get("typ"), wahlen_3j=sum(1 for w in wahlen if (D.fromisoformat(d) - D.fromisoformat(w)).days <= 3 * 365)))
        n0 = len(s.chronik)
        if s.datum.isocalendar()[1] % 13 == 0:
            gg = getattr(s, "gruppen_groll", {}) or {}; zf = [v for k, v in (getattr(s, "zufrieden", {}) or {}).items()]
            koal = tuple(s.regierung.get("koalition") or ()); sz = KO.sitze_f(s) if koal else {}
            quartal.append(dict(datum=str(s.datum), verdruss={m: round(v, 1) for m, v in s.verdruss.items()}, empoerung={m: round(v, 1) for m, v in s.empoerung.items()},
                                groll_max=round(max(gg.values()), 1) if gg else 0.0, groll_ab50=sum(1 for v in gg.values() if v >= 50),
                                zufrieden=round(sum(zf) / len(zf), 1) if zf else None, zufrieden_min=round(min(zf), 1) if zf else None,
                                partner=len(zf), mehrheit=sum(sz.get(f, 0) for f in koal), minderheit=bool(s.regierung.get("minderheit"))))
    os.makedirs("/tmp/austritte", exist_ok=True)
    prot = [d + " " + x[:150] for d, x in s.chronik if x.startswith("Protest ")]
    hh = [d + " " + x[:60] for d, x in s.chronik if x.startswith("Haushalt ")]
    reg = [d + " " + x[:150] for d, x in s.chronik if x.startswith("Regierung ") or "Rotation" in x or x.startswith("Neuwahl am")]
    json.dump(dict(ereignisse=ereignisse, quartal=quartal, wahlen=wahlen, regierungen=reg, proteste=prot, haushalt=hh), open(f"/tmp/austritte/{sw}.json", "w"), ensure_ascii=False)
main(int(sys.argv[1]))
