// スマホ幅の表示（見比べボード mina-task-cockpit-sp-01 の core.js をそのまま移植。案2「カードの段を決める」）。data は spLoad(d) で差し替え
(()=>{
// 案2「カードの段を決める」の row（mina-task-cockpit-sp-01/2/index.html の window.V そのまま）
const V={row:t=>`<button class="sum" aria-expanded="false"><span class="l1"><span class="n tab">${E(no(t))}</span>${pill(t)}<span class="who">${E(t.who)}</span><span class="tm tab">${tm(t.at)}${t.end?` → ${tm(t.end)}`:''}</span></span><span class="tt">${E(t.title)}</span></button><div class="l3"><span class="ds">${E(t.desc)}</span>${chain(t)}${lnk(t)}</div>`};
const ST={ask:{l:'あなたの判断待ち',s:'判断待ち',g:'!',o:0},fail:{l:'失敗',s:'失敗',g:'×',o:1},run:{l:'実行中',s:'実行中',g:'●',o:2},wait:{l:'キュー待ち',s:'待ち',g:'○',o:3},done:{l:'完了',s:'完了',g:'✓',o:4}};
let D,TASKS,TODAY,C={},sorted=[];
const E=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const tm=s=>!s?'—':s.slice(0,5)===TODAY?s.slice(6):s.slice(0,5);       // 今日なら時刻だけ、前の日なら日付だけ
const no=t=>/^\d/.test(t.n)?'#'+t.n:String(t.n);
const g=t=>`<span class="g" aria-hidden="true">${ST[t.st].g}</span>`;
const pill=t=>`<span class="pill"><i style="font-style:normal">${ST[t.st].g}</i>${ST[t.st].s}</span>`;
const lnk=(t,c='')=>t.link?`<a class="lk ${c}" href="${E(t.link)}" target="_blank" rel="noopener"><u>${E(t.ll||'開く')}</u>&nbsp;→</a>`:'';
const chain=t=>t.to?`<span class="ch">続きは #${E(t.to)}</span>`:'';
const endl=t=>t.st==='fail'?'失敗':'完了';
const det=t=>`<div class="det"><p class="ft">${E(t.title)}</p>${t.desc?`<p class="ds">${E(t.desc)}</p>`:''}<dl><dt>状態</dt><dd>${ST[t.st].l}</dd><dt>担当</dt><dd>${E(t.who)||'—'}</dd><dt>投入</dt><dd class="tab">${E(t.at)||'—'}</dd><dt>${endl(t)}</dt><dd class="tab">${E(t.end)||'—'}</dd>${t.to?`<dt>続き</dt><dd>${chain(t)}</dd>`:''}<dt class="lr">成果物</dt><dd class="lr">${lnk(t)||'なし'}</dd></dl></div>`;
let f='all';
document.body.insertAdjacentHTML('afterbegin',`<header id="hd"><div class="r1"><div><h1><img class="logo" src="logo/tekipaki-lockup-en-1204.png" alt="tekipaki" width="1301" height="400"></h1><small><span class="tab" id="spat"></span> 時点・<span id="spn"></span>件</small></div><form class="find" role="search"><input name="q" placeholder="517" aria-label="番号で探す" autocomplete="off"><button>番号で<br>探す</button></form></div><div id="miss" role="status"></div><nav class="seg" aria-label="絞り込み"></nav></header><main id="ls"></main>`);
const seg=document.querySelector('.seg'),ls=document.getElementById('ls'),miss=document.getElementById('miss');
function draw(){
 seg.innerHTML=[['all','すべて',TASKS.length],...Object.keys(ST).map(k=>[k,ST[k].s,C[k]||0])].map(([k,s,n])=>`<button type="button" data-f="${k}" aria-pressed="${f===k}" ${n?'':'disabled'} style="${k!=='all'?`--c:var(--${k})`:''}"><b>${n}</b><span>${s}</span></button>`).join('');
 const arr=sorted.filter(t=>f==='all'||t.st===f);
 if(V.list){ls.innerHTML=V.list(arr);}else{let h='',last='';arr.forEach(t=>{if(t.st!==last){last=t.st;h+=V.group?V.group(t.st,C[t.st]):`<h2 class="gh" style="--c:var(--${t.st})"><span class="g">${ST[t.st].g}</span>${ST[t.st].l}<i>${C[t.st]}</i>${t.st==='fail'?RB(C[t.st]):''}</h2>`}h+=wrap(t)});ls.innerHTML=h}
 document.documentElement.style.setProperty('--hh',document.getElementById('hd').offsetHeight+'px')}
const wrap=t=>`<article id="t-${E(t.n)}" class="it st-${t.st} ${V.cls?V.cls(t):""}" style="--c:var(--${t.st})">${V.row(t)}${det(t)}</article>`;
seg.onclick=e=>{const b=e.target.closest('button');if(b&&!b.disabled){f=b.dataset.f;draw();scrollTo(0,0)}};
ls.onclick=e=>{const b=e.target.closest('.sum');if(b){const a=b.closest('.it');a.classList.toggle('op');b.setAttribute('aria-expanded',a.classList.contains('op'))}
 const m=e.target.closest('.more');if(m){window.SHOWALL=1;draw()}};
document.querySelector('.find').onsubmit=e=>{e.preventDefault();go(e.target.q.value)};
function go(q){q=String(q).trim().replace(/^#/,'');if(!q)return;const t=TASKS.find(t=>String(t.n)===q||String(t.n)==='受付'+q)||TASKS.find(t=>String(t.n).includes(q));
 miss.textContent=t?'':`「${q}」は見つかりません`;if(!t)return;if(f!=='all'&&f!==t.st)f='all';window.SHOWALL=1;draw();
 const el=document.getElementById('t-'+t.n);el.classList.add('op','hit');el.querySelector('.sum')?.setAttribute('aria-expanded','true');
 const y=el.getBoundingClientRect().top+scrollY-document.getElementById('hd').offsetHeight-(document.querySelector('.colh')?.offsetHeight||0)-56;scrollTo({top:y,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
window.spLoad=d=>{D=d;TASKS=d.tasks;TODAY=d.at.slice(0,5);C={};TASKS.forEach(t=>C[t.st]=(C[t.st]||0)+1);sorted=[...TASKS].sort((a,b)=>ST[a.st].o-ST[b.st].o||b.t-a.t);
 if(f!=='all'&&!C[f])f='all';const op=[...document.querySelectorAll('.it.op')].map(e=>e.id);
 document.getElementById('spat').textContent=d.at;document.getElementById('spn').textContent=TASKS.length;draw();
 op.forEach(id=>{const el=document.getElementById(id);if(el){el.classList.add('op');el.querySelector('.sum')?.setAttribute('aria-expanded','true')}})};

window.spGo=go;if(window.TASKS.length)spLoad({at:document.getElementById('at').textContent,tasks:window.TASKS});})();
