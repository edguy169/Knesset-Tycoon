"""Wählt je Teil das Echte aus kern, sonst die Attrappe. So wird die Attrappe Stück für Stück ersetzt, ohne dass sich hier etwas ändert."""
from . import attrappe
try: from kern.api import Partie; API_ECHT = True
except ImportError: Partie = attrappe.Partie; API_ECHT = False
try: from kern.speichern import sichern, laden, liste; SPEICHERN_ECHT = True
except ImportError: sichern, laden, liste = attrappe.sichern, attrappe.laden, attrappe.liste; SPEICHERN_ECHT = False
try: from kern import statistik as STATISTIK
except ImportError: STATISTIK = None
try: from kern import editor as EDITOR
except ImportError: EDITOR = None
