#!/usr/bin/env python3
"""Local helper for trailer capture: serves tools/trailer_bot.js and saves POSTed WebM clips and PNG data-URLs into trailer/raw/."""
import base64, os, re
from http.server import BaseHTTPRequestHandler, HTTPServer
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'trailer', 'raw')
BOT = os.path.join(ROOT, 'tools', 'trailer_bot.js')
class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Headers', '*')
    def do_OPTIONS(self): self.send_response(204); self._cors(); self.end_headers()
    def do_GET(self):
        with open(BOT, 'rb') as f: data = f.read()
        self.send_response(200); self._cors(); self.send_header('Content-Type', 'text/javascript'); self.end_headers(); self.wfile.write(data)
    def do_POST(self):
        name = re.sub(r'[^a-z0-9_-]', '', self.path.strip('/').lower()) or 'clip'
        data = self.rfile.read(int(self.headers['Content-Length']))
        ext = '.webm'
        if data.startswith(b'data:image/png;base64,'): data = base64.b64decode(data.split(b',', 1)[1]); ext = '.png'
        with open(os.path.join(OUT, name + ext), 'wb') as f: f.write(data)
        self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b'ok')
    def log_message(self, *a): pass
os.makedirs(OUT, exist_ok=True)
HTTPServer(('127.0.0.1', 5183), H).serve_forever()
