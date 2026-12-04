// 本番コックピットを iPhone幅(WebKit)=案2カード3段 とPC=表 で開き、件数一致・欠け・はみ出し・番号検索・JSエラーを確かめる。node live/check.js
const pw=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');const fs=require('fs');
const U=`http://100.108.194.70:4320/t-${fs.readFileSync(__dirname+'/token.txt','utf8').trim()}/`;
const WK=process.env.HOME+'/Library/Caches/ms-playwright/webkit-2388/pw_run.sh';
(async()=>{let bad=0;const ok=(c,m)=>{console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
const d=await (await fetch(U+'data.json')).json();const N=d.tasks.length;
for(const [eng,w,h,tag,dsf] of [['webkit',390,844,'sp',3],['chromium',1280,900,'pc',1]]){
 // 2026-12-04 WebKit は newPage で固まるため、既定は Chrome のモバイル模擬（WK=1 で WebKit）
 const b=eng==='webkit'&&process.env.WK?await pw.webkit.launch({executablePath:WK}):await pw.chromium.launch({channel:'chrome'});
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:dsf,...(tag==='sp'?{isMobile:true,hasTouch:true}:{})});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U,{waitUntil:'domcontentloaded',timeout:30000});const sp=tag==='sp',R=sp?'#ls .it':'#tb tr[id]';await p.waitForSelector(R,{timeout:20000});
 ok(!(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth)),`${tag}(${b.browserType().name()}) 横はみ出しなし`);
 const n=await p.locator(R).count();ok(Math.abs(n-N)<=3,`${tag} 表示 ${n}件 / data ${N}件`);
 if(sp){const r=await p.evaluate(()=>{const it=[...document.querySelectorAll('#ls .it')];return{
   noL1:it.filter(e=>!e.querySelector('.l1 .n')?.textContent||!e.querySelector('.l1 .pill')).length,
   noTt:it.filter(e=>!e.querySelector('.tt')?.textContent.trim()).length,noL3:it.filter(e=>!e.querySelector('.l3')).length,
   tableHidden:getComputedStyle(document.querySelector('.w')).display==='none',
   bar:getComputedStyle(it[0]).borderLeftWidth,seg:document.querySelectorAll('.seg button').length}});
  ok(r.tableHidden&&r.noL1+r.noTt+r.noL3===0,`sp 案2の3段（番号・状態/題/メモ＋成果物）欠け ${r.noL1}/${r.noTt}/${r.noL3}`);
  ok(r.bar==='4px'&&r.seg===6,`sp 状態色の左帯 ${r.bar}・絞り込み ${r.seg}個`)}
 else ok(await p.evaluate(()=>!document.getElementById('hd')),'pc 表のまま（スマホ用の頭なし）');
 await p.screenshot({path:`/tmp/tc-${tag}.png`});
 await p.fill('input[name=q]','529');await p.press('input[name=q]','Enter');await p.waitForTimeout(1200);
 ok(((await p.locator(sp?'#t-529.op .tt':'.hit b').first().textContent().catch(()=>''))||'').includes('ログイン'),`${tag} 番号検索529`);
 if(sp)await p.screenshot({path:'/tmp/tc-sp-529.png'});
 ok(!errs.length,`${tag} JSエラーなし ${errs.join('|')}`);await b.close()}
process.exit(bad?1:0)})();
