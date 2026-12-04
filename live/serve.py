#!/usr/bin/env python3
"""タスクコックピット配信。http://<m2>:4320/t-<token>/ でページ、data.json は開くたびに実フォルダから作り直す（30秒キャッシュ）。
Tailscale 内・秘密パスのみ。launchd jp.yuuki.task-cockpit で常駐。"""
import json, secrets, sys, time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ledger  # noqa: E402

TOK_F = HERE / 'token.txt'
if not TOK_F.exists():
    TOK_F.write_text(secrets.token_hex(6))
P = '/t-' + TOK_F.read_text().strip() + '/'
FILES = {'': HERE / 'index.html', 'index.html': HERE / 'index.html',
         'base.css': HERE.parent / 'base.css', 'favicon.svg': HERE.parent / 'favicon.svg',
         'sp.css': HERE / 'sp.css', 'sp.js': HERE / 'sp.js'}
TYPES = {'.js': 'text/javascript; charset=utf-8', '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.svg': 'image/svg+xml', '.json': 'application/json; charset=utf-8'}
cache = [0, b'']


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?')[0]
        if not path.startswith(P):
            return self.send_error(404)
        name = path[len(P):]
        if name == 'data.json':
            if time.time() - cache[0] > 30:
                cache[:] = [time.time(), json.dumps(ledger.build(), ensure_ascii=False).encode()]
            body, ext = cache[1], '.json'
        elif name in FILES:
            body, ext = FILES[name].read_bytes(), FILES[name].suffix
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type', TYPES[ext])
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Robots-Tag', 'noindex')
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    print('serving', P, flush=True)
    ThreadingHTTPServer(('0.0.0.0', 4320), H).serve_forever()
