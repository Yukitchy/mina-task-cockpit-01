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
         'sp.css': HERE / 'sp.css', 'sp.js': HERE / 'sp.js',
         **{f'logo/{p.name}': p for p in (HERE / 'logo').glob('*.png')}}  # ロゴ正本 mina-tekipaki-logo-01/seihon の写し
TYPES = {'.js': 'text/javascript; charset=utf-8', '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json; charset=utf-8'}
cache = [0, b'']


def retry_failed():
    """失敗を全部キューへ戻す。gui-runner=job を ~/gui-runner/queue へ（runner.sh が拾う）、受付=N.req.done を N.req.json へ（sei-bridge が拾う）。
    古いログ・結果は .prev-<時刻> に退避（残すと台帳がまた失敗と判定する）。戻した件数を返す"""
    tag, n = time.strftime('.prev-%m%d%H%M'), 0
    q = ledger.GR / 'queue'
    for r in ledger.build()['tasks']:
        if r['st'] != 'fail':
            continue
        if r['id'].startswith('s'):
            rid = r['id'][1:]
            src = ledger.MU / 'queue' / f'{rid}.req.done'
            if not src.exists():
                continue
            for ext in ('exit', 'log', 'verdict', 'diag'):
                f = ledger.MU / 'results' / f'{rid}.{ext}'
                if f.exists():
                    f.rename(f.with_name(f.name + tag))
            (ledger.MU / 'queue' / f'{rid}.req.json').write_bytes(src.read_bytes())
            n += 1
            continue
        jobs = [j for j in ledger.GR.glob(f'*/{r["id"]}.job') if j.parent.name == 'done'] + \
               [j for j in ledger.GR.glob(f'lane*/*/{r["id"]}.job')]
        if not jobs or (q / jobs[0].name).exists():
            continue                          # main queue にあるものは runner が拾う途中なので触らない
        log = Path(jobs[0].read_text('utf-8', 'ignore').split('\n')[1])
        if log.exists():
            log.rename(log.with_name(log.name + tag))
        jobs[0].rename(q / jobs[0].name)      # ponytail: mv は投入時刻(mtime)を保つ＝台帳の「投入」も元のまま
        n += 1
    cache[0] = 0
    return n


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

    def do_POST(self):
        if self.path.split('?')[0] != P + 'retry-failed':
            return self.send_error(404)
        body = json.dumps({'n': retry_failed()}).encode()
        self.send_response(200)
        self.send_header('Content-Type', TYPES['.json'])
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    print('serving', P, flush=True)
    ThreadingHTTPServer(('0.0.0.0', 4320), H).serve_forever()
