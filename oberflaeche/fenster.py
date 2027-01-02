"""Öffnet das Spiel in einem eigenen Fenster (pywebview, unter Windows mit Edge WebView2). Die Seiten rufen Python über die js_api der Brücke,
die Dateien der Seiten kommen von einem Server, den nur dieser Rechner erreicht."""
import os
from .bruecke import Bruecke
from .server import starte
def oeffne():
    import webview
    if os.name == "nt":
        from webview.platforms import winforms
        if winforms.renderer != "edgechromium": raise RuntimeError("WebView2 fehlt")   # sonst nähme pywebview den alten Internet Explorer
    b = Bruecke(); sv = starte(None)
    b._fenster = webview.create_window("Knesset Tycoon Alpha 1.2.1", "http://127.0.0.1:%d/index.html?fenster=1" % sv.server_address[1], js_api=b, width=1440, height=900, min_size=(1280, 720), background_color="#FFFFFF")
    webview.start(private_mode=True); sv.shutdown()
