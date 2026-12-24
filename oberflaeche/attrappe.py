"""Attrappe für kern/api.py und kern/speichern.py mit denselben Klassen und Funktionen, auf einem echten Spielstand aus kern.spiel.
Der Computer führt hier noch alle Parteien. Jede Aktion eines Spielers meldet ehrlich "noch_nicht_gebaut"."""
from kern import spiel

class Partie:
    def __init__(self): self.s = None; self.spieler = []; self.am_zug = None; self.optionen = {}
    @classmethod
    def neu(cls, startwert, spieler, optionen=None):
        p = cls(); p.optionen = {"ereignisse": "historisch", "kommunal": "ein_tag", "sprache": "de", **(optionen or {})}
        p.s = spiel.neues_spiel(startwert)
        for i, x in enumerate(spieler or []):
            if "gruendung" in x: raise NotImplementedError("noch_nicht_gebaut")
            p.spieler.append({"nr": i, "partei": x["partei"], "name": f"Spieler {i + 1}"})
        p.am_zug = 0 if p.spieler else None
        return p
    def aktionen(self, bereich=None): return []
    def pruefen(self, name, **parameter): return {"ok": False, "grund": "noch_nicht_gebaut", "preis": None, "farbe": None, "folgen": {}}
    def ausfuehren(self, name, **parameter): return {"ok": False, "grund": "noch_nicht_gebaut", "ergebnis": None}
    def fragen(self): return []
    def antworten(self, frage_id, antwort, **parameter): return {"ok": False, "grund": "noch_nicht_gebaut"}
    def zug_beenden(self):
        if self.spieler and self.am_zug < len(self.spieler) - 1:
            self.am_zug += 1
            return {"woche_gerechnet": False, "am_zug": self.am_zug, "meldungen": [], "fragen": 0, "ende": None}
        n = len(self.s.chronik); spiel.woche(self.s); self.am_zug = 0 if self.spieler else None
        return {"woche_gerechnet": True, "am_zug": self.am_zug, "meldungen": self.s.chronik[n:], "fragen": 0, "ende": None}

def sichern(partie, pfad, titel=""): raise NotImplementedError("noch_nicht_gebaut")
def laden(pfad): raise NotImplementedError("noch_nicht_gebaut")
def liste(ordner): return []
