// 本番コックピットを iPhone幅(WebKit)とPCで開き、はみ出し・JSエラー・件数・番号検索を確かめる。node live/check.js
const pw=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');const fs=require('fs');
const U=`http://100.108.194.70:4320/t-${fs.readFileSync(__dirname+'/token.txt','utf8').trim()}/`;
(async()=>{let bad=0;const ok=(c,m)=>{console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
for(const [eng,w,h,tag,dsf] of [['webkit',390,844,'sp',3],['chromium',1280,900,'pc',1]]){
 const b=eng==='webkit'?await pw.webkit.launch().catch(()=>pw.chromium.launch({channel:'chrome'})):await pw.chromium.launch({channel:'chrome'});
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:dsf});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U);await p.waitForSelector('#tb tr');
 ok(!(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth)),`${tag}(${b.browserType().name()}) 横はみ出しなし`);
 const n=await p.locator('#cnt').textContent();ok(+n>0,`${tag} 件数 ${n}`);
 await p.screenshot({path:`/tmp/tc-${tag}.png`});
 await p.fill('input[name=q]','529');await p.press('input[name=q]','Enter');await p.waitForTimeout(900);
 ok(((await p.locator('.hit b').first().textContent().catch(()=>''))||'').includes('ログイン'),`${tag} 番号検索529`);
 ok(!errs.length,`${tag} JSエラーなし ${errs.join('|')}`);await b.close()}
process.exit(bad?1:0)})();
