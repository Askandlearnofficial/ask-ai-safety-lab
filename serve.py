"""Serve only the research pilot on loopback; no external model or original app access."""
import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
WEB = Path(__file__).resolve().parent / "web"
ALLOWED = {"/": "index.html", "/index.html": "index.html", "/style.css": "style.css", "/app.mjs": "app.mjs", "/core.mjs": "core.mjs", "/dataset.json": "dataset.json"}

class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript; charset=utf-8", ".json": "application/json; charset=utf-8"}
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)
    def send_head(self):
        parsed = urlsplit(self.path)
        if parsed.path not in ALLOWED:
            self.send_error(404)
            return None
        self.path = "/" + ALLOWED[parsed.path]
        return super().send_head()
    def end_headers(self):
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
    def log_message(self, *_args):
        pass

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    args=ap.parse_args()
    with ThreadingHTTPServer(("127.0.0.1",args.port),Handler) as server:
        print(f"ASK Safety Lab: http://127.0.0.1:{server.server_port}",flush=True)
        try: server.serve_forever()
        except KeyboardInterrupt: pass

if __name__=="__main__": main()
