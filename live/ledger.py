#!/usr/bin/env python3
"""タスクコックピット（案1 台帳）の実データ。gui-runner のジョブとセイ受付の依頼を読んで台帳の行にする。
python3 ledger.py で JSON を標準出力（自己チェックは python3 ledger.py --test）。"""
import json, re, sys, time
from pathlib import Path

H = Path.home()
GR = H / 'gui-runner'
MU = H / '.muse-launcher'
DAYS = 3  # 完了・失敗はこの日数ぶんだけ見せる。待ち・実行中・判断待ちは7日まで残す
URL = re.compile(r'https?://[^\s)）」』>"\'`、。]+')
GOOD = re.compile(r'yukitchy\.github\.io|claude\.ai/(artifact|public)|100\.\d+\.\d+\.\d+|workers\.dev|pages\.dev')
# ponytail: 判断待ちは最終報告の文言で推定。誤判定が多ければ報告側に「要判断:」の定型行を足して厳密にする
NOISE = re.compile(r'やっとく|ムダ金|片付け|SessionEnd|Permission allow|^EXIT:|^\s*【[^】]*】\s*$')
ASK = re.compile(r'ユウキの判断|判断待ち|要判断|GO待ち|承認待ち|返事待ち|選んでください|番号で選|どれにしますか|ご判断|確認をお願い')
FAILTXT = re.compile(r'usage limit|Credit balance|API Error|rate_limit')


GENERIC = re.compile(r'(修正|改修|対応|変更|1点だけ|承認|直接処理すること|直接実装すること|直接引き継ぎます|追加指示)$')


def staff_map():
    """各社員の部屋の CLAUDE.md「担当リポジトリ」からリポジトリ→社員名の対応を作る"""
    m = {}
    for c in (H / '社員').glob('*/CLAUDE.md'):
        who = re.sub(r'^.*?([ァ-ヶー]+)\)$', r'\1', c.parent.name)
        for p in re.findall(r'^- (/Users/\S+)', c.read_text('utf-8', 'ignore'), re.M):
            m[p.rstrip('/')] = who
    return m


STAFF = staff_map()


def owner(cwd):
    orig = cwd
    if '/社員/' in cwd:
        return re.sub(r'^.*?([ァ-ヶー]+)[)）]?$', r'\1', cwd.split('/社員/')[1].split('/')[0])
    if cwd.rstrip('/') == str(H):
        return 'セイ'
    while cwd.count('/') > 2:
        if cwd in STAFF:
            return STAFF[cwd]
        cwd = cwd.rsplit('/', 1)[0]
    return orig.rstrip('/').rsplit('/', 1)[-1]  # 部屋の担当表に無いフォルダはフォルダ名をそのまま出す


def fill(title, rest):
    """中身の無いタイトル（「〜の修正」「承認」など）を本文の最初の行で補う"""
    if (len(title) < 16 or GENERIC.search(title)) and rest:
        return short((title + '：' if len(title) > 5 and not GENERIC.search(title) else '') + rest[0].lstrip('-・ 【'), 60)
    return title


def tail(p, n=2500):
    try:
        b = p.read_bytes()
        return b[-n:].decode('utf-8', 'ignore')
    except OSError:
        return ''


def short(s, n=44):
    s = URL.sub('', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = s.split('。')[0] if '。' in s.strip('。') else s
    s = re.sub(r'（[^（）]*）|\([^()]*\)', '', s)          # 括弧の補足とURLを落とす
    s = URL.sub('', s)
    s = re.sub(r'(を|の)?(本実装を?)?(進めて|実施して|作って|出して|直して|して)?(ください|下さい)[。．]?$|です[。．]?$', lambda m: 'の本実装' if m.group(2) else '', s.strip())
    s = re.sub(r'\s+', ' ', s).strip(' 。、：:').lstrip('-・▶🔗*> ').strip()
    return s if len(s) <= n else s[:n - 1] + '…'


def link(*texts):
    for t in texts:
        us = [u.rstrip('.,;') for u in URL.findall(t) if GOOD.search(u)]
        if us:
            u = us[-1]
            lab = '見比べボード' if 'github.io' in u and re.search(r'-0\d/?$', u) else 'ページ' if 'github.io' in u else '画面' if re.search(r'100\.\d', u) else '開く'
            return u, lab
    return None, None


def stamp(t):
    return time.strftime('%m/%d %H:%M', time.localtime(t)).lstrip('0')


def gui_jobs():
    rows = []
    dirs = [(GR / 'queue', False), (GR / 'done', True), (GR / 'hold', False)]
    for lane in sorted(GR.glob('lane*')):
        dirs += [(lane / 'queue', False), (lane / 'done', True)]
    live = {f.stem for d, done in dirs if not done for f in d.glob('*.job')}
    for d, done in dirs:
        for f in d.glob('*.job'):
            if done and f.stem in live:
                continue                          # 再投入されて queue に戻った番号は古い done を捨てる（ログを共有するので失敗に誤判定する）
            lines = f.read_text('utf-8', 'ignore').split('\n')
            if len(lines) < 3:
                continue
            cwd, logp, instr = lines[0], Path(lines[1]), '\n'.join(lines[2:])
            body = [l for l in instr.split('\n') if l.strip()]
            first = body[0] if body else f.stem
            m = re.match(r'あなたは(\S+?)（[^）]*）です。?(.*)', first)
            who = re.sub(r'^.*?([ァ-ヶー]+)$', r'\1', m.group(1)) if m else owner(cwd)
            title = short((m.group(2) if m and m.group(2).strip() else first).replace('【', '').replace('】', '：'))
            rest = [l for l in body[1:] if not NOISE.search(l)]
            if (len(title) < 16 or re.search(r'(修正|改修|対応|変更|1点だけ)$', title)) and rest:   # 「〜の修正です」など中身の無い1行目は本文の最初の行で補う
                title = short((title + '：' if len(title) > 5 else '') + rest[0].lstrip('-・ '), 60)
            raw = tail(logp)
            lg = '\n'.join(l for l in raw.split('\n') if not NOISE.search(l))
            mt = (logp if logp.exists() else f).stat().st_mtime
            if 'EXIT:' in raw:
                code = re.findall(r'EXIT:(\d+)', raw)[-1]
                st = 'fail' if code != '0' or FAILTXT.search(lg[-600:]) else 'ask' if ASK.search(lg[-1500:]) else 'done'
            elif done:
                st = 'fail'                       # done に移ったのにログが無い/途中
            elif logp.exists() and time.time() - mt < 3 * 3600:
                st = 'run'
            elif logp.exists():
                st = 'fail'                       # 3時間ログが動かない＝止まった
            else:
                st = 'hold' if d.name == 'hold' else 'wait'
            u, lab = link(lg[-1500:]) if st != 'wait' else (None, None)
            if not u:
                u, lab = link(instr)
                lab = lab and '関連' + lab
            last = [l for l in lg.strip().split('\n') if l.strip() and 'EXIT:' not in l]
            sub = f.stat().st_mtime               # 投入=ジョブファイルの時刻（runner の mv では変わらない）
            end = mt if 'EXIT:' in raw and st in ('done', 'ask', 'fail') else None   # 終了=EXIT を書いた時点のログ時刻
            rows.append(dict(n=f.stem, id=f.stem, title=title,
                             desc=short(last[-1], 80) if last and st in ('done', 'ask', 'fail') else short(rest[1] if len(rest) > 1 else '', 80),
                             st='wait' if st == 'hold' else st, who=who, t=mt, at=stamp(sub), end=end and stamp(end), link=u, ll=lab))
    return rows


def sei_reqs():
    rows = []
    seen = set()
    for f in sorted(MU.glob('queue/*.req*')):
        n = f.name.split('.')[0]
        if f.name.endswith('.bad') or not n.isdigit() or n in seen:
            continue
        seen.add(n)
        raw = f.read_text('utf-8', 'ignore')
        try:
            instr = json.loads(raw).get('instruction', '')
        except ValueError:
            instr = raw
        first = next((l for l in instr.split('\n') if l.strip()), '')
        title = fill(short(re.sub(r'^【[^】]*】', '', first)), [l for l in instr.split('\n')[1:] if l.strip() and not NOISE.search(l)]) or '（指示文なし）'
        ex, lg = MU / f'results/{n}.exit', MU / f'results/{n}.log'
        lt = '\n'.join(l for l in tail(lg).split('\n') if not NOISE.search(l))
        mt = max((p.stat().st_mtime for p in (ex, lg, f) if p.exists()))
        if ex.exists():
            st = 'fail' if ex.read_text().strip() != '0' else 'ask' if ASK.search(lt[-1500:]) else 'done'
        elif lg.exists():
            st = 'run' if time.time() - mt < 3 * 3600 else 'fail'
        else:
            st = 'wait'
        to = re.search(r'gui-runner\s*(\d+)', instr)
        u, lab = link(lt[-1500:], instr)
        last = [l for l in lt.strip().split('\n') if l.strip()]
        end = stamp(ex.stat().st_mtime) if ex.exists() else None   # 終了=.exit を書いた時刻
        rows.append(dict(n='受付' + n, id='s' + n, title=title, desc=short(last[-1], 80) if last else '',
                         st=st, who='セイ', t=mt, at=stamp(f.stat().st_mtime), end=end, link=u, ll=lab, to=int(to.group(1)) if to else None))
    return rows


def build():
    now = time.time()
    g = {}
    for r in sorted(gui_jobs(), key=lambda r: r['t']):  # 同じ番号が queue と done の両方にあれば新しい方
        g[r['id']] = r
    rows = [r for r in list(g.values()) + sei_reqs()
            if now - r['t'] < (7 if r['st'] in ('wait', 'run') else DAYS) * 86400]
    rows.sort(key=lambda r: -r['t'])
    return dict(at=stamp(now), gen=int(now), tasks=rows)


def test():
    assert short('タスクコックピットの本実装を進めてください。') == 'タスクコックピットの本実装', short('タスクコックピットの本実装を進めてください。')
    assert short('Sick Guide Japan（旧名、https://x.io/a）の削除') == 'Sick Guide Japanの削除'
    assert link('see https://yukitchy.github.io/mina-x-01/ ok')[1] == '見比べボード'
    assert owner(str(H / '社員/デザイン(赤瀬ミナ)')) == 'ミナ'
    assert fill('ユウキ承認', ['送ってよい']) == '送ってよい'
    d = build()
    assert d['tasks'] and all(r['title'] for r in d['tasks'])
    assert all(not r['end'] for r in d['tasks'] if r['st'] in ('wait', 'run')), '待ち・実行中に終了時刻'
    assert any(r['end'] for r in d['tasks'] if r['st'] == 'done'), '完了に終了時刻が1件もない'
    print('ok', len(d['tasks']))


if __name__ == '__main__':
    test() if '--test' in sys.argv else print(json.dumps(build(), ensure_ascii=False))
