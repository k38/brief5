# ジャンヌ・ダルク 開発用ファイル

公開中のゲーム（リポジトリ直下の `index.html`）の元になるファイル一式です。「源平合戦」（k38/brief3、第9章の時点）のしくみをコピーし、場面・台本・戦闘データ・日本の部品を作りかえました。会話・記録・作業・戦闘の基本のしくみは brief3 と同じです。**くわしい戦闘の設定（守って進む、にげる、火をつける など）は k38/brief3 の `dev/README.md` を見てください。**

| ファイル | 内容 |
|---|---|
| `src.html` | ゲームの全ソース（1ファイル）。陸地データの所だけ `%%LAND%%` |
| `build.py` | `geo/land.txt` を埋めこみ、`index.html`（公開用）と `test.html`（テスト用）を作る |
| `geo/ext2.js` | 陸地データを作る（`npm install` のあと `node ext2.js`）。範囲は経度-6.5〜9.5、緯度42〜53.5 |
| `tests/`、`tools/ed.py` | Playwright のテスト、文字の置きかえ |

## ビルドと確認
```
python3 build.py && node --check /tmp/g.js
python3 -m http.server 8765     # このフォルダで起動
python3 tests/shots.py 場面,変化,ミリ秒 ...
python3 tests/story.py 章番号 [pre|post]
python3 tests/bot.py 章番号 [attack|fire|hold|end]
python3 tests/rec.py
```
- `hold`＝動かずに射る・戦う（守る戦いの目安）、`end`＝ターン終了だけ（負けるはず）。
- 公開：`index.html` をリポジトリ直下にコピーして push。

## 部品（人は全員 -z が正面、建物は +z が正面、船のへさきは -z）
- `soldier('種類:姿勢')`：`KN` よろいの騎士・歩兵（`c` 上着、`c2` 四つに分ける2色め、`fl` 金のしるし、`cr` 十字、`hl` かぶと bac/vis/bare、`kr` 王冠、`w` 持ち物 sword/axe/lance/bare、`pl` 羽かざり）、`AR` 長弓兵（`:draw` で引きしぼる）、`gen` 弩の兵、`NB` 王・貴族（`:sit` すわる）、`ON` 女の人、`HT_` 村の男、`SP_` 神父・司教。
- **体つき（頭身）**：`soldier(種類)` は場面用で約6頭身（`hosoBake` で足と胴をのばす）。材料つき `soldier(種類, mat)` と `soldier(種類, null, 1)` は戦闘の駒・戦場の背景用で約4頭身。小さいジャンヌ `jk` は子どもなので4頭身のまま。形をくずしたくない持ち物は、グループに `userData.rg=大きさ` をつける。
- ジャンヌのよろいすがたは `jd`、子どものころは `jk`（小さくして置く）。
- `hata('fr'|'en'|'sg'|'jd'|'or'|'bu'|色)`：フランス王家、イングランド王、聖ジョージ、ジャンヌ、オルレアン公、ブルゴーニュ。
- 建物など：`ie` わらぶきの家、`mati` 町の家、`kyokai(big)` 教会、`jouheki` 城壁、`maruto` 円い塔、`joumon` 城門、`tento`、`taihou` 大砲、`kogu('en')` 船、`niguruma` 荷車、`kuiRow` 杭、`hituji`・`usi`、`mugi` 麦畑、`rainM` 雨、`yaTaba` 矢のたば。
- `WD=WD_A` にすると、そのあと置く木が秋の色になる（終わったら `WD=WD_N`）。

## 場面
`mura`（base/pest/ko）、`hall`（base/sou/phi/edo）、`crecy`（base/gen/ato、`api` は作業用）、`hama`、`harf`（base/yamai）、`ame`、`yoru`（base/king/fra）、`no`（base/fra/ato/mj/orl）。地図は `map:` west/gas/two/crecy/harf/calais/kaeru/domr。

## 戦闘で新しくしたこと
- `kui:true`：マス `X` が「杭の列」になる。騎馬は入れない。杭の列にいる部隊は、騎馬からの攻撃が -4。
- 部隊の `long:1`・`rng:3`：長弓。3マス先まで、5の傷。
- 荷車の部隊：`cart:1, vip:1, noatk:1`（馬が引く荷車）。`noatk:1` だけなら「旗を持ち、戦わない」（第6章のジャンヌ）。となりの味方の攻撃は上がる。
- とりでをせめる戦い（第7章）：マス `Y`＝「さくをこわす」で通れるようになる（`stakes:true`、見た目は `decor` で作り `STK[key(x,y)]` に入れる）。`capt:'z', captN:2`＝黄色いマスに2部隊で勝ち。`tx:{マス:説明}` で地形の説明を変えられる。`onTurn` の中で `await lose(文)` をよぶと時間切れにできる。
- 戦いのとちゅうで物語の場面や作業をはさむ（第8章）：`onTurn` の中で `await cutIn([台本])`。終わると戦場にもどる。部隊をいったん外すときは `U` からぬいて、あとで入れなおす（`turnTO` のジャンヌ）。
- 大砲の部隊（第9章）：`hou:1, noatk:1`、`BATTLES` に `hou:true, stakes:true`。同じ列の上の `Y`（城壁）を6マス先までうち、2発でマス `e`（くずれた壁）になる（`houT`・`houAct`、くずれた数は `F.br`）。`lh:{負けの文:この時代}` で、負けたときの説明を足せる。
- とちゅうで杭が立つ戦い（第10章）：`kui:true`。`onTurn` で、のこっている弓兵のマスを `setTile(x,y,'X')` にして `kuiRow` を置く。マスを変える戦いは `scene:()=>{}` を入れると、やり直すときに戦場が作り直される。`ridge:1` の相手（オレンジの輪）を退けると勝ち。しか：`sika()`。
- 目安（第10章）：前へ進むと評価B、動かないと失敗（13ターンめ）。
- 目安（第9章）：前へ進むと評価B（11ターン）、動かないと失敗、大砲を守らないと5ターンめに失敗。
- 目安（第8章）：前へ進むと評価B（11ターン）、動かないと失敗。
- 泣くジャンヌの立ち絵は `jeanne_c`。
- 敵をうつ大砲（第17章）：`BATTLES` に `hou:true, can:true, stakes:true, stakeN:'大砲をうつ'`、部隊に `hou:1, noatk:1`。同じ列の上5マス先までの敵を、いっぺんに9の強さでうつ（`canT`・`canAct`）。うったつぎのターンは弾ごめ（`u.rel`）。
- 目安（第17章）：動かずに守ってうつと評価B（8ターン守りぬく）、何もしないと失敗。
- 味方を出口へにがす戦い（第14章）：`BATTLES` に `escN`（必要な数）・`escT`・`escLose`、部隊に `esc:1`（緑の輪）。マス `u` に着くと町へ入って消え、点数には数えられる。全部着くか、時間切れのとき `escN` 以上なら勝ち。
- 目安（第14章）：橋の近くを守りながらにがすと評価A（5ターン）、全員で前へ出ると失敗、動かないと失敗。
- 持ちこたえて引きあげる戦い（第12章）：`vip:1, noatk:1` のジャンヌと `vipAt:'u'`。日ぐれのターンに `onTurn` で `setTile(x,9,'u')` を出し、ジャンヌの `mov` を 2 に下げる。`th:{Q:.98}`＝そのマスを高くする（城壁の上に弓兵を置ける）。`Y`＋`wallY:true`＝「堀をうめる」と通れる `g` になり、`onStake(u)` で見た目を足す。
- 目安（第12章）：前へ進むと評価B（10ターン）、動かないと失敗。
- 目安（第7章）：前へ進むと評価A（6ターン）、動かないと失敗。
- 目安（第6章）：自動の操作で、前へ進むと評価B（7ターン）、動かないと失敗。
- 目安（第1章）：動かずに守るだけの操作で評価B、何もしないと失敗。

## 記録
- 関係図の名前の上（`y`）には、もとのつづり、または読みを書く。`col` は、青＝フランス、赤＝イングランド、金＝そのほか。
- セーブは localStorage `jeanne_v1`、デバッグは `?debug=1`。

## 曲（`../bgm/`）
- `kengen.mp3`＝語り「顕現」（The Prelate's Ledger）、`sento.mp3`＝戦闘「戦闘」（Liturgy of Blades）。終わりの約2秒の無音を切ってある。
- `marble`（曲名「政敵」、`bgm:'senate'`）は、**本来味方の人が、かげでジャンヌと反対に動く場面だけ**に使う（km さん、12/24）。静かな場面には使わない。
- `victory`・`defeat` は、前のゲームの曲を仮に使用。
- 曲が鳴るのは GitHub Pages だけ（アーティファクトには曲を入れていない）。

## 章を1つ足す手順
1. `src.html` に、目印の文のすぐ前・後へ書き足す。第2章でした書き足しの一覧が `chapters/ch2.py`、第3章からは共通の道具 `chapters/lib.py` を使う（見本は `chapters/ch3.py`。もう一度実行はしない）。足す所：`KN`/`NB`/`ON`（人）、`POLY`・`R.xxx`・`labels`・`CAM`・`TEXV`（地図）、`scXxx` と `SCN`（場面。`cams` には必ず `base` を入れる）、`POR` と `NAMES`（立ち絵）、`PEOPLE`・`CHART`・`EVENTS`・`YOMI`（記録）、`CHn`（台本）、`WORKS.xxx`（作業）、`BATTLES`（戦闘）、`CH`（章の一覧。前の章の `next` も直す）。
2. `shots.py` で場面、`story.py 章` で通し、`rec.py` で関係図、戦いがあれば `bot.py 章 hold/attack/end`。戦いのない章は `rec.py` の `seen` に `story章番号:1` を足す。
3. 顔は `EY` が、目といっしょに明るい顔の板を置く。

## 人の腕とおじぎ（12/26）
- 腕は `udeM(g, 肩, ひじ, 手, {w,c,sh,…})` で作る。肩・ひじ・手がつながるので、すきまができない。四角い箱と手を別々に置かない。
- おじぎ・うつむきは `'jds:oj38'`（腰から38度）。`rotation.x` で体ごと倒さない。

## 教会の光とジャンヌの体つき（12/26）
- 大聖堂の中（`scRans`）は暗くし、左の高い窓からのスポットライト1つで主役を照らす。ステンドグラスは `glassTex(番号, 丸窓)`（鉛の線の絵）、光の筋は `sudiM`、床の色の光は `yukaTex`。
- ジャンヌ（`KN` で `sk` のある種類）は `jeanneM`：なで肩、首、腰のくびれ。顔とかみは `kaoJ`（女の服の `jne`・`jg` も同じ顔。`ON` の `jn`）。
