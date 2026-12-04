#!/usr/bin/env python3
"""Tiny local server that saves POSTed PNG data-URLs into press/ (used to capture store screenshots)."""
import base64, os, re
from http.server import BaseHTTPRequestHandler, HTTPServer
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'press')
class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Headers', '*')
    def do_OPTIONS(self): self.send_response(204); self._cors(); self.end_headers()
    def do_POST(self):
        name = re.sub(r'[^a-z0-9_-]', '', self.path.strip('/').lower()) or 'shot'
        body = self.rfile.read(int(self.headers['Content-Length'])).decode()
        data = base64.b64decode(body.split(',', 1)[1])
        with open(os.path.join(OUT, name + '.png'), 'wb') as f: f.write(data)
        self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b'ok')
    def log_message(self, *a): pass
os.makedirs(OUT, exist_ok=True)
HTTPServer(('127.0.0.1', 5181), H).serve_forever()
