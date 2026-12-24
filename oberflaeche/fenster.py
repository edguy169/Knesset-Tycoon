"""Öffnet das Spiel in einem eigenen Fenster (pywebview). Die Seiten rufen Python über die js_api der Brücke."""
import os
from .bruecke import Bruecke, HIER
def oeffne():
    import webview
    b = Bruecke()
    b._fenster = webview.create_window("Knesset-Tycoon", os.path.join(HIER, "web", "index.html") + "?fenster=1", js_api=b, width=1440, height=900, min_size=(1280, 720), background_color="#FFFFFF", text_select=False)
    webview.start(http_server=True, private_mode=True)
