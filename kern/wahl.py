"""Knesset-Wahlsystem (Konzept v322): Hürde 3,25 %, Bader-Ofer, Stimmteilungsabkommen."""
from .sitze import bader_ofer

HUERDE = 0.0325

def knessetwahl(anteile, andere_anteil, abkommen=(), sitze=120, huerde=HUERDE):
    """anteile: Liste -> Anteil an den Stimmen der Listen im Modell (Summe 1).
    andere_anteil: Anteil der Stimmen für Listen außerhalb des Modells an allen gültigen Stimmen."""
    stimmen = {L: a * (1 - andere_anteil) for L, a in anteile.items()}
    return bader_ofer(stimmen, andere_anteil, threshold=huerde, seats=sitze, agreements=abkommen)
