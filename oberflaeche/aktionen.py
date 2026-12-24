"""Übersetzt die Knöpfe der Seiten in Aktionen aus kern/api.py. Ändert Teil 1 einen Namen, wird nur diese Tabelle angepasst."""
# Name in den Seiten -> (Name im Kern, {Feld der Seite: Feld im Kern})
TABELLE = {}
def kern(name, p, partie):
    n, felder = TABELLE.get(name, (name, {}))
    if callable(n): return n(p, partie)
    return n, {felder.get(k, k): v for k, v in p.items() if felder.get(k, k)}
def editor_sichern(editor, daten, ordner): return {"ok": False, "grund": "noch_nicht_gebaut"}
