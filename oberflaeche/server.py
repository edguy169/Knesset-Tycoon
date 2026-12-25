"""Kleiner lokaler Server. Das Fenster holt nur die Dateien der Seiten von hier (bruecke None), /api gibt es allein zum Testen. Chrome bekommt dieselben Seiten wie das Fenster, /api/<name> ruft dieselbe Brücke.
python3 -m oberflaeche.server [Port] [Wochen] [Partei]"""
import http.server, json, os, posixpath, urllib.parse, sys, threading, traceback, warnings
from .bruecke import Bruecke, HIER
ARTEN = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".woff2": "font/woff2", ".txt": "text/plain; charset=utf-8", ".svg": "image/svg+xml"}
def starte(bruecke, port=0):
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def end_headers(self): self.send_header("Cache-Control", "no-store"); super().end_headers()
        def do_GET(self):
            if self.path == "/favicon.ico": self.send_response(204); self.end_headers(); return
            teile = posixpath.normpath("/" + urllib.parse.unquote(self.path.split("?")[0])).strip("/").split("/"); art = ARTEN.get(os.path.splitext(teile[-1])[1])
            if art is None or any(x == ".." or "\\" in x or ":" in x for x in teile): self.send_error(404); return
            try:
                with open(os.path.join(HIER, "web", *teile), "rb") as f: y = f.read()
            except OSError: self.send_error(404); return
            self.send_response(200); self.send_header("Content-Type", art); self.send_header("Content-Length", str(len(y))); self.end_headers(); self.wfile.write(y)
        def do_POST(self):
            if bruecke is None: self.send_error(404); return
            eigen = "127.0.0.1:%d" % self.server.server_address[1]   # nur die eigene Seite darf rufen, keine fremde aus demselben Browser
            if self.headers.get("Host") != eigen or self.headers.get("Origin") not in (None, "http://" + eigen): self.send_error(403); return
            fn = self.path.rsplit("/", 1)[-1]; a = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or "[]")
            if fn.startswith("_") or not callable(getattr(bruecke, fn, None)): self.send_error(404); return
            try: x, st = json.dumps(getattr(bruecke, fn)(*a), ensure_ascii=False, allow_nan=False), 200
            except Exception: x, st = traceback.format_exc(), 500; sys.stderr.write(x)
            y = x.encode(); self.send_response(st); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(y))); self.end_headers(); self.wfile.write(y)
    sv = http.server.ThreadingHTTPServer(("127.0.0.1", port), H); threading.Thread(target=sv.serve_forever, daemon=True).start(); return sv
if __name__ == "__main__":
    warnings.filterwarnings("ignore")
    b = Bruecke()
    if len(sys.argv) > 2:
        b.neu([{"partei": sys.argv[3] if len(sys.argv) > 3 else "Yesh Atid"}], {"startwert": 1})
        from kern import spiel; from .bruecke import mitschrift
        for _ in range(int(sys.argv[2])): spiel.woche(b._p.s); mitschrift(b._p)
    sv = starte(b, int(sys.argv[1]) if len(sys.argv) > 1 else 8765); print("http://127.0.0.1:%d/index.html" % sv.server_address[1], flush=True); threading.Event().wait()
