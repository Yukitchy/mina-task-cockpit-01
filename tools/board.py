# 見比べボードと OGP 画像を作る。python3 tools/board.py（先に node tools/check.js で shots/*.png を撮っておく）
import html,os
from PIL import Image
os.chdir(os.path.dirname(__file__)+"/..")
for n in range(1,6):
  pc=Image.open(f'shots/{n}-pc.png').convert('RGB');pc.crop((0,0,1440,756)).resize((1200,630)).save(f'shots/{n}-og.jpg',quality=86)
  pc.resize((1000,625)).save(f'shots/{n}-pc.jpg',quality=84)
  sp=Image.open(f'shots/{n}-sp.png').convert('RGB');sp.resize((390,844)).save(f'shots/{n}-sp.jpg',quality=84)
og=Image.new('RGB',(1200,630),'#151413')
for i in range(5):og.paste(Image.open(f'shots/{i+1}-sp.jpg').resize((216,467)),(24+i*236,140))
from PIL import ImageDraw,ImageFont
d=ImageDraw.Draw(og);d.text((24,34),'タスクコックピット 見た目5案',font=ImageFont.truetype('/System/Library/Fonts/ヒラギノ角ゴシック W8.ttc',52),fill='#fff');d.text((26,100),'番号だけの報告でも、中身と状態が一目で分かる',font=ImageFont.truetype('/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc',24),fill='#E8A300')
og.save('shots/og.jpg',quality=88)
A=[(1,'台帳','表型','1行1件の表。状態ごとに見出し行で区切り、上の札で「判断待ちだけ」などに絞れる。スマホでは列をたたんで、番号・題・状態の3段になる。','件数が増えても一番速く目で追える。PCで見る日が多いならこれ'),
(2,'札','カード型','1件を大きな番号つきの札にした案。判断待ちの札は黄色い影で浮かせる。完了は小さくして、押すまで畳んでおく。','番号が一番大きく読める。報告の「517」と札をすぐ照らし合わせられる'),
(3,'カンバン','状態の列','判断待ち／失敗／実行中／待ち／完了の5列に札を並べる。スマホは列を横にめくり、上のタブで列へ飛ぶ。','どこに何件たまっているかが一目。待ちの列が長いと気づける'),
(4,'時刻表','タイムライン','投入した時刻の新しい順に縦に並べる。あなたの手が要るものだけ、上の黒い帯に固定。','「さっき頼んだのどうなった？」に強い。505→517のような流れも追いやすい'),
(5,'受信箱','スマホ特化','上に大きな番号入力。「517」と打つとその場に中身が出る。下は状態別の件数タイルと、1行ずつ押して開くリスト。','番号だけの報告を受けた瞬間に引くならこれ。スマホ主体の想定に一番合う')]
E=html.escape
cards=''.join(f'''<article><div class="tx"><div class="h"><b>{n}</b><div><small>{E(k)}</small><h2>{E(t)}</h2></div></div><p>{E(d)}</p><p class="u">向き: {E(u)}</p>
<a class="op" href="{n}/" target="_blank" rel="noopener">案{n}を開く →</a><a class="q" href="{n}/?q=517" target="_blank" rel="noopener">「517」で引いてみる</a></div>
<div class="im"><a href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-sp.jpg" alt="案{n} スマホ" loading="lazy"><span>スマホ</span></a><a href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-pc.jpg" alt="案{n} PC" loading="lazy"><span>PC</span></a></div></article>''' for n,t,k,d,u in A)
U='https://yukitchy.github.io/mina-task-cockpit-01/'
open('index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="icon" href="favicon.svg">
<title>タスクコックピット5案 | 見比べボード</title><meta property="og:title" content="タスクコックピット 見た目5案"><meta property="og:description" content="番号だけの報告でも、何の仕事か・今どうなっているかが分かる一覧。番号で選んでください"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}shots/og.jpg">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#151413;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1280px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid #151413}}
header img{{width:150px;display:block}}.tag{{display:inline-block;background:#151413;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:10px 0 12px}}
.say{{background:#fff;border:2px solid #151413;padding:14px 18px;max-width:860px;position:relative;margin:0}}
.say::before{{content:"";position:absolute;left:-12px;bottom:22px;border:10px solid transparent;border-right-color:#151413;border-left:0}}
.brief{{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid #151413}}.brief div{{padding:14px 16px 14px 0}}.brief b{{display:block;font:700 12px "Noto Sans JP";color:#77716A;letter-spacing:.08em}}
article{{display:grid;grid-template-columns:360px 1fr;gap:36px;padding:40px 0;border-bottom:1px solid #151413}}
.h{{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}}.h b{{font:900 72px/.8 Archivo;font-stretch:62%;color:#1C64F2}}.h small{{font:700 12px "Noto Sans JP";color:#6E695F}}
h2{{font:900 24px/1.2 "Noto Sans JP";margin:0}}.tx>p{{margin:0 0 14px;font-size:14px}}
.u{{color:#6E695F;border-top:2px solid #151413;padding-top:10px}}.op{{display:block;text-align:center;background:#151413;color:#fff;text-decoration:none;font-weight:700;padding:14px}}.op:hover{{background:#1C64F2}}
.q{{display:block;text-align:center;margin-top:8px;font-size:13px;font-weight:700;color:#151413}}
.im{{display:grid;grid-template-columns:220px 1fr;gap:16px;align-items:start}}.im a{{display:block;color:#6E695F;text-decoration:none;font-size:12px}}.im img{{width:100%;display:block;border:2px solid #151413;background:#fff}}.im span{{display:block;margin-top:4px}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:960px){{article{{grid-template-columns:1fr}}header{{display:block}}header img{{width:84px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.say::before{{display:none}}.brief{{grid-template-columns:1fr 1fr}}.im{{grid-template-columns:1fr 1.6fr;gap:10px}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>タスクコックピット 5案</h1>
<p class="say">「517が完了」と番号だけ聞いても、何の仕事か分かるようにする一覧ページです。5案とも同じ22件の実タスク（今日の gui-runner の中身）で作り、変えたのは並べ方だけです。状態の色は5色で固定しました。黄色がユウキさんの判断待ち、赤が失敗、青が実行中、白抜きがキュー待ち、緑が完了です。色が分かりにくい時のために、! × ● ○ ✓ の記号も付けています。どの案にも番号検索があります。「517」と入れると、その札まで飛んで光ります。気に入った番号を教えてください。</p></div></header>
<div class="brief"><div><b>載せるもの</b>番号・一言タイトル・1行説明・状態・担当・成果物リンク</div><div><b>状態</b>判断待ち／失敗／実行中／キュー待ち／完了</div><div><b>見る場所</b>主にスマホ。PCでも崩れない</div><div><b>本実装</b>番号が決まってから</div></div>
<main>{cards}</main>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>中身は 12月3日 20:15 頃の gui-runner（done／queue）と当日の記録から拾った実タスクです。一部の状態はモックで見せるために、依頼文のとおりにしています（507・508・514〜517 はキュー待ち扱い）。512 の「失敗」は、入れ直された記録からの見本です。</li><li>セイの受付番号は、対応が記録に残っていた「受付402＝#502」だけを載せました。ほかの対応表はまだ手元にないので、本実装で受付の台帳から引きます。</li><li>本実装では runner のフォルダを読んで自動で更新します。モックの状態は固定で、押しても保存されません。</li></ul></div>
</div></body></html>''')
print('board ok')
