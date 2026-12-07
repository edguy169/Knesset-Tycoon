"""156 (BF, von Pascal entschieden). Regulärer Termin der Knessetwahl nach dem Grundgesetz, die Knesset. Paragraf 9, gewählt wird am
dritten Dienstag des Monats Cheschwan des Jahres, in dem die Wahlperiode endet, war das Jahr davor ein Schaltjahr, am ersten Dienstag.
Paragraf 36, nach einer vorgezogenen Wahl läuft die Wahlperiode bis zum Cheschwan nach vier Jahren. Gezählt wird in jüdischen Jahren
(Ü, die 2015 gewählte Knesset hätte am 5. November 2019 geendet, die am 1. November 2022 gewählte endet am 27. Oktober 2026)."""
import datetime

def _schalt(j): return (7 * j + 1) % 19 < 7
def _tage_bis(j):
    """Tage vom Beginn der Zählung bis zum Neujahr des jüdischen Jahres j (Rechnung mit Molad und den vier Verschiebungen)."""
    m = (235 * ((j - 1) // 19)) + 12 * ((j - 1) % 19) + (7 * ((j - 1) % 19) + 1) // 19
    teile = 204 + 793 * (m % 1080); std = 5 + 12 * m + 793 * (m // 1080) + teile // 1080
    tag = 1 + 29 * m + std // 24; rest = 1080 * (std % 24) + teile % 1080
    if rest >= 19440 or (tag % 7 == 2 and rest >= 9924 and not _schalt(j)) or (tag % 7 == 1 and rest >= 16789 and _schalt(j - 1)): tag += 1
    if tag % 7 in (0, 3, 5): tag += 1
    return tag
_ANKER = (5775, datetime.date(2014, 9, 25))   # (Ü) Neujahr 5775
def neujahr(j): return _ANKER[1] + datetime.timedelta(days=_tage_bis(j) - _tage_bis(_ANKER[0]))
def juedisches_jahr(d):
    j = d.year + 3760
    while neujahr(j + 1) <= d: j += 1
    while neujahr(j) > d: j -= 1
    return j
def wahl_dienstag(j):
    """Wahltag im Cheschwan des jüdischen Jahres j. Der Tischri hat immer 30 Tage, der 1. Cheschwan ist Neujahr plus 30."""
    c = neujahr(j) + datetime.timedelta(days=30)
    erster = c + datetime.timedelta(days=(1 - c.weekday()) % 7)   # Dienstag ist Wochentag 1
    return erster if _schalt(j - 1) else erster + datetime.timedelta(days=14)
def regulaerer_termin(wahltag):
    """Nächster regulärer Wahltag nach einer Wahl am wahltag. Vier jüdische Jahre nach dem Wahltag (S, auf den Tag im Jahr genau statt
    auf Monat und Tag), dann der Wahltag im Cheschwan, der nicht davor liegt."""
    j = juedisches_jahr(wahltag); ende = neujahr(j + 4) + (wahltag - neujahr(j))
    k = j + 4
    while wahl_dienstag(k) < ende - datetime.timedelta(days=14): k += 1   # zwei Wochen Spiel, das Spiel zählt Wochen ab Montag
    return wahl_dienstag(k)
