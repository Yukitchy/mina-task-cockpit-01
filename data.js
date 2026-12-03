// モック用サンプル。2026-12-03 20:15頃の gui-runner（done/queue）と当日の記録から作った実タスク。本実装では runner のフォルダと受付台帳から自動で読む
window.ST={
 ask:{l:'あなたの判断待ち',s:'判断待ち',g:'!',o:0},
 fail:{l:'失敗',s:'失敗',g:'×',o:1},
 run:{l:'実行中',s:'実行中',g:'●',o:2},
 wait:{l:'キュー待ち',s:'待ち',g:'○',o:3},
 done:{l:'完了',s:'完了',g:'✓',o:4}};
window.WHO={ミナ:'デザイン',カエデ:'現場',レン:'音声',ヨリ:'書記',ツムギ:'配線',ハヅキ:'段取り'};
const G='https://yukitchy.github.io/';
window.TASKS=[
{n:'処方7',title:'GYGを閉じた理由',desc:'試作レポートの処方7。閉じた理由をユウキが答えると、次の打ち手が決まる',st:'ask',who:'ヨリ',at:'18:31',link:G+'rpt-3562c39ff65007f6/',ll:'試作レポート'},
{n:529,title:'ログインの日の運用開始',desc:'毎週金曜10:00〜11:30で確定。setup-tokenを使うかどうかの返事待ち',st:'ask',who:'ハヅキ',at:'19:58'},
{n:512,title:'処方5「使い切り」を仕組みに',desc:'試作レポートの処方5。1回目が途中で止まり、19:55に入れ直した',st:'fail',who:'ヨリ',at:'19:55',link:G+'rpt-3562c39ff65007f6/',ll:'試作レポート'},
{n:518,title:'タスクコックピット 見た目5案',desc:'番号だけの報告でも中身が分かる一覧ページ。いま見ているこのモック',st:'run',who:'ミナ',at:'19:21'},
{n:507,title:'質問票 ワクワク追加5案',desc:'アニメーション質問票に、答えるのが楽しくなる案を5つ追加',st:'wait',who:'ミナ',at:'17:27',link:G+'mina-shitsumonhyo-anime-01/',ll:'見比べボード'},
{n:508,title:'コックピットの章立て改修',desc:'公開待ち音源コックピットの並びを、聞く順に組み直す',st:'wait',who:'レン',at:'18:23'},
{n:514,title:'体調不良サイト 追加5案',desc:'5番をベースに、いらすとやの素材で追加の5案',st:'wait',who:'ミナ',at:'18:49',link:G+'mina-taichou-help-01/',ll:'見比べボード'},
{n:515,title:'写真の表示範囲を決めるUI',desc:'ツアー写真アルバムで、写真のどこを見せるかを指で決める',st:'wait',who:'カエデ',at:'18:52'},
{n:516,title:'ヒーローの行間修正',desc:'ツアー写真アルバム（Quest Memories）の見出しの行間を詰める',st:'wait',who:'カエデ',at:'18:58'},
{n:517,title:'ショート欄の本実装',desc:'だんどりーのゲスト詳細に、505で決めた3番「カードの中で開く」を入れる',st:'wait',who:'カエデ',at:'19:18',from:505},
{n:519,title:'質問票の本実装',desc:'アニメーション質問票を案2「1問全画面」で作る。送信はまだ付けない',st:'wait',who:'ミナ',at:'19:28'},
{n:521,title:'再生バー 見た目5案',desc:'公開待ち音源コックピットの下に固定する再生バー',st:'wait',who:'ミナ',at:'19:42'},
{n:523,title:'確認チェック欄を小さく 5案',desc:'公開待ち音源コックピットのチェック欄を1画面に収める',st:'wait',who:'ミナ',at:'19:43'},
{n:528,title:'写真の範囲設定が保存できない',desc:'506zで入れたフォーカス点UIの保存エラーを直す',st:'wait',who:'カエデ',at:'19:58'},
{n:531,title:'体調不良サイトの本実装',desc:'5番ガイドブック＋いらすとやの章扉の挿絵で作る',st:'wait',who:'ミナ',at:'20:13',link:G+'mina-taichou-help-01/',ll:'見比べボード'},
{n:505,title:'だんどりー ショート欄5案',desc:'ゲスト詳細のショート投稿欄。3番に決定し、本実装は517へ',st:'done',who:'ミナ',at:'17:05',link:G+'mina-dandori-short-01/',ll:'見比べボード',to:517,pick:'3番に決定'},
{n:504,title:'体調不良お助けサイト 5案',desc:'旅行中に具合が悪くなった人向けのサイト。5番に決定',st:'done',who:'ミナ',at:'16:55',link:G+'mina-taichou-help-01/',ll:'見比べボード',to:514,pick:'5番に決定'},
{n:502,sei:402,title:'胸レコ取り込みボタン',desc:'つあろぐのゲスト帳に、胸カメラの録画を取り込むボタンを本番で付けた',st:'done',who:'ヨリ',at:'16:38',link:G+'mina-tsuarogu-muneroko-01/',ll:'見比べボード'},
{n:501,title:'ブランドン式レポートの試作',desc:'ユウキ自身のデータで作った試作レポート。処方1〜7付き',st:'done',who:'ヨリ',at:'16:26',link:G+'rpt-3562c39ff65007f6/',ll:'試作レポート'},
{n:500,title:'ポピ挿入メニュー 5案',desc:'公開待ち音源コックピットのポピ音を差し込むメニュー',st:'done',who:'ミナ',at:'16:20',link:G+'mina-popi-menu-01/',ll:'見比べボード'},
{n:499,title:'公開待ちコックピット本実装',desc:'案9「校閲ゲラ型」で本実装。秘密のURLで稼働中',st:'done',who:'レン',at:'16:20'},
{n:510,title:'処方3を配線',desc:'試作レポートの処方3「3回…」を実際の仕組みにつないだ',st:'done',who:'ツムギ',at:'18:31',link:G+'rpt-3562c39ff65007f6/',ll:'試作レポート'},
];
// 番号で探す（「517」「処方7」「402」どれでも）
window.findTask=q=>{q=String(q).trim().replace(/^#/,'');if(!q)return null;return TASKS.find(t=>String(t.n)===q||String(t.sei)===q)||TASKS.find(t=>String(t.n).includes(q))||null};
window.byStatus=()=>[...TASKS].sort((a,b)=>ST[a.st].o-ST[b.st].o||String(b.at).localeCompare(a.at));
window.E=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
window.pill=t=>`<span class="pill s-${t.st}"><i>${ST[t.st].g}</i>${ST[t.st].s}</span>`;
window.num=t=>`<span class="no">${typeof t.n==='number'?'#'+t.n:E(t.n)}</span>${t.sei?`<span class="sei">受付${t.sei}</span>`:''}`;
window.lnk=t=>t.link?`<a class="lk" href="${t.link}" target="_blank" rel="noopener">${E(t.ll||'開く')} →</a>`:'';
window.chain=t=>t.to?`<span class="ch">${E(t.pick)} → 続きは #${t.to}</span>`:t.from?`<span class="ch">#${t.from}で決めた案を作る</span>`:"";
