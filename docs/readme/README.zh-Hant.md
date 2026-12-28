<h1 align="center">🖼️ Code2Image Master</h1>

<p align="center">
  <strong>一套強大的創作工具包，以 Skill 的形式讓 coding agent 把你的想法畫成可編輯的作品。</strong>
</p>

<p align="center">
  <a href="#亮點">亮點</a> ·
  <a href="#社群">社群</a> ·
  <a href="#安裝">安裝</a> ·
  <a href="#快速上手">快速上手</a> ·
  <a href="#互動式工作台">互動式工作台</a> ·
  <a href="#作品">作品</a> ·
  <a href="#畫風">畫風</a> ·
  <a href="#工具與技法">工具與技法</a> ·
  <a href="#字體">字體</a> ·
  <a href="../../docs/README.md">文件</a>
</p>

<p align="center">
  <a href="../../README.md"><kbd>English</kbd></a>
  <a href="README.zh-CN.md"><kbd>简体中文</kbd></a>
  <kbd><strong>繁體中文</strong></kbd>
  <a href="README.ja.md"><kbd>日本語</kbd></a>
  <a href="README.ko.md"><kbd>한국어</kbd></a>
  <a href="README.fr.md"><kbd>Français</kbd></a>
  <a href="README.es.md"><kbd>Español</kbd></a>
  <a href="README.ru.md"><kbd>Русский</kbd></a>
  <a href="README.ar.md"><kbd>العربية</kbd></a>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## 亮點

- **支援 101 種風格、61 項工具與技法，以及覆蓋 8 種語言的 31 種字體。** 藝術繪畫、平面設計、科研可視化和 3D 場景，一套工具全覆蓋。
- **草稿定章法，正稿幾番推敲。** 獨立評審 Agent 看圖定位問題，繪圖 Agent 改稿、出圖、再送審。
- **用計算塑造畫面。** 3D 場景試機位，逆運動學定姿態，並計算遮擋、光照、支撐、形變、折射和液體形態。
- **開啟工作台，直接改圖。** 改文字、移圖層、調參數，批註直接落在畫上。

## 社群

社群用 Code2Image Master 做出來的作品：

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="../../assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="白牆上探出的波斯菊與雛菊照片，下方是同一畫面的油畫棒重繪，配手寫短句 Bloom where you are planted"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">Easya 在 X 上的介紹</a>：把照片重繪成油畫棒明信片，每張配一句手寫短句，蓋一枚紅色印章。該貼文已有 <b>45K+</b> 瀏覽和 <b>1K+</b> 按讚。
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="../../assets/community/sharedinventions-style-gallery.jpg" width="135" alt="Code2Image 風格畫廊頁面，展示 Marks, lines and grain 一組的風格樣圖網格"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">Code2Image 風格畫廊</a>：Shared Inventions 把整個風格庫鋪在一頁上，101 種畫風各配一張樣圖，點進去就是它所依據的風格卡。
</td>
</tr>
</table>

用它畫了什麼？歡迎送出 Pull Request 加到這裡！

## 安裝

### 交給 Agent 安裝

把下面一句發給 Codex 或 Claude Code。Agent 完成安裝和驗證後，直接進入[快速上手](#快速上手)。

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>使用 NPX Skills 安裝</strong></summary>

自行安裝 Code2Image Master 時優先使用這種方式。需要 Node.js 22 或更高版本和 npm。

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

Skill 會裝到 `.agents/skills/code2image-master`。在該目錄安裝執行依賴。

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>手動安裝</strong></summary>

執行下面的命令，下載倉庫並安裝依賴。需要 Git、Node.js 22 或更高版本和 npm。

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

在倉庫根目錄按你使用的宿主選擇一組註冊命令。

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

查詢石墨素描風格，確認安裝成功。

```sh
node scripts/c2i.mjs styles show graphite
```

[環境準備](../../docs/installation.md)

</details>

## 快速上手

### 創作圖像

把下面的提示詞發給你的 coding agent，畫出第一幅作品。

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### 復跑作品

每個 Showcase 都附有原始碼和復跑說明。要復跑[《借來的手》](../../examples/borrowed-hands/README.md)，請從倉庫根目錄執行下面的命令。

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[作品索引](../../examples/README.md)

## 互動式工作台

成圖後，可以讓 agent 開啟互動式工作台。在瀏覽器中可以用圖層面板編輯獨立文字，點選或框選位置寫批註，也可以修改已登記的繪圖參數。點擊更新後，可以比較成圖版本，或將最新版本匯出為 PNG 或原始碼包。

<p align="center">
  <a href="../../assets/workbench-scientific-results.png"><img src="../../assets/workbench-scientific-results.png" width="1120" alt="英文 Code2Image Master 工作台，科研結果圖的標題文字方塊已選中，圖層面板顯示文字屬性"></a>
</p>

[在工作台開啟示例](../../docs/execution-examples.md#how-much-evidence-fits--多少证据才够) · [工作台使用指南](../../docs/workbench-guide.md)

## 作品

十個風格大類共 101 幅原創作品。點圖開啟 2K JPEG，點作品名查看原始題目、可編輯原始碼及復跑命令。

[作品總索引](../../examples/README.md) · [風格庫](../../references/style-library.md)

### 筆跡、線條與顆粒

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/borrowed-hands/showcase.jpg"><img src="../../assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="懸掛鯨骨下兩位修復師交接骨骼"></a><br><sub><b>石墨素描</b><br><a href="../../examples/borrowed-hands/README.md">借來的手</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/after-the-curtain/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="空劇院裡拾花的舞臺工人"></a><br><sub><b>炭筆</b><br><a href="../../examples/after-the-curtain/README.md">幕布靜下來以後</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-blue-the-sea-sent/showcase.jpg"><img src="../../assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="潮池兩塊岩石之間的鈷藍玻璃"></a><br><sub><b>彩鉛</b><br><a href="../../examples/a-blue-the-sea-sent/README.md">海寄來的藍</a></sub></td>
    <td align="center"><a href="../../examples/spring-beneath-the-bridge/showcase.jpg"><img src="../../assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="鉚接鐵路橋下的飛燕"></a><br><sub><b>鋼筆畫</b><br><a href="../../examples/spring-beneath-the-bridge/README.md">橋腹裡的春天</a></sub></td>
    <td align="center"><a href="../../examples/the-wind-through-the-coats/showcase.jpg"><img src="../../assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="兩名養路工在風中交接橙色外套"></a><br><sub><b>馬克筆</b><br><a href="../../examples/the-wind-through-the-coats/README.md">風從衣服裡經過</a></sub></td>
    <td align="center"><a href="../../examples/night-beneath-the-surface/showcase.jpg"><img src="../../assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="從地衣覆蓋的石面飛起的蛾"></a><br><sub><b>點描</b><br><a href="../../examples/night-beneath-the-surface/README.md">地表之下的夜</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="從門口望進無人的小溫室。坡屋頂覆著雪，左上方少了一塊玻璃。淡金色斜光落在木臺的三隻陶盆和兩棵綠苗上，窗外是藍灰色的雪堆。"></a><br><sub><b>蠟筆</b><br><a href="../../examples/the-greenhouse-after-the-snow/README.md">雪後的溫室</a></sub></td>
    <td align="center"><a href="../../examples/a-constellation-in-cold-storage/showcase.jpg"><img src="../../assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="冷藏室裡被手電照亮的白色晚香玉"></a><br><sub><b>粉筆素描</b><br><a href="../../examples/a-constellation-in-cold-storage/README.md">冷藏室裡的星群</a></sub></td>
    <td align="center"><a href="../../examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="../../assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="鸚鵡螺剖殼倚在紙捲上，幹海藻從殼內垂到紙面"></a><br><sub><b>銀尖筆素描</b><br><a href="../../examples/tides-in-a-trace-of-salt/README.md">鹽跡上的潮汐</a></sub></td>
    <td align="center"><a href="../../examples/a-belated-embrace/showcase.jpg"><img src="../../assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="一條連續線畫出站口閘機、行李與相擁的兩個人"></a><br><sub><b>連續線描</b><br><a href="../../examples/a-belated-embrace/README.md">遲到的擁抱</a></sub></td>
  </tr>
</table>

### 顏料、色層與塑形

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="白鷺從晨霧中的水稻梯田起飛"></a><br><sub><b>水彩</b><br><a href="../../examples/the-rice-fields-hold-the-sky/README.md">稻田托住天空</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/before-the-whiteout/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="畫面右側，深色雲杉立在細長的岩石小島上，倒映於平靜的灰色湖水中。左側斜掠的雪幕間露出淡淡的山脊，下方的水面泛起一帶淺藍色冷光。"></a><br><sub><b>水粉</b><br><a href="../../examples/before-the-whiteout/README.md">白茫降臨之前</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-pool-in-winter/showcase.jpg"><img src="../../assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="兩名看護員在空泳池中收起紅色泳道線"></a><br><sub><b>丙烯畫</b><br><a href="../../examples/the-pool-in-winter/README.md">冬天的泳池</a></sub></td>
    <td align="center"><a href="../../examples/a-bell-full-of-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="黎明時分，木托架上的舊銅鐘裡盛著雨水"></a><br><sub><b>油畫／厚塗</b><br><a href="../../examples/a-bell-full-of-rain/README.md">盛滿雨水的鐘</a></sub></td>
    <td align="center"><a href="../../examples/the-windfall/showcase.jpg"><img src="../../assets/showcase-thumbs/the-windfall.jpg" width="176" alt="血橙從裂開的木箱滾下石板坡"></a><br><sub><b>油畫棒</b><br><a href="../../examples/the-windfall/README.md">滾落的橙子</a></sub></td>
    <td align="center"><a href="../../examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="暮色中，狐狸停在草叢與尚有餘溫的沙丘之間"></a><br><sub><b>粉彩</b><br><a href="../../examples/where-the-dunes-keep-the-day/README.md">沙丘留住白晝</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-shadow-of-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="看護員在石樓梯的投影下清掃溼落花"></a><br><sub><b>鋼筆淡彩</b><br><a href="../../examples/the-shadow-of-the-stair/README.md">樓梯投下的影子</a></sub></td>
    <td align="center"><a href="../../examples/the-falcons-hood/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="學徒縫補皮眼罩，隼站在棲架上注視"></a><br><sub><b>蛋彩畫</b><br><a href="../../examples/the-falcons-hood/README.md">隼的眼罩</a></sub></td>
    <td align="center"><a href="../../examples/the-orchard-on-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="一位穿陶紅色衣服的工人一手扶著掛果的樹枝，一手向下遞榲桲。下方穿藍衣的工人坐在石上伸手接果，身旁放著編籃。遠處的山坡上分佈著果樹和村落。"></a><br><sub><b>溼壁畫</b><br><a href="../../examples/the-orchard-on-the-stair/README.md">樓梯上的果園</a></sub></td>
    <td align="center"><a href="../../examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="亮釉木馬上方，一排燈泡由亮到暗"></a><br><sub><b>噴槍插畫</b><br><a href="../../examples/the-last-turn-of-the-carousel/README.md">旋轉木馬的最後一圈</a></sub></td>
  </tr>
</table>

### 分色、製版與壓印

<table>
  <tr>
    <td align="center"><a href="../../examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="../../assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="室內自行車場的彎道上，三名騎手以單色網點印出"></a><br><sub><b>網點印刷</b><br><a href="../../examples/the-velodrome-holds-its-breath/README.md">屏息的自行車場</a></sub></td>
    <td align="center"><a href="../../examples/the-winter-conservatory/showcase.jpg"><img src="../../assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="冬日鐵架玻璃溫室裡，棕櫚葉伸向走道"></a><br><sub><b>蝕刻版畫</b><br><a href="../../examples/the-winter-conservatory/README.md">冬日溫室</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-in-negative/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="藍底白紙上的斷銀杏枝，扇形葉片彼此透疊"></a><br><sub><b>藍曬</b><br><a href="../../examples/the-garden-in-negative/README.md">負片裡的花園</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-sail-comes-down/showcase.jpg"><img src="../../assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="兩名船員在繫泊的漁船上降下被風鼓起的帆"></a><br><sub><b>木刻版畫</b><br><a href="../../examples/the-sail-comes-down/README.md">降下風帆</a></sub></td>
    <td align="center"><a href="../../examples/night-garden/showcase.jpg"><img src="../../assets/showcase-thumbs/night-garden.jpg" width="240" alt="靛藍和硃紅雙色的夜間花園海報，飛蛾在花上取食"></a><br><sub><b>Riso</b><br><a href="../../examples/night-garden/README.md">夜間花園</a></sub></td>
    <td align="center"><a href="../../examples/the-umbrella-crossing/showcase.jpg"><img src="../../assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="雨中的斑馬線上，一大一小兩把紅黃傘混在人群裡"></a><br><sub><b>絲網印刷</b><br><a href="../../examples/the-umbrella-crossing/README.md">雨傘過街</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-field-before-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="落雪前，三匹馬轉向幹砌石牆的缺口"></a><br><sub><b>石版畫</b><br><a href="../../examples/the-field-before-snow/README.md">落雪前的原野</a></sub></td>
    <td align="center"><a href="../../examples/the-watchmakers-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="微光中，開啟的懷錶和一枚齒輪躺在黑布上"></a><br><sub><b>銅版美柔汀</b><br><a href="../../examples/the-watchmakers-midnight/README.md">鐘錶匠的午夜</a></sub></td>
    <td align="center"><a href="../../examples/the-tide-erases-the-path/showcase.jpg"><img src="../../assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="漲潮的水緣下，一串腳印逐漸消失"></a><br><sub><b>單版畫</b><br><a href="../../examples/the-tide-erases-the-path/README.md">潮水抹去來路</a></sub></td>
  </tr>
</table>

### 摺疊、拼合與工藝表面

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-hares-between-the-rows/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="淺色冬季田壟間的兩隻深色剪紙野兔，一隻伏臥，一隻騰躍"></a><br><sub><b>剪紙</b><br><a href="../../examples/the-hares-between-the-rows/README.md">田壟間的野兔</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lost-mitten/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="雨天的洗衣房裡，孩子伸手接回亮色手套"></a><br><sub><b>紙拼貼</b><br><a href="../../examples/the-lost-mitten/README.md">遺失的手套</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-gorge-opens/showcase.jpg"><img src="../../assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="摺紙峽谷之間，一座紅紙橋橫跨河面"></a><br><sub><b>紙雕</b><br><a href="../../examples/the-gorge-opens/README.md">峽谷展開</a></sub></td>
    <td align="center"><a href="../../examples/the-kingfishers-wake/showcase.jpg"><img src="../../assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="藍橙相間的刺繡翠鳥從水紋中飛起，嘴裡叼著一條銀魚"></a><br><sub><b>刺繡</b><br><a href="../../examples/the-kingfishers-wake/README.md">翠鳥留下的水紋</a></sub></td>
    <td align="center"><a href="../../examples/where-the-current-splits/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="滿幅馬賽克中，兩尾叉尾魚彎身繞過灰紫色石頭，周圍青綠色的長排石片隨水流轉彎。"></a><br><sub><b>馬賽克</b><br><a href="../../examples/where-the-current-splits/README.md">水流分岔之處</a></sub></td>
    <td align="center"><a href="../../examples/a-window-for-returning/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="透光彩窗鋪滿畫面。中央偏左的紅船揚著淺色風帆，沿著兩道青綠波浪之間的水道向右駛去，遠處的燈塔被琥珀色和紫色玻璃圍繞。"></a><br><sub><b>彩色玻璃</b><br><a href="../../examples/a-window-for-returning/README.md">歸航之窗</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-flock-through-the-pass/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="織錦掛毯上，羊群從柏樹林間的窄口走向開闊地"></a><br><sub><b>織錦掛毯</b><br><a href="../../examples/the-flock-through-the-pass/README.md">羊群穿過山口</a></sub></td>
    <td align="center"><a href="../../examples/the-first-blossom/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="青釉浮雕鋪滿畫面。左下方伸來的虯枝在斷口處收住，較細的新枝從斷口下方上彎，沿途有小花苞，右上方盛開一朵淺色五瓣梅花。"></a><br><sub><b>陶釉浮雕</b><br><a href="../../examples/the-first-blossom/README.md">第一朵梅花</a></sub></td>
    <td align="center"><a href="../../examples/the-house-above-the-ravine/showcase.jpg"><img src="../../assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="木鑲嵌風景的左上方有一棟小屋和一簇冷杉。淺色臺階向下延伸，在深色懸崖的突起處隱沒。紅褐色與淺色木皮斜向拼出對岸山坡和遠處的山脊。"></a><br><sub><b>木片鑲嵌</b><br><a href="../../examples/the-house-above-the-ravine/README.md">峽谷上的房子</a></sub></td>
    <td align="center"><a href="../../examples/magnolia-at-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="黑色底面上，一條枝幹從左下方彎入，經過一朵小花，托起一朵花瓣呈扇形展開的珠光玉蘭。花心泛金，右方三片落瓣逐漸變小。"></a><br><sub><b>漆器螺鈿</b><br><a href="../../examples/magnolia-at-midnight/README.md">午夜玉蘭</a></sub></td>
  </tr>
</table>

### 地域圖像傳統

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-clouds-leave-a-passage/showcase.jpg"><img src="../../assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="水墨山谷中的歸人走過小橋，遠處山嶺浮出雲氣"></a><br><sub><b>中國水墨</b><br><a href="../../examples/the-clouds-leave-a-passage/README.md">雲開一逕</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="一隻紅色蜻蜓飛離藍綠色荷葉，葉緣翻起處托著一粒雨珠"></a><br><sub><b>工筆重彩</b><br><a href="../../examples/the-lotus-leaf-lets-go/README.md">荷葉將珠放下</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/before-the-deer-crosses/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="一隻淺色斑鹿側立在畫面左側的赭石色河岸上，一隻前蹄屈起，懸在青綠色水流上方。幾處尖峭山石散落在磨蝕的暗紅色底面上。"></a><br><sub><b>敦煌壁畫</b><br><a href="../../examples/before-the-deer-crosses/README.md">鹿未渡河</a></sub></td>
    <td align="center"><a href="../../examples/the-first-ripe-berry/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="暖象牙色畫底上的烏克蘭佩特里基夫卡裝飾畫。青藍色的鳥立在自左下伸向右上的枝條上，長尾掠過粉色花朵下方。回彎的細枝垂下一顆紅果，與向前伸出的鳥喙相隔一線。"></a><br><sub><b>烏克蘭彼得裡基夫卡裝飾畫</b><br><a href="../../examples/the-first-ripe-berry/README.md">第一顆熟漿果</a></sub></td>
    <td align="center"><a href="../../examples/the-vase-holds-the-spring/showcase.jpg"><img src="../../assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="六扇屏風上，粉紅、硃紅、淡青和赭黃牡丹從青花瓷瓶中伸出。兩隻小鳥在青綠色山石上方相向而棲，幾片花瓣飄過上方的折縫。"></a><br><sub><b>朝鮮民畫</b><br><a href="../../examples/the-vase-holds-the-spring/README.md">一瓶留住春天</a></sub></td>
    <td align="center"><a href="../../examples/the-falcon-crosses-the-court/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="波斯細密畫中的獵隼飛過斜向水池，兩側是馴鳥人和宮殿樓廊"></a><br><sub><b>波斯細密畫</b><br><a href="../../examples/the-falcon-crosses-the-court/README.md">隼過庭院</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-river-remembers-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="一條帶有細密色紋的貢德風格大魚轉向褐色水流，小魚群從下方迴旋"></a><br><sub><b>印度貢德繪畫</b><br><a href="../../examples/the-river-remembers-the-rain/README.md">河流記得雨</a></sub></td>
    <td align="center"><a href="../../examples/when-the-balsas-bends/showcase.jpg"><img src="../../assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="青綠河道自左下方入畫，環繞黃褐色梯田與岩石，消失在赭紅與橄欖色山丘間。細枝樹木和蘆草分佈在岸邊，赭色紙面露出樹皮纖維。"></a><br><sub><b>墨西哥阿馬特樹皮紙畫</b><br><a href="../../examples/when-the-balsas-bends/README.md">巴爾薩斯河轉彎處</a></sub></td>
    <td align="center"><a href="../../examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="兩頁羊皮紙攤開，紅藍常春藤沿頁邊伸展。左頁的拉丁文紅題下有一座星夜小城。右頁的野兔前爪抵住彎曲的藤枝，銜繩拖走傾斜的金色 O，藍色字框裡留下同形的裸露底層。"></a><br><sub><b>西歐中世紀彩飾手抄本插畫</b><br><a href="../../examples/the-hare-that-stole-the-moon/README.md">兔子偷走了月亮</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-of-green-tara/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="蓮池和山間花園上方，綠度母端坐蓮臺的藏傳唐卡風格畫作"></a><br><sub><b>藏傳唐卡</b><br><a href="../../examples/the-garden-of-green-tara/README.md">綠度母之園</a></sub></td>
  </tr>
</table>

### 圖形構成與版式

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/after-the-factory/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="紅黑粗野主義工廠海報，大字之間是一道戛然而止的聲波"></a><br><sub><b>粗野主義海報</b><br><a href="../../examples/after-the-factory/README.md">工廠之後</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/at-the-edge-of-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="階梯式天文館立面上方展開扇形星空圖的 Art Deco 海報"></a><br><sub><b>Art Deco</b><br><a href="../../examples/at-the-edge-of-the-sky/README.md">天幕邊緣</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/sound-in-space/showcase.jpg"><img src="../../assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="包豪斯聲學海報，紅色波前向牆面推進，黑色回波向內折返"></a><br><sub><b>包豪斯</b><br><a href="../../examples/sound-in-space/README.md">空間裡的聲音</a></sub></td>
    <td align="center"><a href="../../examples/read-the-city/showcase.jpg"><img src="../../assets/showcase-thumbs/read-the-city.jpg" width="176" alt="黑色大標題與四條紅色轉彎路線組成的 Swiss 排版海報"></a><br><sub><b>Swiss 排版</b><br><a href="../../examples/read-the-city/README.md">讀城</a></sub></td>
    <td align="center"><a href="../../examples/the-open-interval/showcase.jpg"><img src="../../assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="紅、藍、黃、白與黑構成的德斯蒂爾圖案，白色間隔逐漸開啟"></a><br><sub><b>德斯蒂爾</b><br><a href="../../examples/the-open-interval/README.md">敞開的間隔</a></sub></td>
    <td align="center"><a href="../../examples/side-b/showcase.jpg"><img src="../../assets/showcase-thumbs/side-b.jpg" width="176" alt="淡紫底色上的孟菲斯海報，唱片翻到 B 面並帶出珊瑚紅折線"></a><br><sub><b>孟菲斯設計</b><br><a href="../../examples/side-b/README.md">唱片 B 面</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-night-orchard/showcase.jpg"><img src="../../assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="弧形仙人掌枝條托起淺色花朵，旁邊是象牙色標題字的新藝術海報"></a><br><sub><b>新藝術</b><br><a href="../../examples/the-night-orchard/README.md">夜之果園</a></sub></td>
    <td align="center"><a href="../../examples/breath-between-bells/showcase.jpg"><img src="../../assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="兩組以大寫 B 湧起並逐漸收小的群青字形，中間留出長停頓"></a><br><sub><b>字體主導海報</b><br><a href="../../examples/breath-between-bells/README.md">鐘聲之間</a></sub></td>
    <td align="center"><a href="../../examples/room-for-a-pause/showcase.jpg"><img src="../../assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="米白底上的藍色極簡暫停符號，中間留出人的側臉"></a><br><sub><b>極簡平面設計</b><br><a href="../../examples/room-for-a-pause/README.md">留一處停頓</a></sub></td>
    <td align="center"><a href="../../examples/the-still-point/showcase.jpg"><img src="../../assets/showcase-thumbs/the-still-point.jpg" width="176" alt="藍橙色細條紋彎繞著米白色開口的歐普藝術圖案"></a><br><sub><b>歐普藝術</b><br><a href="../../examples/the-still-point/README.md">靜止之點</a></sub></td>
  </tr>
</table>

### 角色表演與敘事插畫

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-weight-of-the-bell/showcase.jpg"><img src="../../assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="漫畫墨線畫出的鐘樓裡，敲鐘人在巨鐘下站穩雙腳拉住繩索"></a><br><sub><b>漫畫墨線</b><br><a href="../../examples/the-weight-of-the-bell/README.md">鐘的重量</a></sub></td>
    <td align="center"><a href="../../examples/the-third-dancer/showcase.jpg"><img src="../../assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="排練室裡兩位舞者牽手，牆上的影子合成一個更大的舞者剪影"></a><br><sub><b>剪影敘事插畫</b><br><a href="../../examples/the-third-dancer/README.md">第三位舞者</a></sub></td>
    <td align="center"><a href="../../examples/an-island-for-two/showcase.jpg"><img src="../../assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="橙色雨衣的人在乾燥的踏石上讓出空位，等抬爪猶豫的小狗過來"></a><br><sub><b>扁平向量插畫</b><br><a href="../../examples/an-island-for-two/README.md">兩個人的小島</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/someone-left-the-light-running/showcase.jpg"><img src="../../assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="無字黑白漫畫。頭戴大簷帽的巡檢員站在電車左側，車窗空無一人。手燈擦亮車頭下沿、一隻車輪和從右下方延伸過來的溼鞋印。"></a><br><sub><b>黑色電影漫畫</b><br><a href="../../examples/someone-left-the-light-running/README.md">有人忘了關燈</a></sub></td>
    <td align="center"><a href="../../examples/one-floor-too-high/showcase.jpg"><img src="../../assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="拿著紅色包裹的快遞員站在樓上門前，回頭看見樓下招手的住戶"></a><br><sub><b>清線漫畫</b><br><a href="../../examples/one-floor-too-high/README.md">多走了一層</a></sub></td>
    <td align="center"><a href="../../examples/the-last-seat-on-the-branch/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="暖橙色圓身貓頭鷹在弧形樹枝上讓出座位，迎接飛來的藍色小鳥"></a><br><sub><b>幾何童書插畫</b><br><a href="../../examples/the-last-seat-on-the-branch/README.md">枝頭最後一個座位</a></sub></td>
    <td align="center"><a href="../../examples/the-city-on-mute/showcase.jpg"><img src="../../assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="巨大的紅色按鍵上有揚聲器和叉號，壓在金色警鐘上。左側鐘座下的深色裂縫穿過屋頂，在藍綠色樓體之間張開一道淺色鋸齒狀缺口。"></a><br><sub><b>社論隱喻插畫</b><br><a href="../../examples/the-city-on-mute/README.md">靜音的城市</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/public-consultation/showcase.jpg"><img src="../../assets/showcase-thumbs/public-consultation.jpg" width="176" alt="銀髮議長坐在木製講臺後微笑。一封信正進入黃銅投口，幾封信沿著透明滑道下行，另一封落向裝滿信件的紙簍。"></a><br><sub><b>諷刺漫畫</b><br><a href="../../examples/public-consultation/README.md">公開徵求意見</a></sub></td>
    <td align="center"><a href="../../examples/the-dandelion-takes-off/showcase.jpg"><img src="../../assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="淺奶油色的小幽靈拖著淡紫色尾擺，懸在隨風彎曲的草尖上方。它抓住彎彎的綠色花莖，右上方的蒲公英種子球向紫色天空放出幾顆帶傘毛的種子。"></a><br><sub><b>Q版卡通渲染</b><br><a href="../../examples/the-dandelion-takes-off/README.md">蒲公英起飛了</a></sub></td>
    <td align="center"><a href="../../examples/the-room-that-holds-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="普通的海邊旅店走廊盡頭，鏡子裡捲起一道藍色海浪"></a><br><sub><b>超現實插畫</b><br><a href="../../examples/the-room-that-holds-the-tide/README.md">把潮水留住的房間</a></sub></td>
    <td align="center"><a href="../../examples/a-place-in-the-sun/showcase.jpg"><img src="../../assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="三格無字連環畫中，咖啡館店員把椅子移進陽光，讓熟客坐下"></a><br><sub><b>無字連環敘事</b><br><a href="../../examples/a-place-in-the-sun/README.md">有陽光的座位</a></sub></td>
  </tr>
</table>

### 空間建模與光照

<table>
  <tr>
    <td align="center"><a href="../../examples/a-window-in-a-pitcher/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="半壺清水和厚玻璃折彎了藍色窗格，檯面上可見玻璃聚起的陽光"></a><br><sub><b>透明材質折射渲染</b><br><a href="../../examples/a-window-in-a-pitcher/README.md">水壺裡的窗</a></sub></td>
    <td align="center"><a href="../../examples/shelter-at-three-ten/showcase.jpg"><img src="../../assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="藍色商鋪屋簷下的小型輪式機器人，旁邊灑著暖燈，面前路面落著雨"></a><br><sub><b>柔光 3D 插畫</b><br><a href="../../examples/shelter-at-three-ten/README.md">凌晨三點十分的屋簷</a></sub></td>
    <td align="center"><a href="../../examples/the-after-hours-radio/showcase.jpg"><img src="../../assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="深色搪瓷臺式收音機，帶衝孔金屬網罩和銀色滾花調諧旋鈕"></a><br><sub><b>寫實產品靜物</b><br><a href="../../examples/the-after-hours-radio/README.md">深夜電臺</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-jar-wont-budge/showcase.jpg"><img src="../../assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="廚房工作台上，黏土浣熊用兩隻爪子使勁擰紅色果醬罐"></a><br><sub><b>黏土定格質感</b><br><a href="../../examples/the-jar-wont-budge/README.md">擰不開的果醬罐</a></sub></td>
    <td align="center"><a href="../../examples/the-glaciers-blue-door/showcase.jpg"><img src="../../assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="低多邊形藍色冰川形成巨大的天然冰拱，下方流過融水"></a><br><sub><b>低多邊形</b><br><a href="../../examples/the-glaciers-blue-door/README.md">冰川的藍門</a></sub></td>
    <td align="center"><a href="../../examples/a-garden-on-three-levels/showcase.jpg"><img src="../../assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="等軸視角的三層屋頂花園，中央水池、臺階和細水渠把花床與園丁連在一起"></a><br><sub><b>等軸插畫</b><br><a href="../../examples/a-garden-on-three-levels/README.md">三層花園</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/last-stop-in-miniature/showcase.jpg"><img src="../../assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="黃昏裡亮著燈的微縮電車停在空候車亭旁，鐵軌和站臺置於包木的模型底座上"></a><br><sub><b>微縮模型渲染</b><br><a href="../../examples/last-stop-in-miniature/README.md">微縮終點站</a></sub></td>
    <td align="center"><a href="../../examples/the-shape-of-a-note/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="線框大提琴的琴板呈銅色、側板呈冷藍色，琴碼和四根琴絃從網格中亮起"></a><br><sub><b>線框渲染</b><br><a href="../../examples/the-shape-of-a-note/README.md">音符的形狀</a></sub></td>
    <td align="center"><a href="../../examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="../../assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="兩條架空纜索越過落日伸向有肋紋的銅色頂棚。青綠色車廂懸在甲板邊，樓梯通往亮著燈的換乘門，鋼製桁架向下隱入雲層。"></a><br><sub><b>模塊化遊戲場景渲染</b><br><a href="../../examples/the-waystation-above-the-cloudline/README.md">雲海上的中轉站</a></sub></td>
  </tr>
</table>

### 科學繪圖與視覺說明

<table>
  <tr>
    <td align="center"><a href="../../examples/the-lamp-that-folds-flat/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="雙片摺疊閱讀燈工程藍圖，含對齊的正投影視圖及三個帶尺寸的摺疊狀態"></a><br><sub><b>工程藍圖</b><br><a href="../../examples/the-lamp-that-folds-flat/README.md">臥鋪摺疊燈</a></sub></td>
    <td align="center"><a href="../../examples/inside-the-last-lifeboat/showcase.jpg"><img src="../../assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="橙色極地救生艇迎著藍色浪頭抬起，剖面露出登艇臺階、座艙和駕駛臺"></a><br><sub><b>剖視圖解</b><br><a href="../../examples/inside-the-last-lifeboat/README.md">最後一艘救生艇的內部</a></sub></td>
    <td align="center"><a href="../../examples/how-much-evidence-fits/showcase.jpg"><img src="../../assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="曲線比較關鍵詞排序和增加重排後在 1、2、4、8 個段落預算下的命中率。預算為四個段落時，兩種方法在 240 題中分別命中 144 題和 192 題。分組條形圖顯示，事實查找題的命中率從 80% 升至 85%，改寫題從 55% 升至 80%，比較題從 45% 升至 75%。環形圖將重排後未命中的 48 題分為三類：24 題名稱混淆，14 題版本錯誤，10 題的正確段落未進入候選集。"></a><br><sub><b>科研結果圖</b><br><a href="../../examples/how-much-evidence-fits/README.md">多少證據才夠？</a></sub></td>
    <td align="center"><a href="../../examples/the-cold-ledger/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="珊瑚色財務圖《The Cold Ledger》，圖表上方繪有整隻梨與剖開的梨。冬季經營利潤從預算虧損 8 萬英鎊，經水果現貨銷售增加 9 萬、合同倉儲增加 5.5 萬、電力成本減少利潤 3 萬和損耗下降增加 2.5 萬，最終盈利 6 萬英鎊。奶油色條顯示現貨銷售使利潤超過零線 1 萬英鎊。資料為示例。"></a><br><sub><b>財務與經營分析圖</b><br><a href="../../examples/the-cold-ledger/README.md">冷庫的賬本</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-watershed-in-morning-light/showcase.jpg"><img src="../../assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="兩條高山冰川的地形暈渲圖，標出融水交匯處與下游峽谷"></a><br><sub><b>地形暈渲地圖</b><br><a href="../../examples/a-watershed-in-morning-light/README.md">塞蘭分水嶺</a></sub></td>
    <td align="center"><a href="../../examples/last-trains-through-the-bay/showcase.jpg"><img src="../../assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="虛構海灣的夜間軌道地圖，四條線路在兩岸之間通過一處共線跨海段"></a><br><sub><b>交通線路圖</b><br><a href="../../examples/last-trains-through-the-bay/README.md">拉奇沃特夜間軌道</a></sub></td>
    <td align="center"><a href="../../examples/the-lens-comes-apart/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="白底上的港口訊號燈爆炸圖。紅柄曲柄從左下方接入青綠色燈框，快門輪、淺綠色玻璃透鏡和三枚螺釘沿虛線向右依次分離。"></a><br><sub><b>爆炸裝配圖</b><br><a href="../../examples/the-lens-comes-apart/README.md">透鏡散開之後</a></sub></td>
    <td align="center"><a href="../../examples/the-cistern-knows-when/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="淺綠色背景上並列著兩個水箱剖面。低水位時，銅浮球下垂，槓桿另一端的深色密封墊抬離進水口，水從口中流出。水位升高後，浮球抬起，槓桿繞支點轉動，密封墊蓋住進水口。"></a><br><sub><b>機制與原理示意圖</b><br><a href="../../examples/the-cistern-knows-when/README.md">水滿之後</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/who-gets-the-night-back/showcase.jpg"><img src="../../assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="深紫色底的圖形統計海報，每個圖符代表十盞路燈。薄荷綠路燈的光束向下，橙色路燈的光線向上。每區有 120 盞，North Hill 已改造 100 盞，East Works 60 盞，Low Quay 80 盞。資料為示意。"></a><br><sub><b>ISOTYPE 圖像統計</b><br><a href="../../examples/who-gets-the-night-back/README.md">誰拿回了夜晚？</a></sub></td>
    <td align="center"><a href="../../examples/the-hour-the-city-cooled/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="虛構城市兩處地點的降溫圖，標註首次低於 30°C 的時點相差三小時"></a><br><sub><b>資料敘事圖</b><br><a href="../../examples/the-hour-the-city-cooled/README.md">城市涼下來的那一小時</a></sub></td>
    <td align="center"><a href="../../examples/a-boat-from-one-sheet/showcase.jpg"><img src="../../assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="摺紙船分步圖，標出兩側折角並在深色背景中展示完成的船身"></a><br><sub><b>分步操作圖解</b><br><a href="../../examples/a-boat-from-one-sheet/README.md">紙船</a></sub></td>
    <td align="center"><a href="../../examples/river-watch/showcase.jpg"><img src="../../assets/showcase-thumbs/river-watch.jpg" width="176" alt="河道觀測儀表板，對比上下游水位、超警戒時段及逐小時讀數"></a><br><sub><b>資料儀表板</b><br><a href="../../examples/river-watch/README.md">河道觀測</a></sub></td>
  </tr>
</table>

### 像素約束與程序圖形

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="像素畫中的積雪調車場，一輛鐵鏽紅維修電車亮著暖窗，車尾裝有收起的吊臂"></a><br><sub><b>像素畫</b><br><a href="../../examples/the-last-tram-beneath-the-snow/README.md">第一班之前</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/a-light-beyond-the-breakers/showcase.jpg"><img src="../../assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="兩色抖動繪製的海上燈塔，翻卷的浪頭截斷扇形光束"></a><br><sub><b>1-bit 抖動</b><br><a href="../../examples/a-light-beyond-the-breakers/README.md">碎浪之外的一盞燈</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/signal-through-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="等寬 ASCII 字符畫，廣播塔從夜間樓群升起，斜雨掃過兩側"></a><br><sub><b>ASCII 字符畫</b><br><a href="../../examples/signal-through-the-rain/README.md">雨中的訊號</a></sub></td>
    <td align="center"><a href="../../examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="粉色暮空中，兩股鳥群繞過鐘樓後重新匯合"></a><br><sub><b>粒子系統與群集圖形</b><br><a href="../../examples/the-flock-opens-around-the-tower/README.md">鳥群在鐘塔前分開</a></sub></td>
    <td align="center"><a href="../../examples/where-the-currents-almost-meet/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="細密的銅色與青色流線繞過中央狹長的暗色留白"></a><br><sub><b>流場生成藝術</b><br><a href="../../examples/where-the-currents-almost-meet/README.md">靜水之間</a></sub></td>
    <td align="center"><a href="../../examples/the-coast-at-every-scale/showcase.jpg"><img src="../../assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="赭色分形海岸包含大岬角、鉤狀沙嘴和封閉潮池，外側是一片深色靜海"></a><br><sub><b>分形圖形</b><br><a href="../../examples/the-coast-at-every-scale/README.md">迴旋海岸</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/every-landing-is-higher/showcase.jpg"><img src="../../assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="不可能幾何圖，四段上行樓梯圍成一圈，最後通回同一間暖亮的閱覽室"></a><br><sub><b>不可能幾何</b><br><a href="../../examples/every-landing-is-higher/README.md">閉館之後</a></sub></td>
    <td align="center"><a href="../../examples/on-either-side-of-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="岸鳥與魚沿斜向潮線交替出現，彼此共用輪廓的鑲嵌圖案"></a><br><sub><b>程序化鑲嵌</b><br><a href="../../examples/on-either-side-of-the-tide/README.md">潮線</a></sub></td>
    <td align="center"><a href="../../examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="以反應擴散繪製的退水鹽湖，稀疏鹽斑向密集的藍綠色溼地邊緣過渡"></a><br><sub><b>反應擴散紋樣</b><br><a href="../../examples/after-the-salt-lake-withdrew/README.md">最後一道溼岸</a></sub></td>
    <td align="center"><a href="../../examples/the-bridge-under-moonlight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="淺色繞線勾出的月夜石拱橋，稀疏倒影與橋拱圍成近圓形暗部"></a><br><sub><b>繞線畫</b><br><a href="../../examples/the-bridge-under-moonlight/README.md">月下的拱橋</a></sub></td>
  </tr>
</table>

## 畫風

**10 個大類、101 種畫風。** 每種都有風格卡和技法，說明先處理哪些特徵、怎樣繪製、看圖時檢查什麼。風格卡也可以組合。

<details>
<summary>筆跡、線條與顆粒 (10)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [石墨素描](../../styles/graphite/STYLE.md) | 柔和的石墨灰階和細排線表現體積的緩慢轉折。 |
| 2 | [炭筆](../../styles/charcoal/STYLE.md) | 粉質炭黑連成大片暗部，擦去炭粉後露出亮部。 |
| 3 | [彩鉛](../../styles/colored-pencil/STYLE.md) | 層疊的彩色筆觸順著形體轉折，保留可見的紙紋。 |
| 4 | [鋼筆畫](../../styles/pen-drawing/STYLE.md) | 用線條粗細區分邊緣，以有方向的排線表現體積。 |
| 5 | [馬克筆](../../styles/marker/STYLE.md) | 寬闊的斜頭筆帶概括平面，筆觸疊壓處顏色更深。 |
| 6 | [點描](../../styles/stippling/STYLE.md) | 通過點的疏密變化形成明暗和體積。 |
| 7 | [蠟筆](../../styles/crayon/STYLE.md) | 蠟質筆觸擦過凸起的紙紋，重壓處顏色更飽滿。 |
| 8 | [粉筆素描](../../styles/chalk-drawing/STYLE.md) | 有色紙承擔中間調，白色粉筆提亮受光面。 |
| 9 | [銀尖筆素描](../../styles/silverpoint/STYLE.md) | 在處理過的底面上用纖細銀線疊出微妙灰階。 |
| 10 | [連續線描](../../styles/continuous-line/STYLE.md) | 一根連貫的線勾勒姿態，再用迴轉交代遮擋關係。 |

</details>

<details>
<summary>顏料、色層與塑形 (10)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [水彩](../../styles/watercolor/STYLE.md) | 透明色層、紙面留白，以及清晰與暈開的邊緣。 |
| 2 | [水粉](../../styles/gouache/STYLE.md) | 啞光厚色把明暗歸納成色塊，淺色細節可蓋在深色上。 |
| 3 | [丙烯畫](../../styles/acrylic/STYLE.md) | 快乾色層既能薄塗罩色，也能用清晰的不透明筆觸覆蓋前一層。 |
| 4 | [油畫／厚塗](../../styles/oil-impasto/STYLE.md) | 厚重筆觸順著形體走，隆起的顏料脊會接住亮光。 |
| 5 | [油畫棒](../../styles/oil-pastel/STYLE.md) | 厚實的油性色層可以拖擦相混，也可以刮開上層露出銳利痕跡。 |
| 6 | [粉彩](../../styles/soft-pastel/STYLE.md) | 冷暖粉質筆觸並置，在形體轉折處柔和混合。 |
| 7 | [鋼筆淡彩](../../styles/pen-wash/STYLE.md) | 墨線確定結構，半透明的暈染貫穿各部分的明暗。 |
| 8 | [蛋彩畫](../../styles/egg-tempera/STYLE.md) | 淺色底上的細密快乾筆觸層層疊加，塑造細微體積。 |
| 9 | [溼壁畫](../../styles/fresco/STYLE.md) | 寬大的形體適合在牆面遠觀，分段繪製的溼灰泥沿輪廓接合。 |
| 10 | [噴槍插畫](../../styles/airbrush/STYLE.md) | 細霧噴塗形成平滑漸變，遮罩保住需要銳利的邊緣。 |

</details>

<details>
<summary>分色、製版與壓印 (9)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [網點印刷](../../styles/halftone/STYLE.md) | 規則網點的大小隨明暗變化，從稀疏亮部過渡到密實暗部。 |
| 2 | [蝕刻版畫](../../styles/etching/STYLE.md) | 蝕刻凹槽印出纖細線條，交叉疊加後形成深暗部。 |
| 3 | [藍曬](../../styles/cyanotype/STYLE.md) | 淺色剪影浮在普魯士藍底上，物體離紙處的邊緣更柔和。 |
| 4 | [木刻版畫](../../styles/woodcut/STYLE.md) | 刻出的白色刀痕穿過實墨色塊，隨形體轉折。 |
| 5 | [Riso](../../styles/riso/STYLE.md) | 多種專色油墨分別印製，疊印處形成新顏色並保留印刷顆粒。 |
| 6 | [絲網印刷](../../styles/screenprint/STYLE.md) | 平整的專色色塊沿模板形成的清晰邊界相接。 |
| 7 | [石版畫](../../styles/lithography/STYLE.md) | 顆粒狀蠟筆痕跡和流動的石版墨水色層出現在同一張印面上。 |
| 8 | [銅版美柔汀](../../styles/mezzotint/STYLE.md) | 天鵝絨般的深黑底上，刮磨過的銅版區域印出平滑亮部。 |
| 9 | [單版畫](../../styles/monotype/STYLE.md) | 推抹溼墨留下寬闊而有方向的痕跡，主要畫面在一次轉印中形成。 |

</details>

<details>
<summary>摺疊、拼合與工藝表面 (10)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [剪紙](../../styles/papercut/STYLE.md) | 鏤空和留下的紙橋相互咬合，形成連成一體的剪影。 |
| 2 | [紙拼貼](../../styles/paper-collage/STYLE.md) | 紙片彼此疊壓，剪邊、撕邊和疊層交界各有質感。 |
| 3 | [紙雕](../../styles/paper-sculpture/STYLE.md) | 摺痕、露出的紙邊和投影交代紙層之間的深度。 |
| 4 | [刺繡](../../styles/embroidery/STYLE.md) | 成排針腳順著形體走，疊起的繡線高出底布。 |
| 5 | [馬賽克](../../styles/mosaic/STYLE.md) | 成排鑲嵌小片隨形體轉向，片間可見勾縫。 |
| 6 | [彩色玻璃](../../styles/stained-glass/STYLE.md) | 鉛條勾出輪廓，圍合能透過彩色光線的玻璃片。 |
| 7 | [織錦掛毯](../../styles/brocade-tapestry/STYLE.md) | 織錦通過附加紋線重複圖案，掛毯則用分區緯線織出相鄰色塊。 |
| 8 | [陶釉浮雕](../../styles/ceramic-glaze-relief/STYLE.md) | 釉料在凹槽裡積聚，凸起的邊緣接住亮光。 |
| 9 | [木片鑲嵌](../../styles/wood-marquetry/STYLE.md) | 齊平拼接的木皮靠不同的木紋方向和色澤區分各個面。 |
| 10 | [漆器螺鈿](../../styles/mother-of-pearl-lacquer/STYLE.md) | 拋光漆面襯著閃動虹彩的貝殼嵌片，突出小形狀及輪廓。 |

</details>

<details>
<summary>地域圖像傳統 (10)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [中國水墨](../../styles/chinese-ink/STYLE.md) | 通過墨色濃淡、乾溼筆觸和留白拉開遠近。 |
| 2 | [工筆重彩](../../styles/gongbi/STYLE.md) | 細線勾出形體和遮擋，層層設色形成飽滿色彩。 |
| 3 | [敦煌壁畫](../../styles/dunhuang-mural/STYLE.md) | 構圖隨牆面和時代而變，礦物色層、磨損和露底共同呈現壁畫現存的質感。 |
| 4 | [烏克蘭彼得裡基夫卡裝飾畫](../../styles/petrykivka/STYLE.md) | 花、葉和果實順著枝條展開，單個紋樣由提按筆觸組成。 |
| 5 | [朝鮮民畫](../../styles/korean-minhwa/STYLE.md) | 清楚的輪廓、吉祥象徵和有規律的排布形成民畫的節奏。 |
| 6 | [波斯細密畫](../../styles/persian-miniature/STYLE.md) | 傾斜俯視的庭院、層疊的建築和細線色塊讓多個敘事情節同時可見。 |
| 7 | [印度貢德繪畫](../../styles/gond-painting/STYLE.md) | 成排的點線填入生物輪廓，引導視線沿形體流動。 |
| 8 | [墨西哥阿馬特樹皮紙畫](../../styles/amate-painting/STYLE.md) | 鮮明輪廓、筆繪色彩和露出的樹皮紙構成格雷羅地區的風景與敘事。 |
| 9 | [西歐中世紀彩飾手抄本插畫](../../styles/medieval-manuscript-illumination/STYLE.md) | 界線排定的文字、裝飾首字母、金箔和頁邊插圖共同構成手抄本頁面。 |
| 10 | [藏傳唐卡](../../styles/tibetan-thangka/STYLE.md) | 布面上的宗教人物遵循對應畫派的比例、持物及位置規範。 |

</details>

<details>
<summary>圖形構成與版式 (10)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [粗野主義海報](../../styles/brutalist-poster/STYLE.md) | 超大字形、外露網格和突兀裁切形成直接的視覺層級。 |
| 2 | [Art Deco](../../styles/art-deco/STYLE.md) | 階梯形和放射形結構在剪影、邊框和字形中反覆呼應。 |
| 3 | [包豪斯](../../styles/bauhaus/STYLE.md) | 文字、幾何形與照片通過大小及位置變化組織在同一版面。 |
| 4 | [Swiss 排版](../../styles/swiss-typography/STYLE.md) | 非對稱版面用統一的欄線和基線對齊訊息。 |
| 5 | [德斯蒂爾](../../styles/de-stijl/STYLE.md) | 橫豎線框住大小不一的矩形色塊和留白。 |
| 6 | [孟菲斯設計](../../styles/memphis-design/STYLE.md) | 偏心構圖、對比色和活潑紋樣形成輕快的版面節奏。 |
| 7 | [新藝術](../../styles/art-nouveau/STYLE.md) | 有機曲線從主體延伸到邊框和字形。 |
| 8 | [字體主導海報](../../styles/typographic-poster/STYLE.md) | 字形、斷行和留白讓文字本身成為主體畫面。 |
| 9 | [極簡平面設計](../../styles/minimalist-graphic-design/STYLE.md) | 一個主要反差配合充足留白，把視線集中在一條訊息上。 |
| 10 | [歐普藝術](../../styles/op-art/STYLE.md) | 規則網格局部偏移，讓平面看起來隆起、凹陷或移動。 |

</details>

<details>
<summary>角色表演與敘事插畫 (11)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [漫畫墨線](../../styles/comic-inking/STYLE.md) | 粗細漸變的墨線、實黑色塊和刻意留白表現重量與動作。 |
| 2 | [剪影敘事插畫](../../styles/silhouette-narrative/STYLE.md) | 實色輪廓、接觸點和肢體之間的空隙交代動作。 |
| 3 | [扁平向量插畫](../../styles/flat-vector-illustration/STYLE.md) | 相疊的平塗色塊和清楚的負形表現姿態與前後關係。 |
| 4 | [黑色電影漫畫](../../styles/noir-comics/STYLE.md) | 大面積單色暗部與局部光線只顯出必要細節，營造懸念。 |
| 5 | [清線漫畫](../../styles/ligne-claire/STYLE.md) | 均勻的輪廓線和平塗色讓人物、道具與環境都清晰可讀。 |
| 6 | [幾何童書插畫](../../styles/geometric-picture-book/STYLE.md) | 少量反覆出現的幾何形讓角色在不同姿勢和頁面中保持辨識度。 |
| 7 | [社論隱喻插畫](../../styles/editorial-metaphor/STYLE.md) | 熟悉的物體發生意外互動，把抽象觀點變成可見的情節。 |
| 8 | [諷刺漫畫](../../styles/caricature/STYLE.md) | 有選擇地誇張五官、表情或姿態，讓人物性格與諷刺意味一眼可見。 |
| 9 | [Q版卡通渲染](../../styles/cel-shading/STYLE.md) | 大頭短身配合邊緣利落的陰影色塊，形成 Q 版卡通效果。 |
| 10 | [超現實插畫](../../styles/surreal-illustration/STYLE.md) | 用一致的透視和光線，讓尺度、身份或空間的超現實變化顯得可信。 |
| 11 | [無字連環敘事](../../styles/wordless-sequential-art/STYLE.md) | 反覆出現的道具和視線關係串起分格，畫面獨立講完故事。 |

</details>

<details>
<summary>空間建模與光照 (9)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [透明材質折射渲染](../../styles/transparent-refraction/STYLE.md) | 背景細節的偏移與色調變化顯出透明物的形狀和壁厚。 |
| 2 | [柔光 3D 插畫](../../styles/soft-3d/STYLE.md) | 寬大的光源和柔和的接觸陰影交代模型相接的位置。 |
| 3 | [寫實產品靜物](../../styles/product-still-life/STYLE.md) | 經過控制的棚拍反射凸顯產品的表面質感、倒角和輪廓。 |
| 4 | [黏土定格質感](../../styles/claymation/STYLE.md) | 手捏表面、可見接縫和壓扁的接觸處呈現黏土偶質感。 |
| 5 | [低多邊形](../../styles/low-poly/STYLE.md) | 少量多邊形麵塑造輪廓，光線區分各個切面。 |
| 6 | [等軸插畫](../../styles/isometric/STYLE.md) | 三個軸向等比例縮短，平行邊保持平行，物體在各處保持同樣的比例。 |
| 7 | [微縮模型渲染](../../styles/miniature-diorama/STYLE.md) | 實體底座、比例一致的小道具和選擇性對焦讓場景像微縮模型。 |
| 8 | [線框渲染](../../styles/wireframe-rendering/STYLE.md) | 可見網格線勾勒表面曲率和截面的變化。 |
| 9 | [模塊化遊戲場景渲染](../../styles/modular-game-environment/STYLE.md) | 可複用的 3D 模塊組成可穿行的空間，地標、光照和高差引導路線。 |

</details>

<details>
<summary>科學繪圖與視覺說明 (12)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [工程藍圖](../../styles/blueprint/STYLE.md) | 對齊的正投影視圖和尺寸標註從多個方向說明同一物體。 |
| 2 | [剖視圖解](../../styles/cutaway-diagram/STYLE.md) | 通過局部剖切顯露裝配體內部的通道和接觸關係。 |
| 3 | [科研結果圖](../../styles/scientific-results-figures/STYLE.md) | 在可比較的尺度上展示觀測值、效應估計和不確定性，並明確分析單位。 |
| 4 | [財務與經營分析圖](../../styles/financial-business-charts/STYLE.md) | 用統一的口徑和基準比較實際值、預算、預測或變化來源。 |
| 5 | [地形暈渲地圖](../../styles/shaded-relief-map/STYLE.md) | 用地形高程的光影表現山脊、河谷和流域。 |
| 6 | [交通線路圖](../../styles/transit-map/STYLE.md) | 簡化的線路和醒目的換乘符號讓人容易順著站點讀路線。 |
| 7 | [爆炸裝配圖](../../styles/exploded-assembly/STYLE.md) | 零件沿裝配軸分開擺放，保持安裝位置和連接關係清晰。 |
| 8 | [機制與原理示意圖](../../styles/mechanism-principle-diagrams/STYLE.md) | 箭頭、接觸點和訊號路徑說明輸入如何引起響應。 |
| 9 | [ISOTYPE 圖像統計](../../styles/isotype/STYLE.md) | 重複的圖示各代表同樣數量，單個圖示的單位由圖例標明。 |
| 10 | [資料敘事圖](../../styles/data-story/STYLE.md) | 一連串帶標註的資料對比引導讀者看出結論。 |
| 11 | [分步操作圖解](../../styles/step-by-step-diagram/STYLE.md) | 連續分圖說明每步怎麼做，以及操作後應出現的狀態。 |
| 12 | [資料儀表板](../../styles/data-dashboard/STYLE.md) | 將當前值、基準與趨勢並列組織，便於快速瀏覽和比較。 |

</details>

<details>
<summary>像素約束與程序圖形 (10)</summary>

| # | 風格卡 | 風格特點 |
| ---: | --- | --- |
| 1 | [像素畫](../../styles/pixel-art/STYLE.md) | 在固定像素網格上用成組色塊構成輪廓和細節。 |
| 2 | [1-bit 抖動](../../styles/one-bit-dither/STYLE.md) | 只用兩種像素值，通過不同疏密的圖案表現中間調。 |
| 3 | [ASCII 字符畫](../../styles/ascii-art/STYLE.md) | 等寬字符憑藉字形和墨量差異表現明暗與方向。 |
| 4 | [粒子系統與群集圖形](../../styles/particle-flocking/STYLE.md) | 許多小粒子對齊、聚攏或分流，形成更大的運動輪廓。 |
| 5 | [流場生成藝術](../../styles/flow-field/STYLE.md) | 曲線沿方向場行進，形成連續的流線、渦旋和間隙。 |
| 6 | [分形圖形](../../styles/fractal-art/STYLE.md) | 用同一條生成規則，讓相關形狀在不同尺度反覆出現。 |
| 7 | [不可能幾何](../../styles/impossible-geometry/STYLE.md) | 各處接合看起來合理，連成整體後卻構成無法存在的空間。 |
| 8 | [程序化鑲嵌](../../styles/voronoi/STYLE.md) | 通過輪廓相吻的圖塊、替換式拼磚或 Voronoi 單元鋪滿平面。 |
| 9 | [反應擴散紋樣](../../styles/reaction-diffusion/STYLE.md) | 耦合的擴散過程生成斑點、分叉條帶或迷宮狀紋樣。 |
| 10 | [繞線畫](../../styles/string-art/STYLE.md) | 釘點間的直線繞線相互疊加，形成曲線包絡和明暗層次。 |

</details>

[全部畫風](../../references/style-library.md)

## 工具與技法

**61 項工具與技法。** Agent 可以按畫面需求和交付格式搭配使用。

<details>
<summary>建模、機位與光照 (8)</summary>

| 工具 | 用途 |
| --- | --- |
| [Three.js](../../catalog/references/threejs.md) | 用 JavaScript 搭建瀏覽器 3D 場景並比較機位。 |
| [Babylon.js](../../catalog/references/babylonjs.md) | 搭建使用物理材質的互動式 3D 場景，將支援的素材匯出為 GLB。 |
| [Blender Python](../../catalog/references/blender.md) | 用 Python 設定幾何體、相機、材質和燈光，離線渲染。 |
| [Mitsuba](../../catalog/references/mitsuba.md) | 渲染光線在玻璃和散射介質中的傳播。 |
| [POV-Ray](../../catalog/references/pov-ray.md) | 用光線追蹤渲染由解析幾何和布爾實體構成的場景。 |
| [OpenSCAD](../../catalog/references/openscad.md) | 用程式碼定義尺寸明確的實體，匯出剖切或投影所需的幾何。 |
| [FreeCAD](../../catalog/references/freecad.md) | 用帶尺寸的草圖建立參數化零件和裝配體。 |
| [Zdog](../../catalog/references/zdog.md) | 用粗路徑和可旋轉的組構造圓潤的偽 3D 圖形。 |

</details>

<details>
<summary>筆觸、紋理與程序圖形 (15)</summary>

| 工具 | 用途 |
| --- | --- |
| [p5.js](../../catalog/references/p5js.md) | 用 JavaScript 生成圖案和動畫。 |
| [p5.brush](../../catalog/references/p5-brush.md) | 用 WebGL2 筆刷繪製水彩暈染、排線和鉛筆筆觸。 |
| [Rough.js](../../catalog/references/roughjs.md) | 為圖形生成手繪輪廓和排線。 |
| [Canvas 2D](../../catalog/references/canvas2d.md) | 在瀏覽器畫布上直接繪製筆觸和像素畫。 |
| [canvas-sketch](../../catalog/references/canvas-sketch.md) | 管理 JavaScript 繪圖的印刷尺寸、隨機種子和幀時間。 |
| [Pillow](../../catalog/references/pillow.md) | 用 Python 繪製像素簇和遮罩，生成點陣圖作品。 |
| [NumPy](../../catalog/references/numpy.md) | 用陣列計算紙張顆粒、顏料分佈和遮罩。 |
| [Processing](../../catalog/references/processing.md) | 用 Java 模式生成靜幀或幀序列。 |
| [openFrameworks](../../catalog/references/openframeworks.md) | 用 C++ 繪製折線、網格和 GPU 圖形。 |
| [Cinder](../../catalog/references/cinder.md) | 用可複用的 OpenGL 幾何和著色器實現 C++ 繪圖。 |
| [nannou](../../catalog/references/nannou.md) | 用 Rust 將模擬狀態轉成幾何圖形並捕獲畫面。 |
| [GLSL/WebGL](../../catalog/references/glsl-webgl.md) | 用頂點和片元著色器生成紋理、距離場和材質。 |
| [WGSL/WebGPU](../../catalog/references/wgsl-webgpu.md) | 在 GPU 上計算場資料，並通過多趟渲染生成圖形。 |
| [regl](../../catalog/references/regl.md) | 用可複用的 JavaScript 繪製命令執行 WebGL 重複繪圖和紋理更新。 |
| [SkSL](../../catalog/references/sksl.md) | 在 Skia 中實現自定義材質和像素效果。 |

</details>

<details>
<summary>路徑、圖層與可編輯圖稿 (14)</summary>

| 工具 | 用途 |
| --- | --- |
| [SVG](../../catalog/references/svg.md) | 保留可編輯的向量路徑、分組和文字。 |
| [SVG.js](../../catalog/references/svgjs.md) | 用 JavaScript 逐個建立和調整 SVG 元素。 |
| [svgwrite](../../catalog/references/svgwrite.md) | 從 Python 資料生成 SVG 路徑、可複用符號和文字。 |
| [drawsvg](../../catalog/references/drawsvg.md) | 用 Python 構造向量曲線、裁切區域和可複用定義。 |
| [Paper.js](../../catalog/references/paperjs.md) | 編輯貝塞爾手柄，通過路徑布爾運算組合形狀。 |
| [Fabric.js](../../catalog/references/fabricjs.md) | 建立可拖動的畫布物件，將可編輯場景存為 JSON。 |
| [Konva](../../catalog/references/konva.md) | 將圖形組織成畫布圖層，新增選取和縮放手柄。 |
| [Two.js](../../catalog/references/twojs.md) | 用同一套 2D 場景樹管理圖形和分組，可用 SVG、Canvas 或 WebGL 渲染。 |
| [PixiJS](../../catalog/references/pixijs.md) | 將 2D 精靈組織到容器中，從紋理圖集複用素材。 |
| [Luxor.jl](../../catalog/references/luxor.md) | 用 Julia 構造精確的二維路徑和座標變換。 |
| [Illustrator](../../catalog/references/illustrator.md) | 在 AI 原始檔中保留可編輯的路徑、文字方塊和畫板。 |
| [Inkscape](../../catalog/references/inkscape.md) | 編輯 SVG 曲線、獨立物件和文字。 |
| [Aseprite](../../catalog/references/aseprite.md) | 用固定色板、圖層和獨立幀編輯像素精靈。 |
| [Krita](../../catalog/references/krita.md) | 將數字繪畫保留為可編輯的分層點陣圖文件。 |

</details>

<details>
<summary>排版、圖表與圖解 (19)</summary>

| 工具 | 用途 |
| --- | --- |
| [HTML/CSS](../../catalog/references/html-css.md) | 用可編輯的文字和圖像素材排版海報與頁面。 |
| [Typst](../../catalog/references/typst.md) | 編排跨頁的公式、插圖和圖注。 |
| [TikZ/PGF](../../catalog/references/tikz.md) | 在 TeX 文件中用節點和錨點繪製向量圖。 |
| [Asymptote](../../catalog/references/asymptote.md) | 用精確座標繪製數學曲線、幾何圖和公式標註。 |
| [Matplotlib](../../catalog/references/matplotlib.md) | 用 Python 繪製可精確控制座標軸和標註的科研圖。 |
| [Seaborn](../../catalog/references/seaborn.md) | 用統計圖和分面展示分佈、比較不同組。 |
| [R](../../catalog/references/r.md) | 用 R 進行統計計算並通過基礎繪圖功能出圖。 |
| [ggplot2](../../catalog/references/ggplot2.md) | 在 R 中用圖層、標度和分面構建圖表。 |
| [Gnuplot](../../catalog/references/gnuplot.md) | 用腳本設定座標軸和範圍，繪製函數與測量資料。 |
| [D3](../../catalog/references/d3.md) | 將資料綁定到圖形元素，定製瀏覽器圖表和標註。 |
| [ECharts](../../catalog/references/echarts.md) | 搭建帶聯動圖例和時間軸的瀏覽器圖表與儀表板。 |
| [Plotly](../../catalog/references/plotly.md) | 製作支援縮放、懸停讀數和多面板的互動圖表。 |
| [Bokeh](../../catalog/references/bokeh.md) | 讓共享資料來源的瀏覽器圖表聯動選中項。 |
| [Observable Plot](../../catalog/references/observable-plot.md) | 用圖形元素、分面和標註層製作解釋型圖表。 |
| [Vega](../../catalog/references/vega.md) | 宣告圖表的資料流、圖形元素、標度和互動。 |
| [Vega-Lite](../../catalog/references/vega-lite.md) | 用簡潔的宣告描述圖表疊層、指標比較和分面。 |
| [Mermaid](../../catalog/references/mermaid.md) | 用文本描述流程、時序和狀態轉換。 |
| [Graphviz](../../catalog/references/graphviz.md) | 根據節點、連接和約束自動排布關係圖。 |
| [D2](../../catalog/references/d2.md) | 用命名容器和連接關係描述架構圖。 |

</details>

<details>
<summary>合成、柵格化與匯出 (5)</summary>

| 工具 | 用途 |
| --- | --- |
| [resvg](../../catalog/references/resvg.md) | 把 SVG 渲染為指定尺寸的 PNG。 |
| [ImageMagick](../../catalog/references/imagemagick.md) | 通過命令行裁切、拼接點陣圖並處理透明通道。 |
| [Cairo](../../catalog/references/cairo.md) | 複用路徑、裁切和合成指令，輸出 PNG、SVG 或 PDF。 |
| [Skia](../../catalog/references/skia.md) | 通過濾鏡合成路徑和圖像圖層，也可記錄繪製指令以供回放。 |
| [GIMP](../../catalog/references/gimp.md) | 使用可編輯的點陣圖圖層和遮罩合成選定區域。 |

</details>

[工具與技法選用](../../references/tool-selection.md)

## 字體

**31 個字體資源、25 個字體家族，覆蓋 8 種語言。** 每款字體都登記語言、用途、風格標籤和搭配建議。

<p align="center">
  <a href="../../assets/font-specimens.png"><img src="../../assets/font-specimens.png" width="1120" alt="八種語言各三款字體樣張：簡體中文、日語、韓語、阿拉伯語、英語、法語、西班牙語和俄語"></a>
</p>

[選字指南](../../fonts/README.md)

## 資源

| 目錄 | 內容 |
| --- | --- |
| [文件索引](../../docs/README.md) | 安裝、作品復跑、工作台使用指南和技術契約 |
| [Skill 入口](../../SKILL.md) | 繪製流程和方法參考 |
| [繪製流程](../../references/workflow.md) | 從理解題目、設計草稿到獨立評審和正稿修訂 |
| [作品索引](../../examples/README.md) | 2K 展示圖、題目、可編輯原始碼和復跑說明 |
| [執行示例](../../docs/execution-examples.md) | 從原始碼復跑作品並在工作台開啟成圖的命令 |
| [工作台使用指南](../../docs/workbench-guide.md) | 圖層和參數編輯、批註、版本對比與匯出 |
| [風格庫](../../references/style-library.md) | 風格卡及對應技法 |
| [工具參考](../../catalog/references/) | 繪圖工具和實現說明 |
| [字體指南](../../fonts/README.md) | 字體目錄和工作台字體 |
| [執行命令](../../runtime/README.md) | 本地執行、依賴準備和匯出工具 |

[Apache License 2.0](../../LICENSE) · [第三方資源說明](../../THIRD_PARTY_NOTICES.md)
