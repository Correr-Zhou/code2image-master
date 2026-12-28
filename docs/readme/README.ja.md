<h1 align="center">🖼️ Code2Image Master</h1>

<p align="center">
  <strong>コーディングエージェントがあなたのアイデアを編集可能な作品へと描き上げる、Skill としてパッケージされた強力なツールキット。</strong>
</p>

<p align="center">
  <a href="#ハイライト">ハイライト</a> ·
  <a href="#コミュニティ">コミュニティ</a> ·
  <a href="#インストール">インストール</a> ·
  <a href="#クイックスタート">クイックスタート</a> ·
  <a href="#ワークベンチ">ワークベンチ</a> ·
  <a href="#ギャラリー">ギャラリー</a> ·
  <a href="#スタイル">スタイル</a> ·
  <a href="#ツールと技法">ツールと技法</a> ·
  <a href="#書体">書体</a> ·
  <a href="../../docs/README.md">ドキュメント</a>
</p>

<p align="center">
  <a href="../../README.md"><kbd>English</kbd></a>
  <a href="README.zh-CN.md"><kbd>简体中文</kbd></a>
  <a href="README.zh-Hant.md"><kbd>繁體中文</kbd></a>
  <kbd><strong>日本語</strong></kbd>
  <a href="README.ko.md"><kbd>한국어</kbd></a>
  <a href="README.fr.md"><kbd>Français</kbd></a>
  <a href="README.es.md"><kbd>Español</kbd></a>
  <a href="README.ru.md"><kbd>Русский</kbd></a>
  <a href="README.ar.md"><kbd>العربية</kbd></a>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## ハイライト

- **101 のスタイル、61 のツールと技法、8 言語にわたる 31 のフォントに対応。** ファインアート、グラフィックデザイン、科学的可視化、3D シーンをひとつのツールキットで。
- **まず下描き、仕上げは反復で。** 独立したレビュー担当エージェントがレンダリングされた作品の問題点を指摘し、描画エージェントが修正・再レンダリング・再提出を行います。
- **計算で絵を組み立てる。** 3D でカメラアングルを検証し、逆運動学でポーズを解き、遮蔽・照明・支持・変形・屈折・液体の形状を計算します。
- **ブラウザで作品を編集。** テキストの編集、レイヤーの移動、パラメータの調整、キャンバス上への注釈のピン留めができます。



## コミュニティ

コミュニティが Code2Image Master で作ったもの：

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="../../assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="白い壁からあふれるコスモスとデイジーの写真と、その下に同じ情景をオイルパステルで描き直し、Bloom where you are planted の手書き文字を添えた画像"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">Easya さんの紹介ポスト</a>：写真をオイルパステル調のポストカードに描き直し、それぞれに手書きの一文と朱印を添えています。この投稿は <b>45K+</b> 表示、<b>1K+</b> いいねを集めました。
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="../../assets/community/sharedinventions-style-gallery.jpg" width="135" alt="Code2Image スタイルギャラリーのページ。Marks, lines and grain のスタイルのサンプル画像がグリッド状に並んでいる"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">Code2Image スタイルギャラリー</a>：Shared Inventions がスタイルライブラリ全体を 1 ページにまとめています。101 のスタイルそれぞれにサンプル画像があり、元になったスタイルカードへリンクしています。
</td>
</tr>
</table>

何か描いたら、プルリクエストでここに追加してください！

## インストール

### エージェントでインストール

以下を Codex または Claude Code に貼り付けてください。インストールが確認できたら、そのまま [クイックスタート](#クイックスタート) へ進みます。

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>NPX Skills でインストール</strong></summary>

Code2Image Master を自分でインストールする場合の推奨方法です。Node.js 22 以降と npm が必要です。

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

The Skill lands in `.agents/skills/code2image-master`. Install its runtime dependencies from there.

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>手動インストール</strong></summary>

次のコマンドを実行して、リポジトリをダウンロードし依存関係をインストールします。Git、Node.js 22 以降、npm が必要です。

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

リポジトリのルートで、お使いのホストに応じたコマンドを使って Skill を登録します。

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

graphite スタイルを引いて、インストールを確認します。

```sh
node scripts/c2i.mjs styles show graphite
```

[セットアップガイド](../../docs/installation.md)

</details>

## クイックスタート

### 画像を作成する

下のプロンプトを貼り付けて、コーディングエージェントに最初のシーンを描かせてみましょう。

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### ショーケースを再実行する

各ショーケースにはソースと専用の再実行手順が付属しています。[借りた手](../../examples/borrowed-hands/README.md) を再実行するには、リポジトリのルートで次のコマンドを実行します。

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[ショーケースの全事例](../../examples/README.md)

## ワークベンチ

完成した作品をワークベンチで開くようエージェントに指示します。ブラウザでは、Layers から編集可能なテキストを選択し、点または矩形の注釈を残し、登録済みの描画パラメータを調整できます。Update をクリックするとプレビューが再生成されます。完成したバージョン同士を比較し、最新のものを PNG またはソース一式として書き出せます。

<p align="center">
  <a href="../../assets/workbench-scientific-results.png"><img src="../../assets/workbench-scientific-results.png" width="1120" alt="英語版 Code2Image Master のワークベンチ。科学論文の結果図の見出しが選択され、Layers にそのテキストプロパティが表示されている"></a>
</p>

[ショーケースの実例を見る](../../docs/execution-examples.md#how-much-evidence-fits--%E5%A4%9A%E5%B0%91%E8%AF%81%E6%8D%AE%E6%89%8D%E5%A4%9F) · [ワークベンチ・ガイド](../../docs/workbench-guide.md)

## ギャラリー

**10 のスタイル系統にわたる 101 点のオリジナル作品。** 画像をクリックすると 2K の JPEG が、タイトルをクリックすると元のブリーフ、編集可能なソース、再実行コマンドが開きます。

[ショーケース一覧](../../examples/README.md) · [スタイルライブラリ](../../references/style-library.md)

### 筆跡・線・紙肌

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/borrowed-hands/showcase.jpg"><img src="../../assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="吊り下げられたクジラの骨格標本の下で、骨を手渡し合うふたりの博物館修復士"></a><br><sub><b>鉛筆素描</b><br><a href="../../examples/borrowed-hands/README.md">借りた手</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/after-the-curtain/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="無人の劇場で花を拾い上げる舞台係"></a><br><sub><b>木炭画</b><br><a href="../../examples/after-the-curtain/README.md">幕が静かに下りたとき</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-blue-the-sea-sent/showcase.jpg"><img src="../../assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="潮だまりのふたつの岩のあいだにあるコバルト色のシーグラス"></a><br><sub><b>色鉛筆</b><br><a href="../../examples/a-blue-the-sea-sent/README.md">海が贈った青</a></sub></td>
    <td align="center"><a href="../../examples/spring-beneath-the-bridge/showcase.jpg"><img src="../../assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="リベット留めの鉄道橋の下を飛ぶツバメ"></a><br><sub><b>ペン画</b><br><a href="../../examples/spring-beneath-the-bridge/README.md">橋の下の春</a></sub></td>
    <td align="center"><a href="../../examples/the-wind-through-the-coats/showcase.jpg"><img src="../../assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="風のなか、オレンジ色の上着を手渡し合うふたりの道路作業員"></a><br><sub><b>マーカー</b><br><a href="../../examples/the-wind-through-the-coats/README.md">上着を抜ける風</a></sub></td>
    <td align="center"><a href="../../examples/night-beneath-the-surface/showcase.jpg"><img src="../../assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="地衣類に覆われた石から飛び立つ蛾"></a><br><sub><b>点描</b><br><a href="../../examples/night-beneath-the-surface/README.md">表面の下の夜</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="戸口から見た無人の温室。切妻屋根には雪が積もり、左上には窓ガラスが一枚欠けている。淡い金色の光が斜めに差し込み、作業台の上のテラコッタの鉢三つと緑の苗二株を横切る。ガラスの向こうには青灰色の吹きだまりが広がる。"></a><br><sub><b>クレヨン</b><br><a href="../../examples/the-greenhouse-after-the-snow/README.md">雪のあとの温室</a></sub></td>
    <td align="center"><a href="../../examples/a-constellation-in-cold-storage/showcase.jpg"><img src="../../assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="暗く冷えた部屋で白いチューベローズを照らす懐中電灯"></a><br><sub><b>チョーク画</b><br><a href="../../examples/a-constellation-in-cold-storage/README.md">冷蔵室の星座</a></sub></td>
    <td align="center"><a href="../../examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="../../assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="乾いた海藻が紙の上にこぼれた巻物に立てかけられた、切断面の見えるオウムガイの殻"></a><br><sub><b>銀筆</b><br><a href="../../examples/tides-in-a-trace-of-salt/README.md">塩の跡に残る潮</a></sub></td>
    <td align="center"><a href="../../examples/a-belated-embrace/showcase.jpg"><img src="../../assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="スーツケースと駅の改札のそばで抱き合うふたりを一本の途切れない線で描いた図"></a><br><sub><b>一筆描き</b><br><a href="../../examples/a-belated-embrace/README.md">遅すぎた抱擁</a></sub></td>
  </tr>
</table>

### 顔料・重ね塗り・肉付け

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="朝靄のなか、水を張った棚田から飛び立つ白鷺"></a><br><sub><b>水彩</b><br><a href="../../examples/the-rice-fields-hold-the-sky/README.md">棚田は空を抱く</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/before-the-whiteout/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="右側では、細長い岩の島に立つ黒い針葉樹が静かな灰色の水面に映る。左では、斜めに降る雪越しに尾根がかすかに見え、その下に淡い青い光の帯が走る。"></a><br><sub><b>グワッシュ</b><br><a href="../../examples/before-the-whiteout/README.md">ホワイトアウトの前に</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-pool-in-winter/showcase.jpg"><img src="../../assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="無人のプールで赤いコースロープをたぐり寄せるふたりの管理人"></a><br><sub><b>アクリル画</b><br><a href="../../examples/the-pool-in-winter/README.md">冬のプール</a></sub></td>
    <td align="center"><a href="../../examples/a-bell-full-of-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="夜明け、木組みの鐘楼で雨水をたたえた風化した青銅の鐘"></a><br><sub><b>油彩／インパスト</b><br><a href="../../examples/a-bell-full-of-rain/README.md">雨をたたえた鐘</a></sub></td>
    <td align="center"><a href="../../examples/the-windfall/showcase.jpg"><img src="../../assets/showcase-thumbs/the-windfall.jpg" width="176" alt="割れた木箱から石畳の坂へ転がり出るブラッドオレンジ"></a><br><sub><b>オイルパステル</b><br><a href="../../examples/the-windfall/README.md">こぼれた実り</a></sub></td>
    <td align="center"><a href="../../examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="夕暮れ、砂丘の草と最後の温かい砂が接するところで足を止めるキツネ"></a><br><sub><b>ソフトパステル</b><br><a href="../../examples/where-the-dunes-keep-the-day/README.md">砂丘が昼を抱く場所</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-shadow-of-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="石段とその影の下で、濡れた花びらを掃く管理人"></a><br><sub><b>ペン＆淡彩</b><br><a href="../../examples/the-shadow-of-the-stair/README.md">石段の影</a></sub></td>
    <td align="center"><a href="../../examples/the-falcons-hood/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="止まり木の鷹に見守られながら革の頭巾を繕う徒弟"></a><br><sub><b>卵テンペラ</b><br><a href="../../examples/the-falcons-hood/README.md">鷹の頭巾</a></sub></td>
    <td align="center"><a href="../../examples/the-orchard-on-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="テラコッタ色の服の作業者が片手で実のついた枝を支え、もう片方の手でマルメロを下ろす。下に座る青い服の作業者が、籠の上でそれを受け取る。遠くの丘には果樹園の列と村々が連なる。"></a><br><sub><b>フレスコ</b><br><a href="../../examples/the-orchard-on-the-stair/README.md">石段の果樹園</a></sub></td>
    <td align="center"><a href="../../examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="闇へと消えてゆく電球の列の下に立つ、艶やかな回転木馬の馬"></a><br><sub><b>エアブラシ・イラストレーション</b><br><a href="../../examples/the-last-turn-of-the-carousel/README.md">回転木馬の最後のひと巡り</a></sub></td>
  </tr>
</table>

### 版分解・版・刷り

<table>
  <tr>
    <td align="center"><a href="../../examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="../../assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="モノクロの網点で刷られた、屋内バンクのカーブを走る三人のトラック競技選手"></a><br><sub><b>網点印刷</b><br><a href="../../examples/the-velodrome-holds-its-breath/README.md">自転車競技場は息をひそめる</a></sub></td>
    <td align="center"><a href="../../examples/the-winter-conservatory/showcase.jpg"><img src="../../assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="冬の鉄とガラスの温室で、通路をまたいで伸びるヤシの葉"></a><br><sub><b>エッチング</b><br><a href="../../examples/the-winter-conservatory/README.md">冬の温室</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-in-negative/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="青と紙白で表された、半透明の葉が重なる折れたイチョウの枝"></a><br><sub><b>サイアノタイプ</b><br><a href="../../examples/the-garden-in-negative/README.md">ネガの庭</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-sail-comes-down/showcase.jpg"><img src="../../assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="係留された漁船で、風をはらんだ帆を下ろすふたりの乗組員"></a><br><sub><b>木版画</b><br><a href="../../examples/the-sail-comes-down/README.md">帆が降りる</a></sub></td>
    <td align="center"><a href="../../examples/night-garden/showcase.jpg"><img src="../../assets/showcase-thumbs/night-garden.jpg" width="240" alt="藍と朱で刷られた『夜の庭』のポスター。花から蜜を吸う蛾が描かれている"></a><br><sub><b>リソグラフ</b><br><a href="../../examples/night-garden/README.md">夜の庭</a></sub></td>
    <td align="center"><a href="../../examples/the-umbrella-crossing/showcase.jpg"><img src="../../assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="雨に濡れた横断歩道の歩行者のあいだに広がる赤と黄色の傘"></a><br><sub><b>シルクスクリーン</b><br><a href="../../examples/the-umbrella-crossing/README.md">傘の交差点</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-field-before-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="雪の前、空石積みの壁の切れ目へ顔を向ける三頭の馬"></a><br><sub><b>リトグラフ</b><br><a href="../../examples/the-field-before-snow/README.md">雪の前の野</a></sub></td>
    <td align="center"><a href="../../examples/the-watchmakers-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="落ち着いた光のなかに置かれた、蓋の開いた懐中時計と外れた歯車、黒い布"></a><br><sub><b>銅版メゾチント</b><br><a href="../../examples/the-watchmakers-midnight/README.md">時計師の真夜中</a></sub></td>
    <td align="center"><a href="../../examples/the-tide-erases-the-path/showcase.jpg"><img src="../../assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="満ちてくる潮の先端の下で消えてゆく足跡の列"></a><br><sub><b>モノタイプ</b><br><a href="../../examples/the-tide-erases-the-path/README.md">潮が道を消す</a></sub></td>
  </tr>
</table>

### 折り・組み上げ・工芸の表面

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-hares-between-the-rows/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="淡い冬の畝のあいだで、うずくまる一羽と跳ぶ一羽、黒い切り絵の野兎"></a><br><sub><b>切り絵</b><br><a href="../../examples/the-hares-between-the-rows/README.md">畝のあいだの野兎</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lost-mitten/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="雨に濡れたコインランドリーで、鮮やかなミトンに手を伸ばす子ども"></a><br><sub><b>紙コラージュ</b><br><a href="../../examples/the-lost-mitten/README.md">なくした手袋</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-gorge-opens/showcase.jpg"><img src="../../assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="折り紙の岸辺のあいだ、川に架かる赤い紙の歩道橋"></a><br><sub><b>紙の立体造形</b><br><a href="../../examples/the-gorge-opens/README.md">峡谷がひらく</a></sub></td>
    <td align="center"><a href="../../examples/the-kingfishers-wake/showcase.jpg"><img src="../../assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="銀色の魚をくわえ、刺繍された青とオレンジのカワセミが波紋から飛び立つ"></a><br><sub><b>刺繍</b><br><a href="../../examples/the-kingfishers-wake/README.md">カワセミの波紋</a></sub></td>
    <td align="center"><a href="../../examples/where-the-current-splits/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="画面いっぱいのモザイク。弓なりに身をひねる二尾の燕尾の魚が、灰と梅色の石を避けて左右に分かれ、周囲を緑と青のタイルの長い列が取り巻く。"></a><br><sub><b>モザイク</b><br><a href="../../examples/where-the-current-splits/README.md">流れが分かれるところ</a></sub></td>
    <td align="center"><a href="../../examples/a-window-for-returning/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="逆光のステンドグラスの海景が画面を満たす。中央やや左、赤い船体のヨットが青緑のうねりのあいだを右へ進み、琥珀と菫色のガラスに囲まれた小さな灯台へ向かう。"></a><br><sub><b>ステンドグラス</b><br><a href="../../examples/a-window-for-returning/README.md">帰るための窓</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-flock-through-the-pass/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="糸杉のあいだの切れ目から広がってゆく羊たちを織り出した掛けタペストリー"></a><br><sub><b>綴織タペストリー</b><br><a href="../../examples/the-flock-through-the-pass/README.md">峠を越える群れ</a></sub></td>
    <td align="center"><a href="../../examples/the-first-blossom/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="画面いっぱいの青磁レリーフ。太く節のある枝が左下から入り、折れた先端で終わる。細い若枝が折れ目の下を小さな蕾のそばを通って弧を描き、右上の淡い五弁の花へ続く。"></a><br><sub><b>施釉陶板レリーフ</b><br><a href="../../examples/the-first-blossom/README.md">初花</a></sub></td>
    <td align="center"><a href="../../examples/the-house-above-the-ravine/showcase.jpg"><img src="../../assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="木象嵌の風景の左上に小さな家とモミの木立が配される。明るい踏み段が、暗い崖の上の縁へと下っていく。赤みを帯びた木と淡い木の斜めの帯が、向かいの斜面と遠くの尾根を形づくる。"></a><br><sub><b>木象嵌</b><br><a href="../../examples/the-house-above-the-ravine/README.md">谷の上の家</a></sub></td>
    <td align="center"><a href="../../examples/magnolia-at-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="黒地のなかを、枝が左下から小さな花のそばを通って弧を描き、真珠色の木蓮の大きな花弁の広がりへと続く。金色がかった花芯と、しだいに小さくなる三枚の離れた花弁が右へ導く。"></a><br><sub><b>螺鈿</b><br><a href="../../examples/magnolia-at-midnight/README.md">真夜中の木蓮</a></sub></td>
  </tr>
</table>

### 地域の視覚的伝統

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-clouds-leave-a-passage/showcase.jpg"><img src="../../assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="霧に満ちた山あいの細い橋をひとり渡る人物を描いた水墨の山水"></a><br><sub><b>中国水墨画</b><br><a href="../../examples/the-clouds-leave-a-passage/README.md">雲がひらく道</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="青緑の蓮の葉の折れた縁にのる澄んだ水玉と、その上を飛ぶ赤とんぼ"></a><br><sub><b>工筆重彩画</b><br><a href="../../examples/the-lotus-leaf-lets-go/README.md">蓮の葉が手放すとき</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/before-the-deer-crosses/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="左手、黄土色の細い岸に淡い斑の鹿が横向きに立つ。折り曲げた前脚が、増す緑の流れの上に浮く。小さく尖った岩が、褪せた赤い地を断ち切る。"></a><br><sub><b>敦煌壁画</b><br><a href="../../examples/before-the-deer-crosses/README.md">鹿が渡る前に</a></sub></td>
    <td align="center"><a href="../../examples/the-first-ripe-berry/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="温かみのある象牙色の地に描かれた平面的なウクライナのペトリキウカ画。左下から右上へ伸びる枝に青緑の鳥がとまり、長く細い尾が桃色の花の下に垂れる。そのくちばしは、湾曲した茎に下がる赤い実のすぐ手前で止まっている。"></a><br><sub><b>ペトリキウカ装飾画</b><br><a href="../../examples/the-first-ripe-berry/README.md">はじめに熟した実</a></sub></td>
    <td align="center"><a href="../../examples/the-vase-holds-the-spring/showcase.jpg"><img src="../../assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="桃色・朱・淡青・黄土の牡丹を染付の磁器の花瓶に生けた彩色屏風。青緑の石の上で二羽の小鳥が向き合い、散った花弁が上の扇面を横切る。"></a><br><sub><b>韓国民画</b><br><a href="../../examples/the-vase-holds-the-spring/README.md">花瓶は春を抱く</a></sub></td>
    <td align="center"><a href="../../examples/the-falcon-crosses-the-court/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="鷹匠と回廊のあいだ、斜めに見下ろした池の上を横切る鷹を描いたペルシア細密画"></a><br><sub><b>ペルシア細密画</b><br><a href="../../examples/the-falcon-crosses-the-court/README.md">鷹は中庭を横切る</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-river-remembers-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="小さな魚の群れを従え、褐色の流れへ身をひるがえす大きな文様のゴンド画の魚"></a><br><sub><b>インド・ゴンド画</b><br><a href="../../examples/the-river-remembers-the-rain/README.md">川は雨を覚えている</a></sub></td>
    <td align="center"><a href="../../examples/when-the-balsas-bends/showcase.jpg"><img src="../../assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="青緑の川が左下から入り、黄褐色の段丘と岩を巡って、赤褐色とオリーブ色の丘のあいだへ遠ざかる。繊維の見える黄土色の紙の上で、小さく枝分かれした木々と葦が岸辺に連なる。"></a><br><sub><b>メキシコ・アマテ樹皮紙画</b><br><a href="../../examples/when-the-balsas-bends/README.md">バルサス川が曲がるとき</a></sub></td>
    <td align="center"><a href="../../examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="赤と青の蔦の飾り枠をもつ見開きの羊皮紙。左のページではラテン語の朱書の下に星空の町が立つ。右では、野兎がしなる茎に前足を踏ん張り、青い頭文字の枠に空いた O 字形の余白から、傾いた金色の O を引き抜いている。"></a><br><sub><b>西洋中世写本装飾</b><br><a href="../../examples/the-hare-that-stole-the-moon/README.md">月を盗んだ野兎</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-of-green-tara/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="蓮池と山の庭の上に坐す緑ターラーを描いたチベット・タンカ風の絵"></a><br><sub><b>チベット・タンカ</b><br><a href="../../examples/the-garden-of-green-tara/README.md">緑ターラーの庭</a></sub></td>
  </tr>
</table>

### グラフィック構成とレイアウト

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/after-the-factory/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="大きな文字と唐突に断ち切られた波形を配した、赤と黒のブルータリズム風工場ポスター"></a><br><sub><b>ブルータリズム・ポスター</b><br><a href="../../examples/after-the-factory/README.md">工場のあとで</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/at-the-edge-of-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="扇形の天球図の下に階段状のファサードを置いたアール・デコのプラネタリウム・ポスター"></a><br><sub><b>アール・デコ</b><br><a href="../../examples/at-the-edge-of-the-sky/README.md">空の縁で</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/sound-in-space/showcase.jpg"><img src="../../assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="赤い放射波とより小さな黒い反射波を描いたバウハウス風の音響ポスター"></a><br><sub><b>バウハウス</b><br><a href="../../examples/sound-in-space/README.md">空間のなかの音</a></sub></td>
    <td align="center"><a href="../../examples/read-the-city/showcase.jpg"><img src="../../assets/showcase-thumbs/read-the-city.jpg" width="176" alt="大きな黒い見出しと四本の赤い経路帯を配したスイス・タイポグラフィのポスター"></a><br><sub><b>スイス・タイポグラフィ</b><br><a href="../../examples/read-the-city/README.md">街を読む</a></sub></td>
    <td align="center"><a href="../../examples/the-open-interval/showcase.jpg"><img src="../../assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="赤・青・黄・白・黒によるデ・ステイルの構成。白い間隔がしだいに広がっていく"></a><br><sub><b>デ・ステイル</b><br><a href="../../examples/the-open-interval/README.md">開いた余白</a></sub></td>
    <td align="center"><a href="../../examples/side-b/showcase.jpg"><img src="../../assets/showcase-thumbs/side-b.jpg" width="176" alt="回るレコード、菫色の地、B 面のレーベル、珊瑚色のジグザグを配したメンフィス風ポスター"></a><br><sub><b>メンフィス・デザイン</b><br><a href="../../examples/side-b/README.md">B 面</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-night-orchard/showcase.jpg"><img src="../../assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="大きく弧を描くサボテンの枝と光を放つ花を、象牙色の文字の傍らに配したアール・ヌーヴォーの植物ポスター"></a><br><sub><b>アール・ヌーヴォー</b><br><a href="../../examples/the-night-orchard/README.md">夜の果樹園</a></sub></td>
    <td align="center"><a href="../../examples/breath-between-bells/showcase.jpg"><img src="../../assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="長い間隔を挟んで並ぶ二つの大きな B の字形から、しだいに小さくなっていく群青色の文字"></a><br><sub><b>タイポグラフィ・ポスター</b><br><a href="../../examples/breath-between-bells/README.md">鐘と鐘のあいだの息</a></sub></td>
    <td align="center"><a href="../../examples/room-for-a-pause/showcase.jpg"><img src="../../assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="クリーム色の地に置かれたミニマルな青い一時停止記号。中央は人の横顔の形に抜かれている"></a><br><sub><b>ミニマル・グラフィックデザイン</b><br><a href="../../examples/room-for-a-pause/README.md">一息つく余地</a></sub></td>
    <td align="center"><a href="../../examples/the-still-point/showcase.jpg"><img src="../../assets/showcase-thumbs/the-still-point.jpg" width="176" alt="青とオレンジの細い縞が波打つ画面に開いたクリーム色の間隙"></a><br><sub><b>オプ・アート</b><br><a href="../../examples/the-still-point/README.md">静止点</a></sub></td>
  </tr>
</table>

### キャラクターの演技と物語イラスト

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-weight-of-the-bell/showcase.jpg"><img src="../../assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="大きく揺れる鐘の綱に全身で踏ん張る鐘つきを描いた、ペン入れの鐘楼の場面"></a><br><sub><b>コミックのペン入れ</b><br><a href="../../examples/the-weight-of-the-bell/README.md">鐘の重さ</a></sub></td>
    <td align="center"><a href="../../examples/the-third-dancer/showcase.jpg"><img src="../../assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="手を取り合うふたりの踊り手が、稽古場の壁にひとりの大きな踊り手の影を落とす"></a><br><sub><b>物語的シルエット・イラストレーション</b><br><a href="../../examples/the-third-dancer/README.md">三人目の踊り手</a></sub></td>
    <td align="center"><a href="../../examples/an-island-for-two/showcase.jpg"><img src="../../assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="オレンジ色の雨合羽を着た人物が、ためらう小さな犬に乾いた飛び石を差し出す"></a><br><sub><b>フラットなベクターイラスト</b><br><a href="../../examples/an-island-for-two/README.md">ふたりの島</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/someone-left-the-light-running/showcase.jpg"><img src="../../assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="文字のないモノクロの車庫内。庇付き帽の検査員が、窓の暗い市電の左に立つ。点検灯が前面下部のエプロン、車輪ひとつ、右下から近づく濡れた靴跡を照らし出す。"></a><br><sub><b>フィルム・ノワール風コミック</b><br><a href="../../examples/someone-left-the-light-running/README.md">誰かが灯りをつけたまま</a></sub></td>
    <td align="center"><a href="../../examples/one-floor-too-high/showcase.jpg"><img src="../../assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="上階の扉の前で赤い小包を抱えた配達人が、階下から合図する住人に気づく"></a><br><sub><b>リーニュ・クレール・コミック</b><br><a href="../../examples/one-floor-too-high/README.md">一階ぶん高く</a></sub></td>
    <td align="center"><a href="../../examples/the-last-seat-on-the-branch/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="丸みを帯びた暖色のフクロウが、曲がった枝の上に小さな青い鳥のための場所を空ける"></a><br><sub><b>幾何学的な絵本イラスト</b><br><a href="../../examples/the-last-seat-on-the-branch/README.md">枝の最後の席</a></sub></td>
    <td align="center"><a href="../../examples/the-city-on-mute/showcase.jpg"><img src="../../assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="スピーカーと×印が記された巨大な赤い鍵が、金色の鐘を押さえつける。その左の支点の下で、暗い屋根の裂け目が、青緑の建物の二つの半分のあいだに淡くぎざぎざの隙間を開く。"></a><br><sub><b>エディトリアル・メタファー・イラスト</b><br><a href="../../examples/the-city-on-mute/README.md">消音された街</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/public-consultation/showcase.jpg"><img src="../../assets/showcase-thumbs/public-consultation.jpg" width="176" alt="銀髪の議長が木の演壇の奥でにやりと笑う。一通の封筒が真鍮の投入口へ入り、別の封筒が透明なシュートを滑り落ち、もう一通は屑籠へ落ちていく。"></a><br><sub><b>風刺漫画</b><br><a href="../../examples/public-consultation/README.md">公聴会</a></sub></td>
    <td align="center"><a href="../../examples/the-dandelion-takes-off/showcase.jpg"><img src="../../assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="裾を薄紫に流したクリーム色の幽霊が、風にしなる草の上でたわんだ緑の茎を握りしめる。タンポポの綿毛が右上へ昇り、淡い種をいくつか菫色の空へ散らしていく。"></a><br><sub><b>ちびキャラのセル塗り</b><br><a href="../../examples/the-dandelion-takes-off/README.md">タンポポが飛び立つ</a></sub></td>
    <td align="center"><a href="../../examples/the-room-that-holds-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="ありふれた海辺の民宿の廊下の突き当たり、その鏡の中に立ち上がる青い波が現れる"></a><br><sub><b>シュルレアリスム風イラスト</b><br><a href="../../examples/the-room-that-holds-the-tide/README.md">潮をたたえた部屋</a></sub></td>
    <td align="center"><a href="../../examples/a-place-in-the-sun/showcase.jpg"><img src="../../assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="常連客のために椅子を陽だまりへ動かすカフェの店員を描いた、文字のない三コマ"></a><br><sub><b>文字のないシークエンシャル・アート</b><br><a href="../../examples/a-place-in-the-sun/README.md">陽のあたる席</a></sub></td>
  </tr>
</table>

### 空間モデリングとライティング

<table>
  <tr>
    <td align="center"><a href="../../examples/a-window-in-a-pitcher/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="半分ほど水の入った透明な水差しが、青い窓格子を歪ませ、石の面に陽光を集める"></a><br><sub><b>透明素材の屈折表現</b><br><a href="../../examples/a-window-in-a-pitcher/README.md">水差しの中の窓</a></sub></td>
    <td align="center"><a href="../../examples/shelter-at-three-ten/showcase.jpg"><img src="../../assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="雨に濡れた舗道と暖かな街灯のそば、青い店の日よけの下で雨宿りする小さな車輪付きロボット"></a><br><sub><b>やわらかな光の 3D イラスト</b><br><a href="../../examples/shelter-at-three-ten/README.md">03:10 の雨宿り</a></sub></td>
    <td align="center"><a href="../../examples/the-after-hours-radio/showcase.jpg"><img src="../../assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="金属の穴あきスピーカーグリルとローレット加工の銀色のチューニングダイヤルを備えた、黒いホーロー塗装の卓上ラジオ"></a><br><sub><b>フォトリアルな製品静物</b><br><a href="../../examples/the-after-hours-radio/README.md">閉店後のラジオ</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-jar-wont-budge/showcase.jpg"><img src="../../assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="台所の作業台で、両の前足を赤いジャムの瓶に突っ張る粘土のアライグマ人形"></a><br><sub><b>クレイ・ストップモーション風</b><br><a href="../../examples/the-jar-wont-budge/README.md">瓶の蓋が開かない</a></sub></td>
    <td align="center"><a href="../../examples/the-glaciers-blue-door/showcase.jpg"><img src="../../assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="大きな自然の岩橋の下、融雪水の流れをまたぐ多面体の青い氷河"></a><br><sub><b>ローポリ</b><br><a href="../../examples/the-glaciers-blue-door/README.md">氷河の青い扉</a></sub></td>
    <td align="center"><a href="../../examples/a-garden-on-three-levels/showcase.jpg"><img src="../../assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="中央の貯水槽、階段、水路、庭師たちを配した三層構成のアイソメトリックな屋上庭園"></a><br><sub><b>アイソメトリック・イラスト</b><br><a href="../../examples/a-garden-on-three-levels/README.md">三層の庭</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/last-stop-in-miniature/showcase.jpg"><img src="../../assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="夕暮れ、木枠の鉄道模型ベースの上で、無人の待合所のかたわらに灯りをともすミニチュアの路面電車"></a><br><sub><b>ミニチュア模型レンダリング</b><br><a href="../../examples/last-stop-in-miniature/README.md">終点、ミニチュアで</a></sub></td>
    <td align="center"><a href="../../examples/the-shape-of-a-note/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="銅色の曲面板と青い側板をもち、駒と弦が強調されたワイヤーフレームのチェロ"></a><br><sub><b>ワイヤーフレーム・レンダリング</b><br><a href="../../examples/the-shape-of-a-note/README.md">音のかたち</a></sub></td>
    <td align="center"><a href="../../examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="../../assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="二本の架空ケーブルが沈む夕日を横切り、リブの入った銅葺きの屋根へ伸びる。吊り下げられた緑のゴンドラが、階段で灯りのともる門へと上るデッキに向き合い、鉄骨の架台が雲の中へ降りていく。"></a><br><sub><b>モジュール式ゲーム環境レンダリング</b><br><a href="../../examples/the-waystation-above-the-cloudline/README.md">雲の上の中継駅</a></sub></td>
  </tr>
</table>

### 科学イラストと図解

<table>
  <tr>
    <td align="center"><a href="../../examples/the-lamp-that-folds-flat/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="整列した正投影図と三つの寸法入り位置を示した、折りたたみ式読書灯パネル二枚の設計図面"></a><br><sub><b>設計図面</b><br><a href="../../examples/the-lamp-that-folds-flat/README.md">寝台のフォリオ</a></sub></td>
    <td align="center"><a href="../../examples/inside-the-last-lifeboat/showcase.jpg"><img src="../../assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="青いうねりに船首を持ち上げるオレンジ色の極地用救命艇。切断して乗降階段、座席、操舵席を見せている"></a><br><sub><b>カットアウェイ図</b><br><a href="../../examples/inside-the-last-lifeboat/README.md">最後の救命艇の内側</a></sub></td>
    <td align="center"><a href="../../examples/how-much-evidence-fits/showcase.jpg"><img src="../../assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="1・2・4・8 パッセージの予算で、キーワード検索のみとリランキングを加えた場合を比較する曲線。4 パッセージでは的中数が 240 件中それぞれ 144 件と 192 件。対の棒グラフは、事実参照で 80% から 85%、言い換えで 55% から 80%、比較質問で 45% から 75% へと的中率が上がることを示す。リングは、リランキング後も外した 48 件を、人名の衝突 24 件、版の取り違え 14 件、候補集合の外にあった正解パッセージ 10 件に分ける。"></a><br><sub><b>科学論文の結果図</b><br><a href="../../examples/how-much-evidence-fits/README.md">証拠はどれだけ入るか？</a></sub></td>
    <td align="center"><a href="../../examples/the-cold-ledger/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="『冷たい帳簿』と題された珊瑚色の財務グラフィック。丸ごとの洋梨と切った洋梨の下に 6 行のチャートが並ぶ。予算上の 8 万ポンドの赤字が、果実のスポット販売 +9 万ポンド、契約保管 +5.5 万ポンド、電力 −3 万ポンド、廃棄削減 +2.5 万ポンドを経て、実績の営業利益 6 万ポンドに至る。クリーム色の棒が、はじめてゼロを 1 万ポンド上回った地点を示す。冬季四半期、数値は例示。"></a><br><sub><b>財務・ビジネスチャート</b><br><a href="../../examples/the-cold-ledger/README.md">冷たい帳簿</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-watershed-in-morning-light/showcase.jpg"><img src="../../assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="二つの高山氷河と融雪水の合流点、下流の峡谷を示す陰影起伏図"></a><br><sub><b>陰影起伏図</b><br><a href="../../examples/a-watershed-in-morning-light/README.md">セラン川の分水界</a></sub></td>
    <td align="center"><a href="../../examples/last-trains-through-the-bay/showcase.jpg"><img src="../../assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="四つの鉄道系統と、両岸を結ぶ共用の複線区間をもつ架空の湾の深夜路線図"></a><br><sub><b>路線図</b><br><a href="../../examples/last-trains-through-the-bay/README.md">ラッチウォーター夜行線</a></sub></td>
    <td align="center"><a href="../../examples/the-lens-comes-apart/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="白地に描かれた港湾用信号灯の分解図。赤い取っ手のクランクが左下から青緑の枠体へ近づく。シャッター車、淡色のガラスレンズ、三本のねじが、点線のガイドに沿って右へ離れていく。"></a><br><sub><b>分解組立図</b><br><a href="../../examples/the-lens-comes-apart/README.md">レンズがほどけるとき</a></sub></td>
    <td align="center"><a href="../../examples/the-cistern-knows-when/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="淡い緑の地に描かれた二つの貯水槽の断面図。低水位では銅の浮きが下がり、てこの反対側が吸入口の上に黒いパッドを保ち、水が弧を描いて流れ出る。満水位では浮きが上がり、てこが固定された支点を中心に回って、パッドが吸入口をふさぐ。"></a><br><sub><b>機構・原理図</b><br><a href="../../examples/the-cistern-knows-when/README.md">水槽は時を知る</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/who-gets-the-night-back/showcase.jpg"><img src="../../assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="濃い菫色の地に刷られた絵グラフ統計のポスター。記号ひとつが街灯 10 基を表す。ミント色の灯は縞状の光を下向きに落とし、オレンジ色の灯は光を上へ放つ。地区ごとの街灯 120 基のうち、ノースヒルは 100 基、イーストワークスは 60 基、ロークウェイは 80 基を更新済み。数値は例示。"></a><br><sub><b>ISOTYPE 絵グラフ統計</b><br><a href="../../examples/who-gets-the-night-back/README.md">夜を取り戻すのは誰か？</a></sub></td>
    <td align="center"><a href="../../examples/the-hour-the-city-cooled/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="架空の都市 2 地点の冷却チャートに注釈を付し、30°C を初めて下回った時刻の 3 時間差を強調した図"></a><br><sub><b>ナラティブ・データグラフィック</b><br><a href="../../examples/the-hour-the-city-cooled/README.md">街が冷めた時刻</a></sub></td>
    <td align="center"><a href="../../examples/a-boat-from-one-sheet/showcase.jpg"><img src="../../assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="暗い地に、角を合わせる印と完成した船体を添えた、紙の舟の折り方の手順図"></a><br><sub><b>手順図</b><br><a href="../../examples/a-boat-from-one-sheet/README.md">紙の舟</a></sub></td>
    <td align="center"><a href="../../examples/river-watch/showcase.jpg"><img src="../../assets/showcase-thumbs/river-watch.jpg" width="176" alt="上流と下流の水位、警戒水位帯、毎時の観測値を比較する『川の見張り』ダッシュボード"></a><br><sub><b>データダッシュボード・デザイン</b><br><a href="../../examples/river-watch/README.md">川の見張り</a></sub></td>
  </tr>
</table>

### ピクセルの制約とプロシージャル・グラフィックス

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="雪の降るピクセルアートの操車場に立つ、琥珀色の窓と畳まれたクレーンを備えた錆赤色の保線用車両"></a><br><sub><b>ピクセルアート</b><br><a href="../../examples/the-last-tram-beneath-the-snow/README.md">最初のシフトの前に</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/a-light-beyond-the-breakers/showcase.jpg"><img src="../../assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="扇状に広がる光を砕け波が断ち切る、二色ディザリングの灯台と海"></a><br><sub><b>1 ビット・ディザリング</b><br><a href="../../examples/a-light-beyond-the-breakers/README.md">砕け波の向こうの灯</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/signal-through-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="斜めの雨を抜けて夜の街並みからそびえる電波塔を、等幅文字で描いたアスキーアート"></a><br><sub><b>アスキーアート</b><br><a href="../../examples/signal-through-the-rain/README.md">雨を貫く信号</a></sub></td>
    <td align="center"><a href="../../examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="二筋の小鳥の流れが夕暮れの時計塔を避けて分かれ、桃色の空を背に再び合わさる"></a><br><sub><b>パーティクルシステムと群れのグラフィックス</b><br><a href="../../examples/the-flock-opens-around-the-tower/README.md">塔をめぐって群れがひらく</a></sub></td>
    <td align="center"><a href="../../examples/where-the-currents-almost-meet/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="細い銅色とシアンのフローフィールドの線が、中央の細長い暗いネガスペースの脇を曲がって流れる"></a><br><sub><b>ジェネラティブ・フローフィールド・アート</b><br><a href="../../examples/where-the-currents-almost-meet/README.md">凪の水路</a></sub></td>
    <td align="center"><a href="../../examples/the-coast-at-every-scale/showcase.jpg"><img src="../../assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="広い岬、小さな鉤状の砂嘴、閉じた潮だまり、静かな暗い海をもつフラクタルの黄土色の海岸"></a><br><sub><b>フラクタル・グラフィックス</b><br><a href="../../examples/the-coast-at-every-scale/README.md">還る海岸</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/every-landing-is-higher/showcase.jpg"><img src="../../assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="四つの上り階段がいずれも同じ琥珀色の読書室へ戻ってくる、不可能な図書館の階段"></a><br><sub><b>不可能図形</b><br><a href="../../examples/every-landing-is-higher/README.md">閉館のあとで</a></sub></td>
    <td align="center"><a href="../../examples/on-either-side-of-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="砂と水が斜めに移り変わる画面を覆う、水鳥と魚の噛み合うテセレーション"></a><br><sub><b>プロシージャル・テセレーション</b><br><a href="../../examples/on-either-side-of-the-tide/README.md">汀線</a></sub></td>
    <td align="center"><a href="../../examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="まばらな鉱物の島と濃い青緑の湿った縁をもつ、後退する塩原のオリジナル反応拡散画像"></a><br><sub><b>反応拡散パターン</b><br><a href="../../examples/after-the-salt-lake-withdrew/README.md">最後の濡れた縁</a></sub></td>
    <td align="center"><a href="../../examples/the-bridge-under-moonlight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="月明かりの石橋を淡いピン留めの糸で描いたストリングアート。まばらな反射の糸が、ほぼ円形の闇を囲い込む"></a><br><sub><b>ストリングアート</b><br><a href="../../examples/the-bridge-under-moonlight/README.md">月下の橋</a></sub></td>
  </tr>
</table>

## スタイル

**10 の系統にわたる 101 のスタイルカードと技法ガイド。** 各スタイルには、どの視覚的特徴を立てるべきか、それをどう描くか、レンダリングされた画像で何を確認するかが示されています。スタイルカードは組み合わせられます。

<details>
<summary>筆跡・線・紙肌 (10)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [鉛筆素描](../../styles/graphite/STYLE.md) | やわらかな鉛筆の階調と細いハッチングが、形のゆるやかな転びを描き出す。 |
| 2 | [木炭画](../../styles/charcoal/STYLE.md) | 粉状の黒が大きな影の塊をつくり、木炭から明るい筆跡を抜き出す。 |
| 3 | [色鉛筆](../../styles/colored-pencil/STYLE.md) | 重ねた色の筆跡が形に沿って走り、紙の目を見せたまま残す。 |
| 4 | [ペン画](../../styles/pen-drawing/STYLE.md) | 強弱のある線が輪郭を定め、方向をもつハッチングが面に量感を与える。 |
| 5 | [マーカー](../../styles/marker/STYLE.md) | 角ペン先の幅広い帯が面を描き、重なった部分が濃くなる。 |
| 6 | [点描](../../styles/stippling/STYLE.md) | 一つひとつの点の間隔の変化から、影とハイライトが立ち上がる。 |
| 7 | [クレヨン](../../styles/crayon/STYLE.md) | 蝋質の筆跡が紙の浮いた目を拾い、筆圧が増すほど色が濃くなる。 |
| 8 | [チョーク画](../../styles/chalk-drawing/STYLE.md) | 地色のある紙が中間調を受け持ち、白いチョークが光の当たる面を拾い出す。 |
| 9 | [銀筆](../../styles/silverpoint/STYLE.md) | 下地を施した面に引かれた細い銀の線が、繊細な調子の変化を築く。 |
| 10 | [一筆描き](../../styles/continuous-line/STYLE.md) | 一本の途切れない線が動きを描き、折り返して重なりを示す。 |

</details>

<details>
<summary>顔料・重ね塗り・肉付け (10)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [水彩](../../styles/watercolor/STYLE.md) | 透明な滲み、紙の白を生かしたハイライト、くっきりした縁とにじんだ縁の混在。 |
| 2 | [グワッシュ](../../styles/gouache/STYLE.md) | マットで不透明な色が光と影をまとめ、暗い部分の上に淡いアクセントを重ねる。 |
| 3 | [アクリル画](../../styles/acrylic/STYLE.md) | 速乾の層が、透明なグレーズとくっきりした不透明な修正の両方を支える。 |
| 4 | [油彩／インパスト](../../styles/oil-impasto/STYLE.md) | 絵具を含んだ筆跡が形に沿い、盛り上がった絵具の稜が光を受ける。 |
| 5 | [オイルパステル](../../styles/oil-pastel/STYLE.md) | 厚く油分を含んだ色が互いに引き込まれ、表面を掻き削った鋭い痕が走る。 |
| 6 | [ソフトパステル](../../styles/soft-pastel/STYLE.md) | 粉状の暖色と寒色の筆跡が隣り合い、形が転ずるところで混ざり合う。 |
| 7 | [ペン＆淡彩](../../styles/pen-wash/STYLE.md) | 墨線が構造を定め、半透明の滲みがその上に光と影を運ぶ。 |
| 8 | [卵テンペラ](../../styles/egg-tempera/STYLE.md) | 細く速乾の筆跡が、明るい下地の上に層を重ねて微妙な形をつくる。 |
| 9 | [フレスコ](../../styles/fresco/STYLE.md) | 大づかみの形が壁の大きさで読め、塗られた漆喰の区画が輪郭に沿って接する。 |
| 10 | [エアブラシ・イラストレーション](../../styles/airbrush/STYLE.md) | ぼかした吹き付けがなめらかな階調をつくり、マスクが選んだ縁をくっきり保つ。 |

</details>

<details>
<summary>版分解・版・刷り (9)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [網点印刷](../../styles/halftone/STYLE.md) | 点が規則的な格子に並び、大きさを変えて光と影をつくる。 |
| 2 | [エッチング](../../styles/etching/STYLE.md) | 腐食した溝から刷られた細い線が交差し、束ねられて影になる。 |
| 3 | [サイアノタイプ](../../styles/cyanotype/STYLE.md) | プルシアンブルーの地に淡いシルエットが浮かび、紙から浮き上がる物ほど縁がやわらぐ。 |
| 4 | [木版画](../../styles/woodcut/STYLE.md) | 彫り出された白い溝が、塗りつぶされた墨の形を分け、形に沿って走る。 |
| 5 | [リソグラフ](../../styles/riso/STYLE.md) | 別々の特色インキが重なって色を増やし、刷りの質感を保つ。 |
| 6 | [シルクスクリーン](../../styles/screenprint/STYLE.md) | フラットな特色が、型紙で定まった清潔な縁で接する。 |
| 7 | [リトグラフ](../../styles/lithography/STYLE.md) | ざらついたクレヨンの筆跡と流動的なタッシュの滲みが、同じ刷面に同居する。 |
| 8 | [銅版メゾチント](../../styles/mezzotint/STYLE.md) | ビロードのような黒い地が、銅版を削り磨いたところでなめらかな光に転ずる。 |
| 9 | [モノタイプ](../../styles/monotype/STYLE.md) | 拭い、押し広げたインキが、一度の刷りに大きく方向をもつ痕を残す。 |

</details>

<details>
<summary>折り・組み上げ・工芸の表面 (10)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [切り絵](../../styles/papercut/STYLE.md) | 切り抜きと切り残しの橋が、一続きに噛み合うシルエットを形づくる。 |
| 2 | [紙コラージュ](../../styles/paper-collage/STYLE.md) | 重なり合う紙片が、切った縁・ちぎった縁・重ねた縁の対比を見せる。 |
| 3 | [紙の立体造形](../../styles/paper-sculpture/STYLE.md) | 折り、露出した紙の小口、落ちる影が、重ねた紙の奥行きを明かす。 |
| 4 | [刺繍](../../styles/embroidery/STYLE.md) | 並んだ縫い目が形に沿い、重ねた糸が表面より高く盛り上がる。 |
| 5 | [モザイク](../../styles/mosaic/STYLE.md) | 並んだテッセラが形に沿って向きを変え、そのあいだに目地が見える。 |
| 6 | [ステンドグラス](../../styles/stained-glass/STYLE.md) | 鉛の桟が、色のついた半透明のガラス片のあいだの輪郭をたどる。 |
| 7 | [綴織タペストリー](../../styles/brocade-tapestry/STYLE.md) | 補助の糸が錦の文様を繰り返し、別の緯糸が綴織の色の面をつくる。 |
| 8 | [施釉陶板レリーフ](../../styles/ceramic-glaze-relief/STYLE.md) | 釉が彫り下げた溝に溜まり、盛り上がった縁で光を受ける。 |
| 9 | [木象嵌](../../styles/wood-marquetry/STYLE.md) | 面一に象嵌された突板が、木目の向きと色味の対比で面を描き分ける。 |
| 10 | [螺鈿](../../styles/mother-of-pearl-lacquer/STYLE.md) | 虹色の貝の象嵌が磨かれた漆に閃き、小さな形と輪郭を拾い出す。 |

</details>

<details>
<summary>地域の視覚的伝統 (10)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [中国水墨画](../../styles/chinese-ink/STYLE.md) | 墨の濃淡、潤筆と渇筆、余白の取り方が奥行きを定める。 |
| 2 | [工筆重彩画](../../styles/gongbi/STYLE.md) | 細い輪郭線が形と重なりを定め、重ねた彩色が豊かな色を築く。 |
| 3 | [敦煌壁画](../../styles/dunhuang-mural/STYLE.md) | 壁面規模の構図と鉱物顔料が時代を映し、古びた表面には摩耗と露出した漆喰が見える。 |
| 4 | [ペトリキウカ装飾画](../../styles/petrykivka/STYLE.md) | 枝分かれする花・葉・実の房が、筆圧で形づくられた筆跡から組み上げられる。 |
| 5 | [韓国民画](../../styles/korean-minhwa/STYLE.md) | 明快な輪郭、象徴的なモチーフ、文様的な配置が、民俗的な題材に独特の律動を与える。 |
| 6 | [ペルシア細密画](../../styles/persian-miniature/STYLE.md) | 傾けた中庭、積み上げた建築、細い輪郭線が、物語のいくつもの場面を一画面に示す。 |
| 7 | [インド・ゴンド画](../../styles/gond-painting/STYLE.md) | 点と線の列が生きものの形を埋め、視線を身体に沿って導く。 |
| 8 | [メキシコ・アマテ樹皮紙画](../../styles/amate-painting/STYLE.md) | 強い輪郭の人物、筆による彩色、地の樹皮紙が、ゲレーロの風景と物語を形づくる。 |
| 9 | [西洋中世写本装飾](../../styles/medieval-manuscript-illumination/STYLE.md) | 罫を引いた本文、装飾頭文字、金箔、絵入りの余白が、写本の一ページに同居する。 |
| 10 | [チベット・タンカ](../../styles/tibetan-thangka/STYLE.md) | 布に描かれた尊像が、定められた比率・持物・配置に従う。 |

</details>

<details>
<summary>グラフィック構成とレイアウト (10)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [ブルータリズム・ポスター](../../styles/brutalist-poster/STYLE.md) | 特大の文字、露わなグリッド、唐突な断ち落としが、ポスターに無骨な視覚的階層を与える。 |
| 2 | [アール・デコ](../../styles/art-deco/STYLE.md) | 階段状と放射状の文様が、シルエット・縁飾り・文字にわたって響き合う。 |
| 3 | [バウハウス](../../styles/bauhaus/STYLE.md) | 文字・幾何学図形・写真が、大きさと位置の変化によってレイアウトを分け合う。 |
| 4 | [スイス・タイポグラフィ](../../styles/swiss-typography/STYLE.md) | 非対称のレイアウトが、共通の段組みとベースラインで情報を揃える。 |
| 5 | [デ・ステイル](../../styles/de-stijl/STYLE.md) | 水平と垂直の線が、大きさの異なる色の矩形と余白を区切る。 |
| 6 | [メンフィス・デザイン](../../styles/memphis-design/STYLE.md) | 中心を外した形、対比的な色、遊びのある文様が、レイアウトに軽快な律動を与える。 |
| 7 | [アール・ヌーヴォー](../../styles/art-nouveau/STYLE.md) | 有機的な曲線が、主題から縁飾りと文字へと続いていく。 |
| 8 | [タイポグラフィ・ポスター](../../styles/typographic-poster/STYLE.md) | 文字の形、改行、字間が、言葉そのものを主役の画像にする。 |
| 9 | [ミニマル・グラフィックデザイン](../../styles/minimalist-graphic-design/STYLE.md) | ただ一つの視覚的対比とゆったりした余白が、一つのメッセージに注意を向ける。 |
| 10 | [オプ・アート](../../styles/op-art/STYLE.md) | 繰り返しのグリッドに局所的なずれを加え、平らな面が膨らみ、後退し、動いて見えるようにする。 |

</details>

<details>
<summary>キャラクターの演技と物語イラスト (11)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [コミックのペン入れ](../../styles/comic-inking/STYLE.md) | 先細りする墨線、塗りつぶした黒、意図した白の抜きが、重さと動きを示す。 |
| 2 | [物語的シルエット・イラストレーション](../../styles/silhouette-narrative/STYLE.md) | 塗りつぶした輪郭、接地点、手足のあいだの隙間が、動作を読み取りやすくする。 |
| 3 | [フラットなベクターイラスト](../../styles/flat-vector-illustration/STYLE.md) | 重なり合うフラットな色面と明快な余白が、仕草と奥行きを描く。 |
| 4 | [フィルム・ノワール風コミック](../../styles/noir-comics/STYLE.md) | 深いモノクロの影と選び抜いた光が、緊張を生むぶんだけを見せる。 |
| 5 | [リーニュ・クレール・コミック](../../styles/ligne-claire/STYLE.md) | 均一な輪郭線とフラットな色が、人物・小道具・背景を等しく読み取りやすく保つ。 |
| 6 | [幾何学的な絵本イラスト](../../styles/geometric-picture-book/STYLE.md) | 繰り返される少数の形の組み合わせが、ポーズやページが変わってもキャラクターの同一性を保つ。 |
| 7 | [エディトリアル・メタファー・イラスト](../../styles/editorial-metaphor/STYLE.md) | 見慣れた物同士の思いがけない関わり合いが、抽象的な主張を目に見えるものにする。 |
| 8 | [風刺漫画](../../styles/caricature/STYLE.md) | 特徴・表情・ポーズを選んで誇張することで、人物像と風刺が読み取れるようになる。 |
| 9 | [ちびキャラのセル塗り](../../styles/cel-shading/STYLE.md) | 大きな頭、小さくまとまった身体、くっきりした影の面が、キャラクターにちびキャラらしさを与える。 |
| 10 | [シュルレアリスム風イラスト](../../styles/surreal-illustration/STYLE.md) | 大きさ・正体・空間のありえない変化を、一貫した遠近法と光が成立させる。 |
| 11 | [文字のないシークエンシャル・アート](../../styles/wordless-sequential-art/STYLE.md) | 繰り返される小道具と視線が、コマからコマへ物語を視覚的に運ぶ。 |

</details>

<details>
<summary>空間モデリングとライティング (9)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [透明素材の屈折表現](../../styles/transparent-refraction/STYLE.md) | 背景のずれと色味の変化が、透明な物体の形と厚みを明かす。 |
| 2 | [やわらかな光の 3D イラスト](../../styles/soft-3d/STYLE.md) | 広い光源とやわらかな接地影が、立体の形どうしの接し方を見せる。 |
| 3 | [フォトリアルな製品静物](../../styles/product-still-life/STYLE.md) | 制御されたスタジオの映り込みが、製品の仕上げ・面取り・プロファイルを定める。 |
| 4 | [クレイ・ストップモーション風](../../styles/claymation/STYLE.md) | 手でつくった表面、見える継ぎ目、押しつぶれた接地点が、粘土の人形らしさを感じさせる。 |
| 5 | [ローポリ](../../styles/low-poly/STYLE.md) | 少ない面数がシルエットを定め、光が各面を分ける。 |
| 6 | [アイソメトリック・イラスト](../../styles/isometric/STYLE.md) | 等しく短縮された三軸が、平行な辺とどの奥行きでも一定の尺度を保つ。 |
| 7 | [ミニチュア模型レンダリング](../../styles/miniature-diorama/STYLE.md) | 実物の台座、小さな小道具、選択的なピントが、場面をミニチュアとして読ませる。 |
| 8 | [ワイヤーフレーム・レンダリング](../../styles/wireframe-rendering/STYLE.md) | 見えるメッシュの線が、面の曲率と断面の変化をたどる。 |
| 9 | [モジュール式ゲーム環境レンダリング](../../styles/modular-game-environment/STYLE.md) | 再利用可能な 3D パーツが回遊できる空間をつくり、目印・照明・高低差が道筋を導く。 |

</details>

<details>
<summary>科学イラストと図解 (12)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [設計図面](../../styles/blueprint/STYLE.md) | 揃えた正投影図と寸法線が、同じ対象をいくつもの方向から規定する。 |
| 2 | [カットアウェイ図](../../styles/cutaway-diagram/STYLE.md) | 選んだ断面が、組み上がった物の内部の通路と接触部を露わにする。 |
| 3 | [科学論文の結果図](../../styles/scientific-results-figures/STYLE.md) | 観測値・効果量・不確実性を比較可能な尺度で示し、分析単位を明示する。 |
| 4 | [財務・ビジネスチャート](../../styles/financial-business-charts/STYLE.md) | 一貫した指標と基準値が、実績・予算・予測・変動要因を比較可能にする。 |
| 5 | [陰影起伏図](../../styles/shaded-relief-map/STYLE.md) | 標高面への陰影付けが、尾根・谷・分水界を読み取りやすくする。 |
| 6 | [路線図](../../styles/transit-map/STYLE.md) | 簡略化した経路と明確な乗換の印が、駅間の運行系統を追いやすくする。 |
| 7 | [分解組立図](../../styles/exploded-assembly/STYLE.md) | 各部品を組立軸に沿って離して配置し、位置と接合関係を明確に保つ。 |
| 8 | [機構・原理図](../../styles/mechanism-principle-diagrams/STYLE.md) | 矢印・接点・信号経路が、入力がどのように応答を生むかを示す。 |
| 9 | [ISOTYPE 絵グラフ統計](../../styles/isotype/STYLE.md) | 繰り返されるピクトグラムがそれぞれ同じ数量を表し、その単位は凡例で定義される。 |
| 10 | [ナラティブ・データグラフィック](../../styles/data-story/STYLE.md) | 注釈付きの比較を順に並べ、読み手をデータから結論へ導く。 |
| 11 | [手順図](../../styles/step-by-step-diagram/STYLE.md) | 連続するコマが、何をするのか、各手順を終えたときどう見えるはずかを示す。 |
| 12 | [データダッシュボード・デザイン](../../styles/data-dashboard/STYLE.md) | 現在値・基準値・推移を、ひと目で見渡し比較できるように配置する。 |

</details>

<details>
<summary>ピクセルの制約とプロシージャル・グラフィックス (10)</summary>

| # | スタイルカード | スタイルの特徴 |
| ---: | --- | --- |
| 1 | [ピクセルアート](../../styles/pixel-art/STYLE.md) | 固定のピクセルグリッド上に意図して色を集め、シルエットと細部を組み立てる。 |
| 2 | [1 ビット・ディザリング](../../styles/one-bit-dither/STYLE.md) | 二つのピクセル値が、密度の文様的な変化によって中間調をつくり出す。 |
| 3 | [アスキーアート](../../styles/ascii-art/STYLE.md) | 等幅文字が、その字形とインキの密度によって陰影と方向をつくる。 |
| 4 | [パーティクルシステムと群れのグラフィックス](../../styles/particle-flocking/STYLE.md) | 多数の小さな粒子が、向きを揃え、集まり、分かれて、より大きな動く形になる。 |
| 5 | [ジェネラティブ・フローフィールド・アート](../../styles/flow-field/STYLE.md) | 曲線が方向場に従い、まとまりのある流れ・渦・隙間を形づくる。 |
| 6 | [フラクタル・グラフィックス](../../styles/fractal-art/STYLE.md) | 同じ規則から生成された形が、異なる尺度で繰り返し現れる。 |
| 7 | [不可能図形](../../styles/impossible-geometry/STYLE.md) | 局所的には筋の通る接続が、全体としては存在しえない構造をつくる。 |
| 8 | [プロシージャル・テセレーション](../../styles/voronoi/STYLE.md) | 一致する輪郭、置換タイル、ボロノイ領域が、隙間なく平面を覆う。 |
| 9 | [反応拡散パターン](../../styles/reaction-diffusion/STYLE.md) | 結合した拡散過程が、斑点・枝分かれする帯・迷路状の文様を生み出す。 |
| 10 | [ストリングアート](../../styles/string-art/STYLE.md) | ピンのあいだに張られた直線の糸が、重なりによって曲線の包絡線と陰影の面をつくる。 |

</details>

[すべてのスタイルカード](../../references/style-library.md)

## ツールと技法

**61 のツールと技法。** エージェントは、作品と必要なファイル形式に合わせてツールを組み合わせられます。

<details>
<summary>シーン構築・カメラ・ライティング (8)</summary>

| ツール | できること |
| --- | --- |
| [Three.js](../../catalog/references/threejs.md) | JavaScript でブラウザ上の 3D シーンを構築し、カメラアングルを比較する。 |
| [Babylon.js](../../catalog/references/babylonjs.md) | 物理ベースのマテリアルでインタラクティブな 3D シーンを構築し、対応アセットを GLB として書き出す。 |
| [Blender Python](../../catalog/references/blender.md) | オフラインレンダリング向けに、ジオメトリ・カメラ・マテリアル・ライトをスクリプトで組み立てる。 |
| [Mitsuba](../../catalog/references/mitsuba.md) | ガラスや散乱媒質を通る光の伝播をレンダリングする。 |
| [POV-Ray](../../catalog/references/pov-ray.md) | 解析的な形状とブーリアン立体で定義したシーンをレイトレーシングする。 |
| [OpenSCAD](../../catalog/references/openscad.md) | 寸法のある立体をコードで定義し、断面や投影のためにジオメトリを書き出す。 |
| [FreeCAD](../../catalog/references/freecad.md) | 寸法を与えたスケッチから、パラメトリックな部品とアセンブリを構築する。 |
| [Zdog](../../catalog/references/zdog.md) | 太いパスと回転させたグループから、丸みのある擬似 3D の形をつくる。 |

</details>

<details>
<summary>筆跡・テクスチャ・プロシージャル・グラフィックス (15)</summary>

| ツール | できること |
| --- | --- |
| [p5.js](../../catalog/references/p5js.md) | JavaScript のスケッチから文様やアニメーションを生成する。 |
| [p5.brush](../../catalog/references/p5-brush.md) | WebGL2 のブラシで、水彩の滲み・ハッチング・鉛筆のような筆跡を描く。 |
| [Rough.js](../../catalog/references/roughjs.md) | 形にラフな輪郭線とハッチングを与える。 |
| [Canvas 2D](../../catalog/references/canvas2d.md) | ブラウザのキャンバスに直接、筆跡やピクセルアートを描く。 |
| [canvas-sketch](../../catalog/references/canvas-sketch.md) | JavaScript のスケッチについて、印刷寸法・乱数シード・フレームのタイミングを制御する。 |
| [Pillow](../../catalog/references/pillow.md) | Python でピクセルの塊を描き、マスクを塗り、ラスター作品を組み立てる。 |
| [NumPy](../../catalog/references/numpy.md) | 紙の目・顔料の分布・マスクを配列として計算する。 |
| [Processing](../../catalog/references/processing.md) | Java モードで静止画やフレーム列を生成する。 |
| [openFrameworks](../../catalog/references/openframeworks.md) | C++ でポリライン・メッシュ・GPU グラフィックスを描く。 |
| [Cinder](../../catalog/references/cinder.md) | 再利用可能な OpenGL のジオメトリとシェーダーで C++ のグラフィックスを構築する。 |
| [nannou](../../catalog/references/nannou.md) | Rust でシミュレーションの状態をジオメトリに変換し、フレームを取り込む。 |
| [GLSL/WebGL](../../catalog/references/glsl-webgl.md) | 頂点シェーダーとフラグメントシェーダーで、テクスチャ・距離場・マテリアルを生成する。 |
| [WGSL/WebGPU](../../catalog/references/wgsl-webgpu.md) | GPU で場の計算を実行し、複数のパスでグラフィックスを生成する。 |
| [regl](../../catalog/references/regl.md) | 再利用可能な JavaScript の描画コマンドを使い、WebGL の繰り返し描画とテクスチャ更新を行う。 |
| [SkSL](../../catalog/references/sksl.md) | Skia の内部にカスタムのマテリアル効果とピクセル効果を追加する。 |

</details>

<details>
<summary>パス・レイヤー・編集可能な作品 (14)</summary>

| ツール | できること |
| --- | --- |
| [SVG](../../catalog/references/svg.md) | ベクターパス・グループ・ライブテキストを編集可能なまま保つ。 |
| [SVG.js](../../catalog/references/svgjs.md) | JavaScript で個々の SVG 要素を作成・調整する。 |
| [svgwrite](../../catalog/references/svgwrite.md) | Python のデータから SVG のパス・再利用可能なシンボル・テキストを書き出す。 |
| [drawsvg](../../catalog/references/drawsvg.md) | Python でベクター曲線・クリッピング領域・再利用可能な定義を構築する。 |
| [Paper.js](../../catalog/references/paperjs.md) | ベジェのハンドルを編集し、ブーリアンのパス演算で形を合成する。 |
| [Fabric.js](../../catalog/references/fabricjs.md) | ドラッグできるキャンバスオブジェクトを作成し、編集可能なシーンを JSON として保存する。 |
| [Konva](../../catalog/references/konva.md) | 形をキャンバスのレイヤーに整理し、選択とリサイズのハンドルを追加する。 |
| [Two.js](../../catalog/references/twojs.md) | SVG・Canvas・WebGL 向けに、2D の形とグループをひとつのシーンツリーで管理する。 |
| [PixiJS](../../catalog/references/pixijs.md) | 2D スプライトをコンテナに整理し、アトラスからテクスチャを再利用する。 |
| [Luxor.jl](../../catalog/references/luxor.md) | Julia で精密な 2D のパスと変換を構築する。 |
| [Illustrator](../../catalog/references/illustrator.md) | ネイティブの AI ファイルで、編集可能なパス・テキストフレーム・アートボードを作成する。 |
| [Inkscape](../../catalog/references/inkscape.md) | SVG の曲線・個々のオブジェクト・テキストを整える。 |
| [Aseprite](../../catalog/references/aseprite.md) | 固定パレット・レイヤー・個々のアニメーションフレームでスプライト素材を編集する。 |
| [Krita](../../catalog/references/krita.md) | デジタルペインティングをレイヤー構造のラスター文書として編集可能に保つ。 |

</details>

<details>
<summary>書体・チャート・図版 (19)</summary>

| ツール | できること |
| --- | --- |
| [HTML/CSS](../../catalog/references/html-css.md) | ライブテキストとレイヤー化した画像素材で、ポスターやページを組む。 |
| [Typst](../../catalog/references/typst.md) | 複数ページにわたって数式・図版・キャプションを組版する。 |
| [TikZ/PGF](../../catalog/references/tikz.md) | TeX 文書の中に、アンカーで位置を定めたベクター図を描く。 |
| [Asymptote](../../catalog/references/asymptote.md) | 正確な座標から、数学的な曲線・幾何図形・数式ラベルを描く。 |
| [Matplotlib](../../catalog/references/matplotlib.md) | Python で、軸と注釈を制御した静的な科学図版を作成する。 |
| [Seaborn](../../catalog/references/seaborn.md) | 統計プロットとファセットで、分布を示しグループを比較する。 |
| [R](../../catalog/references/r.md) | R の基本グラフィックスで統計量を計算し、図を描く。 |
| [ggplot2](../../catalog/references/ggplot2.md) | 重ねたマーク・スケール・ファセットで R のチャートを組み立てる。 |
| [Gnuplot](../../catalog/references/gnuplot.md) | スクリプトで軸と範囲を指定し、関数や測定値をプロットする。 |
| [D3](../../catalog/references/d3.md) | データをマークに結び付け、ブラウザ向けのカスタムグラフィックスと注釈をつくる。 |
| [ECharts](../../catalog/references/echarts.md) | 凡例とタイムラインを連動させたブラウザ向けのチャートとダッシュボードを構築する。 |
| [Plotly](../../catalog/references/plotly.md) | ズーム・ホバー値・複数パネルを備えたインタラクティブなプロットを作成する。 |
| [Bokeh](../../catalog/references/bokeh.md) | 同じデータソースを共有するブラウザ上のチャート間で、選択を連動させる。 |
| [Observable Plot](../../catalog/references/observable-plot.md) | マーク・ファセット・注釈レイヤーから、説明のためのチャートを組み立てる。 |
| [Vega](../../catalog/references/vega.md) | チャートのデータフロー・マーク・スケール・インタラクションを記述する。 |
| [Vega-Lite](../../catalog/references/vega-lite.md) | チャートのレイヤー・比較・ファセットを簡潔な仕様で記述する。 |
| [Mermaid](../../catalog/references/mermaid.md) | フロー・シーケンス・状態遷移をテキストで記述する。 |
| [Graphviz](../../catalog/references/graphviz.md) | ノード・エッジ・制約からグラフを自動レイアウトする。 |
| [D2](../../catalog/references/d2.md) | 名前付きのコンテナと接続でアーキテクチャ図を記述する。 |

</details>

<details>
<summary>合成・ラスタライズ・書き出し (5)</summary>

| ツール | できること |
| --- | --- |
| [resvg](../../catalog/references/resvg.md) | 作成した SVG を目標寸法で PNG にレンダリングする。 |
| [ImageMagick](../../catalog/references/imagemagick.md) | コマンドラインからラスター画像とアルファチャンネルを切り抜き・連結・加工する。 |
| [Cairo](../../catalog/references/cairo.md) | PNG・SVG・PDF にまたがって、パス・クリップ・合成コマンドを再利用する。 |
| [Skia](../../catalog/references/skia.md) | パスと画像レイヤーをフィルター付きで合成し、あるいはコマンドを記録して再生する。 |
| [GIMP](../../catalog/references/gimp.md) | 選択した領域を、編集可能なラスターレイヤーとマスクで合成する。 |

</details>

[ツールと技法の選び方](../../references/tool-selection.md)

## 書体

**31 のフォント資源、25 のファミリー、8 言語。** カタログには、対応言語・テキストの役割・スタイルタグ・推奨の組み合わせが載っています。

<p align="center">
  <a href="../../assets/font-specimens.png"><img src="../../assets/font-specimens.png" width="1120" alt="8 言語それぞれに 3 書体ずつ。簡体字中国語、日本語、韓国語、アラビア語、英語、フランス語、スペイン語、ロシア語"></a>
</p>

[フォントガイド](../../fonts/README.md)

## 関連資料

| パス | 内容 |
| --- | --- |
| [ドキュメント](../../docs/README.md) | インストール、ショーケースの手順解説、ワークベンチ・ガイド、技術仕様 |
| [Skill のエントリ](../../SKILL.md) | 描画ワークフローと手法のリファレンス |
| [描画ワークフロー](../../references/workflow.md) | ブリーフと構図検討から、独立したレビューと最終修正まで |
| [ショーケース一覧](../../examples/README.md) | 2K 画像、プロンプト、編集可能なソース、再実行手順 |
| [実行例](../../docs/execution-examples.md) | ショーケース作品を再実行し、完成画像をワークベンチで開くためのコマンド |
| [ワークベンチ・ガイド](../../docs/workbench-guide.md) | レイヤーとパラメータの編集、注釈、バージョン比較、書き出し |
| [スタイルライブラリ](../../references/style-library.md) | スタイルカードと技法の解説 |
| [ツールリファレンス](../../catalog/references/) | 描画ツールと技術ガイド |
| [フォントガイド](../../fonts/README.md) | フォントカタログとワークベンチ用フォント |
| [実行コマンド](../../runtime/README.md) | ローカルランナー、依存関係の設定、書き出しツール |

[Apache License 2.0](../../LICENSE) · [サードパーティ通知](../../THIRD_PARTY_NOTICES.md)
