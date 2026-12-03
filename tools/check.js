// 5案をPC/スマホで撮り、はみ出し・JSエラー・番号検索(517)を確かめる。python3 -m http.server 8794 配信中に node tools/check.js
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U='http://localhost:8794/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
for(const n of [1,2,3,4,5]){for(const [w,h,tag,dsf] of [[1440,900,'pc',1],[390,844,'sp',2]]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:dsf});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U+n+'/');await p.waitForTimeout(1200);
 ok(!(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth)),`案${n} ${tag} 横はみ出しなし`);
 await p.screenshot({path:`shots/${n}-${tag}.png`});
 if(tag==='sp')await p.screenshot({path:`shots/${n}-sp-full.png`,fullPage:true});
 await p.fill('input[name=q]','517');await p.press('input[name=q]','Enter');await p.waitForTimeout(900);
 const hit=n===5?await p.locator('.res h3').textContent().catch(()=>''):await p.locator('.hit h3, .hit b').first().textContent().catch(()=>'');
 ok(/ショート欄の本実装/.test(hit),`案${n} ${tag} 517で「${hit}」`);
 ok(!errs.length,`案${n} ${tag} JSエラーなし ${errs.join('|')}`);await p.close();}}
await b.close();process.exit(bad?1:0)})();
