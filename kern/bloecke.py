"""Lager nach Regierung und Herausforderer, für die Nachrichten und den Wahlabend (51, 182, 341). Liest nur, ändert nichts am Spiel."""
from . import waehler as W, kommunal as KM, buendnis as BU, regierung as RG
V = RG._V
def lager(s, an=None, listen=None):
    """({Liste: rechts, links oder ohne}, Herausforderer). Am Wahltag mit dem Ergebnis an und den angetretenen Listen"""
    r = s.regierung or {}; an = an or getattr(s, "umfrage_echt", None) or getattr(s, "umfrage_anteile", None) or {}
    listen = listen or getattr(s, "listen", None) or W._START_LISTEN; reg = set()
    for f in list(r.get("koalition") or ()) + list(r.get("tolerierer") or ()): reg |= set(V.MITGLIEDER.get(f, [V.HAUPT.get(f)]))
    aus = {}; rest = []
    for L, ps in listen.items():
        if all(p in BU.RUHEND for p in ps): continue
        if ps[0] in reg: aus[L] = "rechts"
        else: rest.append(L)
    rest.sort(key=lambda L: -float(an.get(L, 0.0)))
    def kann(a, b):
        try: return KM.bw(listen[a][0], listen[b][0]) > -60 and KM.bw(listen[b][0], listen[a][0]) > -60   # dieselbe Grenze wie bei den Koalitionen
        except Exception: return False
    # 341 (Pascal, 1. Januar 2027, Regel aus 51) Es gelten dieselben Lager wie für die Wähler im Wahlmodell. Zum Herausforderer gehört, wer ihm
    # politisch näher steht als dem Regierungschef. Haredim und arabische Listen stehen für sich, eine Klientelpartei zählt nur dazu, wenn
    # beide gut miteinander können. Vorher reichte es, sich nicht zu hassen, 2015 standen so Haredim und Araber beim Herausforderer
    lag = W.AMT_LAGER
    kopf = next((L for L in rest if L in lag), None) or next((L for L in rest if any(M != L and kann(L, M) for M in rest)), rest[0] if rest else None)
    def dazu(L):
        if L in lag and kopf in lag: return lag[L] == lag[kopf]
        if kopf not in lag: return kann(L, kopf)
        try: return listen[L][0] in W._mm.KLIENTEL and min(KM.bw(listen[L][0], listen[kopf][0]), KM.bw(listen[kopf][0], listen[L][0])) >= 50
        except Exception: return False
    for L in rest: aus[L] = "links" if L == kopf or kopf and dazu(L) else "ohne"
    return aus, kopf
