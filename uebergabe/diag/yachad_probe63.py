"""Folgeauftrag zu v62 v2, 2c. Probe zu Yachad allein an der Hürde. Protokolliert beim Ereignis Listen für Yachad die Chance zu
scheitern, den Wert der Eigenständigkeit, die Kosten und die Kasse. Aufruf (im Ordner des Spiels) python yachad_probe63.py STARTWERT BIS"""
import sys, os
sys.path.insert(0, os.getcwd()); sys.path.insert(0, os.path.join(os.getcwd(), "tests", "verlauf"))
sw, bis = int(sys.argv[1]), sys.argv[2]
import kern.buendnis as BU
_e = BU.eigenstaendigkeit
def eig(s, p):
    v = _e(s, p)
    if p == "Yachad" and str(s.datum) <= bis:
        f_ = (getattr(s, "fin", None) or {}).get(p) or {}
        from kern.vt import block3 as B
        from kern import politiker as PO
        ch = PO.chef(s, p)
        b = max([float(BU.W.VG[i]) for i, (m, x) in enumerate(BU.W.PAARE) if x == p] or [0.0])
        print(f"{s.datum} Yachad Eigenständigkeit {v:.1f} (Bindung {b:.3f}, beste Wahl {BU.beste_wahl(s, p):.0f}, Chef {ch['name'] if ch else '-'} {ch['typ'] if ch else ''}), "
              f"Kosten {BU.WAHLKAMPF_KOSTEN * (2 if f_.get('konto', 0.0) - f_.get('schuld', 0.0) < 0 else 1)}, Konto {f_.get('konto', 0.0):.0f} Schuld {f_.get('schuld', 0.0):.0f}", flush=True)
    return v
BU.eigenstaendigkeit = eig
os.environ.setdefault("VERLAUF_ORDNER", "/tmp/probe_yachad")
os.makedirs(os.environ["VERLAUF_ORDNER"], exist_ok=True)
import lauf
lauf.main(sw)
