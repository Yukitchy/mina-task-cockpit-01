TOP='<div class="top"><div><h1>タスクコックピット</h1><small>12月3日 20:15 時点・<span id="cnt"></span>件・サンプル</small></div><div><div id="fd"></div><div id="miss" class="miss"></div></div></div>'
INIT="document.getElementById('fd').innerHTML=FIND;document.getElementById('cnt').textContent=TASKS.length;\n"
CNT="const C={};TASKS.forEach(t=>C[t.st]=(C[t.st]||0)+1);const KEYS=Object.keys(ST);\n"
CASES={}

# 1 台帳（表）
CASES[1]=('台帳',r'''
.w{max-width:1200px;margin:0 auto;padding:0 16px 48px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 14px}
.chips button{font:700 13px "Noto Sans JP";border:1.5px solid var(--ink);background:#fff;padding:6px 11px;cursor:pointer}
.chips button b{font-family:Archivo;margin-left:6px}.chips button.on{background:var(--ink);color:#fff}
table{width:100%;border-collapse:collapse;background:#fff;border:2px solid var(--ink)}
th{font:700 12px "Noto Sans JP";color:var(--mute);text-align:left;padding:10px 12px;border-bottom:2px solid var(--ink);background:var(--bg);position:sticky;top:0}
td{padding:12px;border-bottom:1px solid var(--line);vertical-align:top}
tr.g td{background:var(--bg);font:900 13px "Noto Sans JP";padding:8px 12px;border-bottom:1px solid var(--ink)}
td.n{width:96px;box-shadow:inset 5px 0 0 var(--c)}td.n .sei{margin:6px 0 0;display:inline-block}
td.t b{display:block;font-size:15px}td.t p{margin:2px 0 0;font-size:13px;color:var(--mute)}td.t .ch{display:block;margin-top:4px}
td.s{width:128px}td.w2{width:80px}td.a{width:64px;font:600 14px Archivo;color:var(--mute)}td.l{width:120px}
@media(max-width:760px){
 thead{display:none}table,tbody{display:block}
 tr{display:grid;grid-template-columns:62px auto 1fr;column-gap:10px;padding:12px 12px 12px 0;border-bottom:1px solid var(--line);box-shadow:inset 5px 0 0 var(--c)}
 tr.g{display:block;padding:0;box-shadow:none}tr.g td{display:block}
 td{padding:0;border:0;width:auto!important}td.n{grid-row:1/5;padding-left:14px;box-shadow:none}td.n .no{font-size:18px}
 td.s{margin-top:8px;display:flex;gap:8px;align-items:center}td.w2,td.a{display:inline;font-size:12px}
 td.t{grid-column:2/4}td.s{grid-column:2}td.w2{grid-column:3;margin:8px 0 0 8px!important;align-self:center}td.a{display:none}td.l{grid-column:2/4;margin-top:6px}
}''',
'<div class="w">'+TOP+'<div class="chips" id="chips"></div><table><thead><tr><th>番号</th><th>内容</th><th>状態</th><th>担当</th><th>投入</th><th>成果物</th></tr></thead><tbody id="tb"></tbody></table></div>',
INIT+CNT+r'''let f='all';
function draw(){let h='',last='';byStatus().filter(t=>f==='all'||t.st===f).forEach(t=>{if(t.st!==last){last=t.st;h+=`<tr class="g"><td colspan="6">${ST[t.st].l}　${C[t.st]}</td></tr>`}
h+=`<tr id="t-${t.n}" style="--c:var(--${t.st})"><td class="n">${num(t)}</td><td class="t"><b>${E(t.title)}</b><p>${E(t.desc)}</p>${chain(t)}</td><td class="s">${pill(t)}</td><td class="w2 who">${t.who}</td><td class="a">${t.at}</td><td class="l">${lnk(t)}</td></tr>`});tb.innerHTML=h;
chips.innerHTML=`<button data-f="all" class="${f==='all'?'on':''}">すべて<b>${TASKS.length}</b></button>`+KEYS.filter(k=>C[k]).map(k=>`<button data-f="${k}" class="${f===k?'on':''}">${ST[k].s}<b>${C[k]}</b></button>`).join('')}
chips.onclick=e=>{const b=e.target.closest('button');if(b){f=b.dataset.f;draw()}};window.reveal=()=>{if(f!=='all'){f='all';draw()}};draw();''')

# 2 札（カード）
CASES[2]=('札',r'''
.w{max-width:1240px;margin:0 auto;padding:0 16px 48px}
h2{font:900 16px "Noto Sans JP";margin:26px 0 10px;display:flex;align-items:center;gap:10px}h2 b{font:800 22px Archivo}
h2::after{content:"";flex:1;height:2px;background:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px}
.card{background:#fff;border:2px solid var(--ink);border-top:8px solid var(--c);padding:14px 16px 12px;display:flex;flex-direction:column;gap:6px}
.card .hd{display:flex;justify-content:space-between;align-items:flex-start}.card .no{font-size:40px;line-height:.9}
.card h3{font:900 17px/1.35 "Noto Sans JP";margin:4px 0 0}.card p{margin:0;font-size:13px;color:var(--mute)}
.card .ft{margin-top:auto;padding-top:10px;border-top:1px solid var(--line);display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.card .ft .lk{margin-left:auto}.at{font:600 13px Archivo;color:var(--mute)}
.ask .card{border-color:var(--ink);box-shadow:5px 5px 0 var(--ask)}
details summary{cursor:pointer;list-style:none}details summary::-webkit-details-marker{display:none}
details h2 span{font:700 12px "Noto Sans JP";color:var(--mute)}details[open] h2 span{display:none}
.done .card{border-top-width:4px}.done .card .no{font-size:28px;color:var(--mute)}
''',
'<div class="w">'+TOP+'<div id="out"></div></div>',
INIT+CNT+r'''const card=t=>`<div class="card" id="t-${t.n}" style="--c:var(--${t.st})"><div class="hd"><div>${num(t)}</div>${pill(t)}</div><h3>${E(t.title)}</h3><p>${E(t.desc)}</p>${chain(t)}<div class="ft"><span class="who">${t.who}（${WHO[t.who]}）</span><span class="at">${t.at}</span>${lnk(t)}</div></div>`;
out.innerHTML=KEYS.filter(k=>C[k]).map(k=>{const L=byStatus().filter(t=>t.st===k).map(card).join('');const h=`<h2>${ST[k].l} <b>${C[k]}</b>${k==='done'?'<span>押すと開く</span>':''}</h2>`;
return k==='done'?`<details class="done" id="dn"><summary>${h}</summary><div class="grid">${L}</div></details>`:`<section class="${k}">${h}<div class="grid">${L}</div></section>`}).join('');
window.reveal=t=>{if(t.st==='done')dn.open=true};''')

# 3 カンバン
CASES[3]=('カンバン',r'''
.w{padding:0 16px}.top{max-width:none}
.tabs{display:none}
.board{display:grid;grid-template-columns:repeat(5,minmax(230px,1fr));gap:10px;overflow-x:auto;padding-bottom:32px;align-items:start}
.col{background:#E9E5DD;border-top:5px solid var(--c);padding:10px 8px 8px;min-height:120px}
.col h2{font:900 14px "Noto Sans JP";margin:0 4px 10px;display:flex;justify-content:space-between}.col h2 b{font:800 18px Archivo}
.k{background:#fff;border:1.5px solid var(--ink);padding:10px 11px;margin-bottom:8px}
.k .r{display:flex;justify-content:space-between;align-items:center}.k .no{font-size:18px}
.k h3{font:700 14px/1.4 "Noto Sans JP";margin:6px 0 3px}.k p{margin:0;font-size:12px;color:var(--mute);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.k .lk,.k .ch{display:inline-block;margin-top:7px;font-size:12px}
.col.ask .k{box-shadow:3px 3px 0 var(--ask)}.col.fail .k{border-color:var(--fail)}
@media(max-width:760px){
 .tabs{display:flex;position:sticky;top:0;z-index:2;background:var(--bg);gap:4px;padding:6px 0 8px;overflow-x:auto}
 .tabs button{flex:0 0 auto;font:700 12px "Noto Sans JP";border:1.5px solid var(--ink);background:#fff;padding:7px 9px;border-bottom:4px solid var(--c);cursor:pointer}
 .tabs button b{font:800 14px Archivo;margin-left:4px}.tabs button.on{background:var(--ink);color:#fff}
 .board{grid-template-columns:repeat(5,86vw);scroll-snap-type:x mandatory;margin:0 -16px;padding:0 16px 32px;scroll-padding:16px;gap:10px}.col{scroll-snap-align:start}
 .top .find input{width:90px}
}''',
'<div class="w">'+TOP+'<div class="tabs" id="tabs"></div><div class="board" id="bd"></div></div>',
INIT+CNT+r'''const K=KEYS;bd.innerHTML=K.map(k=>`<div class="col ${k}" id="c-${k}" style="--c:var(--${k})"><h2>${ST[k].l}<b>${C[k]||0}</b></h2>${byStatus().filter(t=>t.st===k).map(t=>`<div class="k" id="t-${t.n}"><div class="r"><span>${num(t)}</span><span class="who">${t.who}・${t.at}</span></div><h3>${E(t.title)}</h3><p>${E(t.desc)}</p>${chain(t)} ${lnk(t)}</div>`).join('')||'<p class="who" style="margin:4px">なし</p>'}</div>`).join('');
tabs.innerHTML=K.map(k=>`<button data-k="${k}" style="--c:var(--${k})">${ST[k].s}<b>${C[k]||0}</b></button>`).join('');
const mark=k=>tabs.querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.k===k));mark('ask');
tabs.onclick=e=>{const b=e.target.closest('button');if(!b)return;bd.scrollTo({left:document.getElementById('c-'+b.dataset.k).offsetLeft-16,behavior:'smooth'});mark(b.dataset.k)};
bd.onscroll=()=>{const i=Math.round(bd.scrollLeft/(bd.children[0].offsetWidth+10));mark(K[Math.min(i,4)])};
window.reveal=t=>{bd.scrollTo({left:document.getElementById('c-'+t.st).offsetLeft-16});mark(t.st)};''')

# 4 タイムライン
CASES[4]=('時刻表',r'''
.w{max-width:820px;margin:0 auto;padding:0 16px 48px}
.pin{background:var(--ink);color:#fff;padding:12px 14px;margin-bottom:22px}
.pin h2{font:900 13px "Noto Sans JP";margin:0 0 8px;color:var(--ask)}
.pin a{display:flex;gap:10px;align-items:baseline;color:#fff;text-decoration:none;padding:6px 0;border-top:1px solid #3a3836}
.pin a .no{font-size:16px;color:var(--ask);min-width:56px}.pin a span{font-size:14px;font-weight:700}
.hr{font:800 13px "Noto Sans JP";color:var(--mute);margin:18px 0 6px 74px}
.now{display:flex;align-items:center;gap:8px;margin-left:58px;font:800 12px Archivo;color:var(--run)}.now::after{content:"";flex:1;height:2px;background:var(--run)}
.it{display:grid;grid-template-columns:52px 24px 1fr;gap:0 10px;position:relative}
.it::before{content:"";position:absolute;left:73px;top:0;bottom:0;width:2px;background:var(--line)}
.tm{font:700 14px Archivo;color:var(--mute);text-align:right;padding-top:14px;font-variant-numeric:tabular-nums}
.dot{width:24px;height:24px;border-radius:50%;background:var(--c);color:#fff;display:grid;place-items:center;font:900 12px Archivo;margin-top:12px;position:relative;z-index:1}
.wait .dot{background:#fff;color:var(--wait);box-shadow:inset 0 0 0 2px var(--wait)}.ask .dot{color:var(--ink)}
.bx{background:#fff;border:1.5px solid var(--ink);padding:10px 12px;margin:6px 0}
.bx .r{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.bx .no{font-size:17px}.bx .who{margin-left:auto}
.bx h3{font:700 15px/1.4 "Noto Sans JP";margin:5px 0 2px}.bx p{margin:0;font-size:13px;color:var(--mute)}.bx .lk{display:inline-block;margin-top:6px}
.done .bx{border-color:var(--line)}.done .bx h3{color:#4a4743}
@media(max-width:560px){.it{grid-template-columns:40px 20px 1fr;gap:0 8px}.it::before{left:57px}.dot{width:20px;height:20px;font-size:10px}.tm{font-size:12px}.hr{margin-left:56px}.now{margin-left:40px}.bx .who{margin-left:0}}
''',
'<div class="w">'+TOP+'<div id="pin" class="pin"></div><div id="tl"></div></div>',
INIT+r'''const A=TASKS.filter(t=>t.st==='ask'||t.st==='fail');
pin.innerHTML=`<h2>! あなたの手が要るもの ${A.length}件</h2>`+A.map(t=>`<a href="#t-${t.n}" onclick="event.preventDefault();go('${t.n}')"><span class="no">${typeof t.n==='number'?'#'+t.n:t.n}</span><span>${E(t.title)}</span></a>`).join('');
let h='<div class="now">いま 20:15</div>',hr='';[...TASKS].sort((a,b)=>b.at.localeCompare(a.at)).forEach(t=>{const H=t.at.slice(0,2);if(H!==hr){hr=H;h+=`<div class="hr">${+H}時台に投入</div>`}
h+=`<div class="it ${t.st}" style="--c:var(--${t.st})"><div class="tm">${t.at}</div><div class="dot">${ST[t.st].g}</div><div class="bx" id="t-${t.n}"><div class="r">${num(t)}${pill(t)}<span class="who">${t.who}</span></div><h3>${E(t.title)}</h3><p>${E(t.desc)}</p>${chain(t)} ${lnk(t)}</div></div>`});tl.innerHTML=h;''')

# 5 受信箱（スマホ特化）
CASES[5]=('受信箱',r'''
body{background:#E4E0D8}
.w{max-width:480px;margin:0 auto;background:var(--bg);min-height:100vh;padding:0 0 40px}
.hd{position:sticky;top:0;z-index:3;background:var(--ink);color:#fff;padding:14px 16px 14px}
.hd h1{font:900 15px "Noto Sans JP";margin:0 0 10px;display:flex;justify-content:space-between}.hd h1 small{font:500 12px "Noto Sans JP";color:#B9B4AB}
.big{display:flex;background:#fff;height:52px}.big input{flex:1;min-width:0;border:0;outline:0;font:800 24px Archivo,"Noto Sans JP";padding:0 14px}
.big button{border:0;background:var(--ask);font:900 14px "Noto Sans JP";padding:0 16px;cursor:pointer}
#res{margin:10px 0 0}.res{background:#fff;color:var(--ink);padding:12px 14px;border-left:6px solid var(--c)}.res .r{display:flex;justify-content:space-between;align-items:center}.res h3{margin:6px 0 2px;font:900 17px/1.35 "Noto Sans JP"}.res p{margin:0 0 6px;font-size:13px;color:var(--mute)}
.res.none{border-color:var(--fail);font-size:14px;font-weight:700}
.sum{display:grid;grid-template-columns:repeat(5,1fr);gap:1px;background:var(--line);border-bottom:2px solid var(--ink)}
.sum button{background:var(--bg);border:0;padding:10px 2px 8px;cursor:pointer;font:700 11px "Noto Sans JP";color:var(--mute);border-top:4px solid var(--c)}
.sum button b{display:block;font:800 24px/1.1 Archivo;color:var(--ink)}.sum button.on{background:#fff;color:var(--ink)}
.sec{font:900 13px "Noto Sans JP";padding:16px 16px 6px;display:flex;gap:6px}.sec b{font-family:Archivo}
.row{display:grid;grid-template-columns:34px 1fr 16px;gap:10px;align-items:center;background:#fff;padding:12px 14px 12px 12px;border-bottom:1px solid var(--line);cursor:pointer;-webkit-tap-highlight-color:transparent}
.g{width:34px;height:34px;border-radius:50%;background:var(--c);color:#fff;display:grid;place-items:center;font:900 15px Archivo}
.wait .g{background:#fff;color:var(--wait);box-shadow:inset 0 0 0 2px var(--wait)}.ask .g{color:var(--ink)}
.l1{display:flex;gap:8px;align-items:baseline;min-width:0}.l1 .no{font-size:17px;flex:none}.l1 span{font-weight:700;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.l2{font-size:12px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.row::after{content:"›";font:700 22px Archivo;color:var(--mute);grid-column:3;grid-row:1}.row.open::after{content:"‹";transform:rotate(-90deg)}
.more{display:none;grid-column:2/4;padding-top:8px;font-size:13px}.row.open .more{display:block}.row.open .l2{white-space:normal}
.more .m{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:6px}
''',
'''<div class="w"><div class="hd"><h1>タスクコックピット<small>20:15 時点・サンプル</small></h1><form class="big" onsubmit="event.preventDefault();look(this.q.value)"><input name="q" placeholder="番号を入れる 例 517" aria-label="番号" inputmode="text"><button>見る</button></form><div id="res"></div></div><div class="sum" id="sum"></div><div id="ls"></div></div>''',
CNT+r'''let f=null;
function look(q){const t=findTask(q);res.innerHTML=t?`<div class="res" style="--c:var(--${t.st})"><div class="r">${num(t)}${pill(t)}</div><h3>${E(t.title)}</h3><p>${E(t.desc)}</p><div class="m" style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><span class="who">${t.who}（${WHO[t.who]}）・${t.at}投入</span>${chain(t)}${lnk(t)}</div></div>`:`<div class="res none">「${E(q)}」は見つかりません</div>`}
function draw(){sum.innerHTML=KEYS.map(k=>`<button data-k="${k}" class="${f===k?'on':''}" style="--c:var(--${k})"><b>${C[k]||0}</b>${ST[k].s}</button>`).join('');
let h='',last='';byStatus().filter(t=>!f||t.st===f).forEach(t=>{if(t.st!==last){last=t.st;h+=`<div class="sec">${ST[t.st].l}<b>${C[t.st]}</b></div>`}
h+=`<div class="row ${t.st}" id="t-${t.n}" style="--c:var(--${t.st})"><div class="g">${ST[t.st].g}</div><div style="min-width:0"><div class="l1"><span class="no">${typeof t.n==='number'?'#'+t.n:E(t.n)}</span><span>${E(t.title)}</span></div><div class="l2">${E(t.desc)}</div></div><div class="more"><div class="m">${t.sei?`<span class="sei" style="margin:0">受付${t.sei}</span>`:''}<span class="who">${t.who}（${WHO[t.who]}）・${t.at}投入</span>${chain(t)}${lnk(t)}</div></div></div>`});ls.innerHTML=h}
sum.onclick=e=>{const b=e.target.closest('button');if(b){f=f===b.dataset.k?null:b.dataset.k;draw()}};
ls.onclick=e=>{if(e.target.closest('a'))return;const r=e.target.closest('.row');if(r)r.classList.toggle('open')};draw();
window.go=q=>{document.querySelector('.big input').value=q;look(q)};''')
