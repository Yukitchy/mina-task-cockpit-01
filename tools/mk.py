# 5案のHTMLを書き出す。python3 tools/mk.py（中身は tools/cases.py の CASES）
import os,sys;os.chdir(os.path.dirname(__file__)+"/..");sys.path.insert(0,'tools')
from cases import CASES
U='https://yukitchy.github.io/mina-task-cockpit-01/'
for n,(name,css,body,js) in CASES.items():
  os.makedirs(str(n),exist_ok=True)
  open(f'{n}/index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="icon" href="../favicon.svg">
<title>タスクコックピット 案{n} {name}</title><meta property="og:title" content="タスクコックピット 案{n}「{name}」"><meta property="og:description" content="番号だけの報告でも、何の仕事か・今どうなっているかが一目で分かる一覧（モック）"><meta property="og:type" content="website"><meta property="og:url" content="{U}{n}/"><meta property="og:image" content="{U}shots/{n}-og.jpg"><meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet"><link rel="stylesheet" href="../base.css"><style>{css}</style></head><body>
{body}
<script src="../data.js"></script><script>
const FIND=`<form class="find" onsubmit="event.preventDefault();go(this.q.value)"><input name="q" inputmode="text" placeholder="517" aria-label="番号で探す"><button>番号で探す</button></form>`;
function go(q){{const t=findTask(q),el=t&&document.getElementById('t-'+t.n);document.querySelectorAll('.hit').forEach(e=>e.classList.remove('hit'));const m=document.getElementById('miss');if(m)m.textContent=t?'':'「'+q+'」は見つかりません';if(!el)return;if(window.reveal)reveal(t,el);el.scrollIntoView({{behavior:'smooth',block:'center'}});el.classList.add('hit')}}
{js}
const q=new URLSearchParams(location.search).get('q');if(q)setTimeout(()=>go(q),300);
</script></body></html>''')
print('ok')
