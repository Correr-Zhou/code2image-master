<h1 align="center">🖼️ Code2Image Master</h1>

<p align="center">
  <strong>一套强大的创作工具包，以 Skill 的形式让 coding agent 把你的想法画成可编辑的作品。</strong>
</p>

<p align="center">
  <a href="#亮点">亮点</a> ·
  <a href="#社区">社区</a> ·
  <a href="#安装">安装</a> ·
  <a href="#快速上手">快速上手</a> ·
  <a href="#交互式工作台">交互式工作台</a> ·
  <a href="#作品">作品</a> ·
  <a href="#画风">画风</a> ·
  <a href="#工具与技法">工具与技法</a> ·
  <a href="#字体">字体</a> ·
  <a href="../../docs/README.md">文档</a>
</p>

<p align="center">
  <a href="../../README.md"><kbd>English</kbd></a>
  <kbd><strong>简体中文</strong></kbd>
  <a href="README.zh-Hant.md"><kbd>繁體中文</kbd></a>
  <a href="README.ja.md"><kbd>日本語</kbd></a>
  <a href="README.ko.md"><kbd>한국어</kbd></a>
  <a href="README.fr.md"><kbd>Français</kbd></a>
  <a href="README.es.md"><kbd>Español</kbd></a>
  <a href="README.ru.md"><kbd>Русский</kbd></a>
  <a href="README.ar.md"><kbd>العربية</kbd></a>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## 亮点

- **支持 101 种风格、61 项工具与技法，以及覆盖 8 种语言的 31 种字体。** 艺术绘画、平面设计、科研可视化和 3D 场景，一套工具全覆盖。
- **草稿定章法，正稿几番推敲。** 独立评审 Agent 看图定位问题，绘图 Agent 改稿、出图、再送审。
- **用计算塑造画面。** 3D 场景试机位，逆运动学定姿态，并计算遮挡、光照、支撑、形变、折射和液体形态。
- **打开工作台，直接改图。** 改文字、移图层、调参数，批注直接落在画上。

## 社区

社区用 Code2Image Master 做出来的作品：

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="../../assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="白墙上探出的波斯菊与雏菊照片，下方是同一画面的油画棒重绘，配手写短句 Bloom where you are planted"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">Easya 在 X 上的介绍</a>：把照片重绘成油画棒明信片，每张配一句手写短句，盖一枚红色印章。该帖已有 <b>45K+</b> 浏览和 <b>1K+</b> 点赞。
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="../../assets/community/sharedinventions-style-gallery.jpg" width="135" alt="Code2Image 风格画廊页面，展示 Marks, lines and grain 一组的风格样图网格"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">Code2Image 风格画廊</a>：Shared Inventions 把整个风格库铺在一页上，101 种画风各配一张样图，点进去就是它所依据的风格卡。
</td>
</tr>
</table>

用它画了什么？欢迎提 PR 加到这里！

## 安装

### 交给 Agent 安装

把下面一句发给 Codex 或 Claude Code。Agent 完成安装和验证后，直接进入[快速上手](#快速上手)。

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>使用 NPX Skills 安装</strong></summary>

自行安装 Code2Image Master 时优先使用这种方式。需要 Node.js 22 或更高版本和 npm。

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

Skill 会装到 `.agents/skills/code2image-master`。在该目录安装运行依赖。

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>手动安装</strong></summary>

运行下面的命令，下载仓库并安装依赖。需要 Git、Node.js 22 或更高版本和 npm。

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

在仓库根目录按你使用的宿主选择一组注册命令。

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

查询石墨素描风格，确认安装成功。

```sh
node scripts/c2i.mjs styles show graphite
```

[环境准备](../../docs/installation.md)

</details>

## 快速上手

### 创作图像

把下面的提示词发给你的 coding agent，画出第一幅作品。

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### 复跑作品

每个 Showcase 都附有源码和复跑说明。要复跑[《借来的手》](../../examples/borrowed-hands/README.md)，请从仓库根目录执行下面的命令。

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[作品索引](../../examples/README.md)

## 交互式工作台

成图后，可以让 agent 打开交互式工作台。在浏览器中可以用图层面板编辑独立文字，点选或框选位置写批注，也可以修改已登记的绘图参数。点击更新后，可以比较成图版本，或将最新版本导出为 PNG 或源码包。

<p align="center">
  <a href="../../assets/workbench-scientific-results.png"><img src="../../assets/workbench-scientific-results.png" width="1120" alt="英文 Code2Image Master 工作台，科研结果图的标题文本框已选中，图层面板显示文字属性"></a>
</p>

[在工作台打开示例](../../docs/execution-examples.md#how-much-evidence-fits--多少证据才够) · [工作台使用指南](../../docs/workbench-guide.md)

## 作品

十个风格大类共 101 幅原创作品。点图打开 2K JPEG，点作品名查看原始题目、可编辑源码及复跑命令。

[作品总索引](../../examples/README.md) · [风格库](../../references/style-library.md)

### 笔迹、线条与颗粒

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/borrowed-hands/showcase.jpg"><img src="../../assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="悬挂鲸骨下两位修复师交接骨骼"></a><br><sub><b>石墨素描</b><br><a href="../../examples/borrowed-hands/README.md">借来的手</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/after-the-curtain/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="空剧院里拾花的舞台工人"></a><br><sub><b>炭笔</b><br><a href="../../examples/after-the-curtain/README.md">幕布静下来以后</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-blue-the-sea-sent/showcase.jpg"><img src="../../assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="潮池两块岩石之间的钴蓝玻璃"></a><br><sub><b>彩铅</b><br><a href="../../examples/a-blue-the-sea-sent/README.md">海寄来的蓝</a></sub></td>
    <td align="center"><a href="../../examples/spring-beneath-the-bridge/showcase.jpg"><img src="../../assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="铆接铁路桥下的飞燕"></a><br><sub><b>钢笔画</b><br><a href="../../examples/spring-beneath-the-bridge/README.md">桥腹里的春天</a></sub></td>
    <td align="center"><a href="../../examples/the-wind-through-the-coats/showcase.jpg"><img src="../../assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="两名养路工在风中交接橙色外套"></a><br><sub><b>马克笔</b><br><a href="../../examples/the-wind-through-the-coats/README.md">风从衣服里经过</a></sub></td>
    <td align="center"><a href="../../examples/night-beneath-the-surface/showcase.jpg"><img src="../../assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="从地衣覆盖的石面飞起的蛾"></a><br><sub><b>点描</b><br><a href="../../examples/night-beneath-the-surface/README.md">地表之下的夜</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="从门口望进无人的小温室。坡屋顶覆着雪，左上方少了一块玻璃。淡金色斜光落在木台的三只陶盆和两棵绿苗上，窗外是蓝灰色的雪堆。"></a><br><sub><b>蜡笔</b><br><a href="../../examples/the-greenhouse-after-the-snow/README.md">雪后的温室</a></sub></td>
    <td align="center"><a href="../../examples/a-constellation-in-cold-storage/showcase.jpg"><img src="../../assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="冷藏室里被手电照亮的白色晚香玉"></a><br><sub><b>粉笔素描</b><br><a href="../../examples/a-constellation-in-cold-storage/README.md">冷藏室里的星群</a></sub></td>
    <td align="center"><a href="../../examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="../../assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="鹦鹉螺剖壳倚在纸卷上，干海藻从壳内垂到纸面"></a><br><sub><b>银尖笔素描</b><br><a href="../../examples/tides-in-a-trace-of-salt/README.md">盐迹上的潮汐</a></sub></td>
    <td align="center"><a href="../../examples/a-belated-embrace/showcase.jpg"><img src="../../assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="一条连续线画出站口闸机、行李与相拥的两个人"></a><br><sub><b>连续线描</b><br><a href="../../examples/a-belated-embrace/README.md">迟到的拥抱</a></sub></td>
  </tr>
</table>

### 颜料、色层与塑形

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="白鹭从晨雾中的水稻梯田起飞"></a><br><sub><b>水彩</b><br><a href="../../examples/the-rice-fields-hold-the-sky/README.md">稻田托住天空</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/before-the-whiteout/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="画面右侧，深色云杉立在细长的岩石小岛上，倒映于平静的灰色湖水中。左侧斜掠的雪幕间露出淡淡的山脊，下方的水面泛起一带浅蓝色冷光。"></a><br><sub><b>水粉</b><br><a href="../../examples/before-the-whiteout/README.md">白茫降临之前</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-pool-in-winter/showcase.jpg"><img src="../../assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="两名看护员在空泳池中收起红色泳道线"></a><br><sub><b>丙烯画</b><br><a href="../../examples/the-pool-in-winter/README.md">冬天的泳池</a></sub></td>
    <td align="center"><a href="../../examples/a-bell-full-of-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="黎明时分，木托架上的旧铜钟里盛着雨水"></a><br><sub><b>油画／厚涂</b><br><a href="../../examples/a-bell-full-of-rain/README.md">盛满雨水的钟</a></sub></td>
    <td align="center"><a href="../../examples/the-windfall/showcase.jpg"><img src="../../assets/showcase-thumbs/the-windfall.jpg" width="176" alt="血橙从裂开的木箱滚下石板坡"></a><br><sub><b>油画棒</b><br><a href="../../examples/the-windfall/README.md">滚落的橙子</a></sub></td>
    <td align="center"><a href="../../examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="暮色中，狐狸停在草丛与尚有余温的沙丘之间"></a><br><sub><b>粉彩</b><br><a href="../../examples/where-the-dunes-keep-the-day/README.md">沙丘留住白昼</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-shadow-of-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="看护员在石楼梯的投影下清扫湿落花"></a><br><sub><b>钢笔淡彩</b><br><a href="../../examples/the-shadow-of-the-stair/README.md">楼梯投下的影子</a></sub></td>
    <td align="center"><a href="../../examples/the-falcons-hood/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="学徒缝补皮眼罩，隼站在栖架上注视"></a><br><sub><b>蛋彩画</b><br><a href="../../examples/the-falcons-hood/README.md">隼的眼罩</a></sub></td>
    <td align="center"><a href="../../examples/the-orchard-on-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="一位穿陶红色衣服的工人一手扶着挂果的树枝，一手向下递榅桲。下方穿蓝衣的工人坐在石上伸手接果，身旁放着编篮。远处的山坡上分布着果树和村落。"></a><br><sub><b>湿壁画</b><br><a href="../../examples/the-orchard-on-the-stair/README.md">楼梯上的果园</a></sub></td>
    <td align="center"><a href="../../examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="亮釉木马上方，一排灯泡由亮到暗"></a><br><sub><b>喷枪插画</b><br><a href="../../examples/the-last-turn-of-the-carousel/README.md">旋转木马的最后一圈</a></sub></td>
  </tr>
</table>

### 分色、制版与压印

<table>
  <tr>
    <td align="center"><a href="../../examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="../../assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="室内自行车场的弯道上，三名骑手以单色网点印出"></a><br><sub><b>网点印刷</b><br><a href="../../examples/the-velodrome-holds-its-breath/README.md">屏息的自行车场</a></sub></td>
    <td align="center"><a href="../../examples/the-winter-conservatory/showcase.jpg"><img src="../../assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="冬日铁架玻璃温室里，棕榈叶伸向走道"></a><br><sub><b>蚀刻版画</b><br><a href="../../examples/the-winter-conservatory/README.md">冬日温室</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-in-negative/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="蓝底白纸上的断银杏枝，扇形叶片彼此透叠"></a><br><sub><b>蓝晒</b><br><a href="../../examples/the-garden-in-negative/README.md">负片里的花园</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-sail-comes-down/showcase.jpg"><img src="../../assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="两名船员在系泊的渔船上降下被风鼓起的帆"></a><br><sub><b>木刻版画</b><br><a href="../../examples/the-sail-comes-down/README.md">降下风帆</a></sub></td>
    <td align="center"><a href="../../examples/night-garden/showcase.jpg"><img src="../../assets/showcase-thumbs/night-garden.jpg" width="240" alt="靛蓝和朱红双色的夜间花园海报，飞蛾在花上取食"></a><br><sub><b>Riso</b><br><a href="../../examples/night-garden/README.md">夜间花园</a></sub></td>
    <td align="center"><a href="../../examples/the-umbrella-crossing/showcase.jpg"><img src="../../assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="雨中的斑马线上，一大一小两把红黄伞混在人群里"></a><br><sub><b>丝网印刷</b><br><a href="../../examples/the-umbrella-crossing/README.md">雨伞过街</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-field-before-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="落雪前，三匹马转向干砌石墙的缺口"></a><br><sub><b>石版画</b><br><a href="../../examples/the-field-before-snow/README.md">落雪前的原野</a></sub></td>
    <td align="center"><a href="../../examples/the-watchmakers-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="微光中，打开的怀表和一枚齿轮躺在黑布上"></a><br><sub><b>铜版美柔汀</b><br><a href="../../examples/the-watchmakers-midnight/README.md">钟表匠的午夜</a></sub></td>
    <td align="center"><a href="../../examples/the-tide-erases-the-path/showcase.jpg"><img src="../../assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="涨潮的水缘下，一串脚印逐渐消失"></a><br><sub><b>单版画</b><br><a href="../../examples/the-tide-erases-the-path/README.md">潮水抹去来路</a></sub></td>
  </tr>
</table>

### 折叠、拼合与工艺表面

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-hares-between-the-rows/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="浅色冬季田垄间的两只深色剪纸野兔，一只伏卧，一只腾跃"></a><br><sub><b>剪纸</b><br><a href="../../examples/the-hares-between-the-rows/README.md">田垄间的野兔</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lost-mitten/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="雨天的洗衣房里，孩子伸手接回亮色手套"></a><br><sub><b>纸拼贴</b><br><a href="../../examples/the-lost-mitten/README.md">遗失的手套</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-gorge-opens/showcase.jpg"><img src="../../assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="折纸峡谷之间，一座红纸桥横跨河面"></a><br><sub><b>纸雕</b><br><a href="../../examples/the-gorge-opens/README.md">峡谷展开</a></sub></td>
    <td align="center"><a href="../../examples/the-kingfishers-wake/showcase.jpg"><img src="../../assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="蓝橙相间的刺绣翠鸟从水纹中飞起，嘴里叼着一条银鱼"></a><br><sub><b>刺绣</b><br><a href="../../examples/the-kingfishers-wake/README.md">翠鸟留下的水纹</a></sub></td>
    <td align="center"><a href="../../examples/where-the-current-splits/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="满幅马赛克中，两尾叉尾鱼弯身绕过灰紫色石头，周围青绿色的长排石片随水流转弯。"></a><br><sub><b>马赛克</b><br><a href="../../examples/where-the-current-splits/README.md">水流分岔之处</a></sub></td>
    <td align="center"><a href="../../examples/a-window-for-returning/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="透光彩窗铺满画面。中央偏左的红船扬着浅色风帆，沿着两道青绿波浪之间的水道向右驶去，远处的灯塔被琥珀色和紫色玻璃围绕。"></a><br><sub><b>彩色玻璃</b><br><a href="../../examples/a-window-for-returning/README.md">归航之窗</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-flock-through-the-pass/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="织锦挂毯上，羊群从柏树林间的窄口走向开阔地"></a><br><sub><b>织锦挂毯</b><br><a href="../../examples/the-flock-through-the-pass/README.md">羊群穿过山口</a></sub></td>
    <td align="center"><a href="../../examples/the-first-blossom/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="青釉浮雕铺满画面。左下方伸来的虬枝在断口处收住，较细的新枝从断口下方上弯，沿途有小花苞，右上方盛开一朵浅色五瓣梅花。"></a><br><sub><b>陶釉浮雕</b><br><a href="../../examples/the-first-blossom/README.md">第一朵梅花</a></sub></td>
    <td align="center"><a href="../../examples/the-house-above-the-ravine/showcase.jpg"><img src="../../assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="木镶嵌风景的左上方有一栋小屋和一簇冷杉。浅色台阶向下延伸，在深色悬崖的突起处隐没。红褐色与浅色木皮斜向拼出对岸山坡和远处的山脊。"></a><br><sub><b>木片镶嵌</b><br><a href="../../examples/the-house-above-the-ravine/README.md">峡谷上的房子</a></sub></td>
    <td align="center"><a href="../../examples/magnolia-at-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="黑色底面上，一条枝干从左下方弯入，经过一朵小花，托起一朵花瓣呈扇形展开的珠光玉兰。花心泛金，右方三片落瓣逐渐变小。"></a><br><sub><b>漆器螺钿</b><br><a href="../../examples/magnolia-at-midnight/README.md">午夜玉兰</a></sub></td>
  </tr>
</table>

### 地域图像传统

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-clouds-leave-a-passage/showcase.jpg"><img src="../../assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="水墨山谷中的归人走过小桥，远处山岭浮出云气"></a><br><sub><b>中国水墨</b><br><a href="../../examples/the-clouds-leave-a-passage/README.md">云开一径</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="一只红色蜻蜓飞离蓝绿色荷叶，叶缘翻起处托着一粒雨珠"></a><br><sub><b>工笔重彩</b><br><a href="../../examples/the-lotus-leaf-lets-go/README.md">荷叶将珠放下</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/before-the-deer-crosses/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="一只浅色斑鹿侧立在画面左侧的赭石色河岸上，一只前蹄屈起，悬在青绿色水流上方。几处尖峭山石散落在磨蚀的暗红色底面上。"></a><br><sub><b>敦煌壁画</b><br><a href="../../examples/before-the-deer-crosses/README.md">鹿未渡河</a></sub></td>
    <td align="center"><a href="../../examples/the-first-ripe-berry/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="暖象牙色画底上的乌克兰佩特里基夫卡装饰画。青蓝色的鸟立在自左下伸向右上的枝条上，长尾掠过粉色花朵下方。回弯的细枝垂下一颗红果，与向前伸出的鸟喙相隔一线。"></a><br><sub><b>乌克兰彼得里基夫卡装饰画</b><br><a href="../../examples/the-first-ripe-berry/README.md">第一颗熟浆果</a></sub></td>
    <td align="center"><a href="../../examples/the-vase-holds-the-spring/showcase.jpg"><img src="../../assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="六扇屏风上，粉红、朱红、淡青和赭黄牡丹从青花瓷瓶中伸出。两只小鸟在青绿色山石上方相向而栖，几片花瓣飘过上方的折缝。"></a><br><sub><b>朝鲜民画</b><br><a href="../../examples/the-vase-holds-the-spring/README.md">一瓶留住春天</a></sub></td>
    <td align="center"><a href="../../examples/the-falcon-crosses-the-court/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="波斯细密画中的猎隼飞过斜向水池，两侧是驯鸟人和宫殿楼廊"></a><br><sub><b>波斯细密画</b><br><a href="../../examples/the-falcon-crosses-the-court/README.md">隼过庭院</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-river-remembers-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="一条带有细密色纹的贡德风格大鱼转向褐色水流，小鱼群从下方回旋"></a><br><sub><b>印度贡德绘画</b><br><a href="../../examples/the-river-remembers-the-rain/README.md">河流记得雨</a></sub></td>
    <td align="center"><a href="../../examples/when-the-balsas-bends/showcase.jpg"><img src="../../assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="青绿河道自左下方入画，环绕黄褐色梯田与岩石，消失在赭红与橄榄色山丘间。细枝树木和芦草分布在岸边，赭色纸面露出树皮纤维。"></a><br><sub><b>墨西哥阿马特树皮纸画</b><br><a href="../../examples/when-the-balsas-bends/README.md">巴尔萨斯河转弯处</a></sub></td>
    <td align="center"><a href="../../examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="两页羊皮纸摊开，红蓝常春藤沿页边伸展。左页的拉丁文红题下有一座星夜小城。右页的野兔前爪抵住弯曲的藤枝，衔绳拖走倾斜的金色 O，蓝色字框里留下同形的裸露底层。"></a><br><sub><b>西欧中世纪彩饰手抄本插画</b><br><a href="../../examples/the-hare-that-stole-the-moon/README.md">兔子偷走了月亮</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-of-green-tara/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="莲池和山间花园上方，绿度母端坐莲台的藏传唐卡风格画作"></a><br><sub><b>藏传唐卡</b><br><a href="../../examples/the-garden-of-green-tara/README.md">绿度母之园</a></sub></td>
  </tr>
</table>

### 图形构成与版式

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/after-the-factory/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="红黑粗野主义工厂海报，大字之间是一道戛然而止的声波"></a><br><sub><b>粗野主义海报</b><br><a href="../../examples/after-the-factory/README.md">工厂之后</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/at-the-edge-of-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="阶梯式天文馆立面上方展开扇形星空图的 Art Deco 海报"></a><br><sub><b>Art Deco</b><br><a href="../../examples/at-the-edge-of-the-sky/README.md">天幕边缘</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/sound-in-space/showcase.jpg"><img src="../../assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="包豪斯声学海报，红色波前向墙面推进，黑色回波向内折返"></a><br><sub><b>包豪斯</b><br><a href="../../examples/sound-in-space/README.md">空间里的声音</a></sub></td>
    <td align="center"><a href="../../examples/read-the-city/showcase.jpg"><img src="../../assets/showcase-thumbs/read-the-city.jpg" width="176" alt="黑色大标题与四条红色转弯路线组成的 Swiss 排版海报"></a><br><sub><b>Swiss 排版</b><br><a href="../../examples/read-the-city/README.md">读城</a></sub></td>
    <td align="center"><a href="../../examples/the-open-interval/showcase.jpg"><img src="../../assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="红、蓝、黄、白与黑构成的德斯蒂尔图案，白色间隔逐渐打开"></a><br><sub><b>德斯蒂尔</b><br><a href="../../examples/the-open-interval/README.md">敞开的间隔</a></sub></td>
    <td align="center"><a href="../../examples/side-b/showcase.jpg"><img src="../../assets/showcase-thumbs/side-b.jpg" width="176" alt="淡紫底色上的孟菲斯海报，唱片翻到 B 面并带出珊瑚红折线"></a><br><sub><b>孟菲斯设计</b><br><a href="../../examples/side-b/README.md">唱片 B 面</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-night-orchard/showcase.jpg"><img src="../../assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="弧形仙人掌枝条托起浅色花朵，旁边是象牙色标题字的新艺术海报"></a><br><sub><b>新艺术</b><br><a href="../../examples/the-night-orchard/README.md">夜之果园</a></sub></td>
    <td align="center"><a href="../../examples/breath-between-bells/showcase.jpg"><img src="../../assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="两组以大写 B 涌起并逐渐收小的群青字形，中间留出长停顿"></a><br><sub><b>字体主导海报</b><br><a href="../../examples/breath-between-bells/README.md">钟声之间</a></sub></td>
    <td align="center"><a href="../../examples/room-for-a-pause/showcase.jpg"><img src="../../assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="米白底上的蓝色极简暂停符号，中间留出人的侧脸"></a><br><sub><b>极简平面设计</b><br><a href="../../examples/room-for-a-pause/README.md">留一处停顿</a></sub></td>
    <td align="center"><a href="../../examples/the-still-point/showcase.jpg"><img src="../../assets/showcase-thumbs/the-still-point.jpg" width="176" alt="蓝橙色细条纹弯绕着米白色开口的欧普艺术图案"></a><br><sub><b>欧普艺术</b><br><a href="../../examples/the-still-point/README.md">静止之点</a></sub></td>
  </tr>
</table>

### 角色表演与叙事插画

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-weight-of-the-bell/showcase.jpg"><img src="../../assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="漫画墨线画出的钟楼里，敲钟人在巨钟下站稳双脚拉住绳索"></a><br><sub><b>漫画墨线</b><br><a href="../../examples/the-weight-of-the-bell/README.md">钟的重量</a></sub></td>
    <td align="center"><a href="../../examples/the-third-dancer/showcase.jpg"><img src="../../assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="排练室里两位舞者牵手，墙上的影子合成一个更大的舞者剪影"></a><br><sub><b>剪影叙事插画</b><br><a href="../../examples/the-third-dancer/README.md">第三位舞者</a></sub></td>
    <td align="center"><a href="../../examples/an-island-for-two/showcase.jpg"><img src="../../assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="橙色雨衣的人在干燥的踏石上让出空位，等抬爪犹豫的小狗过来"></a><br><sub><b>扁平矢量插画</b><br><a href="../../examples/an-island-for-two/README.md">两个人的小岛</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/someone-left-the-light-running/showcase.jpg"><img src="../../assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="无字黑白漫画。头戴大檐帽的巡检员站在电车左侧，车窗空无一人。手灯擦亮车头下沿、一只车轮和从右下方延伸过来的湿鞋印。"></a><br><sub><b>黑色电影漫画</b><br><a href="../../examples/someone-left-the-light-running/README.md">有人忘了关灯</a></sub></td>
    <td align="center"><a href="../../examples/one-floor-too-high/showcase.jpg"><img src="../../assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="拿着红色包裹的快递员站在楼上门前，回头看见楼下招手的住户"></a><br><sub><b>清线漫画</b><br><a href="../../examples/one-floor-too-high/README.md">多走了一层</a></sub></td>
    <td align="center"><a href="../../examples/the-last-seat-on-the-branch/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="暖橙色圆身猫头鹰在弧形树枝上让出座位，迎接飞来的蓝色小鸟"></a><br><sub><b>几何童书插画</b><br><a href="../../examples/the-last-seat-on-the-branch/README.md">枝头最后一个座位</a></sub></td>
    <td align="center"><a href="../../examples/the-city-on-mute/showcase.jpg"><img src="../../assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="巨大的红色按键上有扬声器和叉号，压在金色警钟上。左侧钟座下的深色裂缝穿过屋顶，在蓝绿色楼体之间张开一道浅色锯齿状缺口。"></a><br><sub><b>社论隐喻插画</b><br><a href="../../examples/the-city-on-mute/README.md">静音的城市</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/public-consultation/showcase.jpg"><img src="../../assets/showcase-thumbs/public-consultation.jpg" width="176" alt="银发议长坐在木制讲台后微笑。一封信正进入黄铜投口，几封信沿着透明滑道下行，另一封落向装满信件的纸篓。"></a><br><sub><b>讽刺漫画</b><br><a href="../../examples/public-consultation/README.md">公开征求意见</a></sub></td>
    <td align="center"><a href="../../examples/the-dandelion-takes-off/showcase.jpg"><img src="../../assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="浅奶油色的小幽灵拖着淡紫色尾摆，悬在随风弯曲的草尖上方。它抓住弯弯的绿色花茎，右上方的蒲公英种子球向紫色天空放出几颗带伞毛的种子。"></a><br><sub><b>Q版卡通渲染</b><br><a href="../../examples/the-dandelion-takes-off/README.md">蒲公英起飞了</a></sub></td>
    <td align="center"><a href="../../examples/the-room-that-holds-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="普通的海边旅店走廊尽头，镜子里卷起一道蓝色海浪"></a><br><sub><b>超现实插画</b><br><a href="../../examples/the-room-that-holds-the-tide/README.md">把潮水留住的房间</a></sub></td>
    <td align="center"><a href="../../examples/a-place-in-the-sun/showcase.jpg"><img src="../../assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="三格无字连环画中，咖啡馆店员把椅子移进阳光，让熟客坐下"></a><br><sub><b>无字连环叙事</b><br><a href="../../examples/a-place-in-the-sun/README.md">有阳光的座位</a></sub></td>
  </tr>
</table>

### 空间建模与光照

<table>
  <tr>
    <td align="center"><a href="../../examples/a-window-in-a-pitcher/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="半壶清水和厚玻璃折弯了蓝色窗格，台面上可见玻璃聚起的阳光"></a><br><sub><b>透明材质折射渲染</b><br><a href="../../examples/a-window-in-a-pitcher/README.md">水壶里的窗</a></sub></td>
    <td align="center"><a href="../../examples/shelter-at-three-ten/showcase.jpg"><img src="../../assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="蓝色商铺屋檐下的小型轮式机器人，旁边洒着暖灯，面前路面落着雨"></a><br><sub><b>柔光 3D 插画</b><br><a href="../../examples/shelter-at-three-ten/README.md">凌晨三点十分的屋檐</a></sub></td>
    <td align="center"><a href="../../examples/the-after-hours-radio/showcase.jpg"><img src="../../assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="深色搪瓷台式收音机，带冲孔金属网罩和银色滚花调谐旋钮"></a><br><sub><b>写实产品静物</b><br><a href="../../examples/the-after-hours-radio/README.md">深夜电台</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-jar-wont-budge/showcase.jpg"><img src="../../assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="厨房工作台上，黏土浣熊用两只爪子使劲拧红色果酱罐"></a><br><sub><b>黏土定格质感</b><br><a href="../../examples/the-jar-wont-budge/README.md">拧不开的果酱罐</a></sub></td>
    <td align="center"><a href="../../examples/the-glaciers-blue-door/showcase.jpg"><img src="../../assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="低多边形蓝色冰川形成巨大的天然冰拱，下方流过融水"></a><br><sub><b>低多边形</b><br><a href="../../examples/the-glaciers-blue-door/README.md">冰川的蓝门</a></sub></td>
    <td align="center"><a href="../../examples/a-garden-on-three-levels/showcase.jpg"><img src="../../assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="等轴视角的三层屋顶花园，中央水池、台阶和细水渠把花床与园丁连在一起"></a><br><sub><b>等轴插画</b><br><a href="../../examples/a-garden-on-three-levels/README.md">三层花园</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/last-stop-in-miniature/showcase.jpg"><img src="../../assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="黄昏里亮着灯的微缩电车停在空候车亭旁，铁轨和站台置于包木的模型底座上"></a><br><sub><b>微缩模型渲染</b><br><a href="../../examples/last-stop-in-miniature/README.md">微缩终点站</a></sub></td>
    <td align="center"><a href="../../examples/the-shape-of-a-note/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="线框大提琴的琴板呈铜色、侧板呈冷蓝色，琴码和四根琴弦从网格中亮起"></a><br><sub><b>线框渲染</b><br><a href="../../examples/the-shape-of-a-note/README.md">音符的形状</a></sub></td>
    <td align="center"><a href="../../examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="../../assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="两条架空缆索越过落日伸向有肋纹的铜色顶棚。青绿色车厢悬在甲板边，楼梯通往亮着灯的换乘门，钢制桁架向下隐入云层。"></a><br><sub><b>模块化游戏场景渲染</b><br><a href="../../examples/the-waystation-above-the-cloudline/README.md">云海上的中转站</a></sub></td>
  </tr>
</table>

### 科学绘图与视觉说明

<table>
  <tr>
    <td align="center"><a href="../../examples/the-lamp-that-folds-flat/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="双片折叠阅读灯工程蓝图，含对齐的正投影视图及三个带尺寸的折叠状态"></a><br><sub><b>工程蓝图</b><br><a href="../../examples/the-lamp-that-folds-flat/README.md">卧铺折叠灯</a></sub></td>
    <td align="center"><a href="../../examples/inside-the-last-lifeboat/showcase.jpg"><img src="../../assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="橙色极地救生艇迎着蓝色浪头抬起，剖面露出登艇台阶、座舱和驾驶台"></a><br><sub><b>剖视图解</b><br><a href="../../examples/inside-the-last-lifeboat/README.md">最后一艘救生艇的内部</a></sub></td>
    <td align="center"><a href="../../examples/how-much-evidence-fits/showcase.jpg"><img src="../../assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="曲线比较关键词排序和增加重排后在 1、2、4、8 个段落预算下的命中率。预算为四个段落时，两种方法在 240 题中分别命中 144 题和 192 题。分组条形图显示，事实查找题的命中率从 80% 升至 85%，改写题从 55% 升至 80%，比较题从 45% 升至 75%。环形图将重排后未命中的 48 题分为三类：24 题名称混淆，14 题版本错误，10 题的正确段落未进入候选集。"></a><br><sub><b>科研结果图</b><br><a href="../../examples/how-much-evidence-fits/README.md">多少证据才够？</a></sub></td>
    <td align="center"><a href="../../examples/the-cold-ledger/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="珊瑚色财务图《The Cold Ledger》，图表上方绘有整只梨与剖开的梨。冬季经营利润从预算亏损 8 万英镑，经水果现货销售增加 9 万、合同仓储增加 5.5 万、电力成本减少利润 3 万和损耗下降增加 2.5 万，最终盈利 6 万英镑。奶油色条显示现货销售使利润超过零线 1 万英镑。数据为示例。"></a><br><sub><b>财务与经营分析图</b><br><a href="../../examples/the-cold-ledger/README.md">冷库的账本</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-watershed-in-morning-light/showcase.jpg"><img src="../../assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="两条高山冰川的地形晕渲图，标出融水交汇处与下游峡谷"></a><br><sub><b>地形晕渲地图</b><br><a href="../../examples/a-watershed-in-morning-light/README.md">塞兰分水岭</a></sub></td>
    <td align="center"><a href="../../examples/last-trains-through-the-bay/showcase.jpg"><img src="../../assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="虚构海湾的夜间轨道地图，四条线路在两岸之间通过一处共线跨海段"></a><br><sub><b>交通线路图</b><br><a href="../../examples/last-trains-through-the-bay/README.md">拉奇沃特夜间轨道</a></sub></td>
    <td align="center"><a href="../../examples/the-lens-comes-apart/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="白底上的港口信号灯爆炸图。红柄曲柄从左下方接入青绿色灯框，快门轮、浅绿色玻璃透镜和三枚螺钉沿虚线向右依次分离。"></a><br><sub><b>爆炸装配图</b><br><a href="../../examples/the-lens-comes-apart/README.md">透镜散开之后</a></sub></td>
    <td align="center"><a href="../../examples/the-cistern-knows-when/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="浅绿色背景上并列着两个水箱剖面。低水位时，铜浮球下垂，杠杆另一端的深色密封垫抬离进水口，水从口中流出。水位升高后，浮球抬起，杠杆绕支点转动，密封垫盖住进水口。"></a><br><sub><b>机制与原理示意图</b><br><a href="../../examples/the-cistern-knows-when/README.md">水满之后</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/who-gets-the-night-back/showcase.jpg"><img src="../../assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="深紫色底的图形统计海报，每个图符代表十盏路灯。薄荷绿路灯的光束向下，橙色路灯的光线向上。每区有 120 盏，North Hill 已改造 100 盏，East Works 60 盏，Low Quay 80 盏。数据为示意。"></a><br><sub><b>ISOTYPE 图像统计</b><br><a href="../../examples/who-gets-the-night-back/README.md">谁拿回了夜晚？</a></sub></td>
    <td align="center"><a href="../../examples/the-hour-the-city-cooled/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="虚构城市两处地点的降温图，标注首次低于 30°C 的时点相差三小时"></a><br><sub><b>数据叙事图</b><br><a href="../../examples/the-hour-the-city-cooled/README.md">城市凉下来的那一小时</a></sub></td>
    <td align="center"><a href="../../examples/a-boat-from-one-sheet/showcase.jpg"><img src="../../assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="折纸船分步图，标出两侧折角并在深色背景中展示完成的船身"></a><br><sub><b>分步操作图解</b><br><a href="../../examples/a-boat-from-one-sheet/README.md">纸船</a></sub></td>
    <td align="center"><a href="../../examples/river-watch/showcase.jpg"><img src="../../assets/showcase-thumbs/river-watch.jpg" width="176" alt="河道观测仪表盘，对比上下游水位、超警戒时段及逐小时读数"></a><br><sub><b>数据仪表盘</b><br><a href="../../examples/river-watch/README.md">河道观测</a></sub></td>
  </tr>
</table>

### 像素约束与程序图形

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="像素画中的积雪调车场，一辆铁锈红维修电车亮着暖窗，车尾装有收起的吊臂"></a><br><sub><b>像素画</b><br><a href="../../examples/the-last-tram-beneath-the-snow/README.md">第一班之前</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/a-light-beyond-the-breakers/showcase.jpg"><img src="../../assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="两色抖动绘制的海上灯塔，翻卷的浪头截断扇形光束"></a><br><sub><b>1-bit 抖动</b><br><a href="../../examples/a-light-beyond-the-breakers/README.md">碎浪之外的一盏灯</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/signal-through-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="等宽 ASCII 字符画，广播塔从夜间楼群升起，斜雨扫过两侧"></a><br><sub><b>ASCII 字符画</b><br><a href="../../examples/signal-through-the-rain/README.md">雨中的信号</a></sub></td>
    <td align="center"><a href="../../examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="粉色暮空中，两股鸟群绕过钟楼后重新汇合"></a><br><sub><b>粒子系统与群集图形</b><br><a href="../../examples/the-flock-opens-around-the-tower/README.md">鸟群在钟塔前分开</a></sub></td>
    <td align="center"><a href="../../examples/where-the-currents-almost-meet/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="细密的铜色与青色流线绕过中央狭长的暗色留白"></a><br><sub><b>流场生成艺术</b><br><a href="../../examples/where-the-currents-almost-meet/README.md">静水之间</a></sub></td>
    <td align="center"><a href="../../examples/the-coast-at-every-scale/showcase.jpg"><img src="../../assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="赭色分形海岸包含大岬角、钩状沙嘴和封闭潮池，外侧是一片深色静海"></a><br><sub><b>分形图形</b><br><a href="../../examples/the-coast-at-every-scale/README.md">回旋海岸</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/every-landing-is-higher/showcase.jpg"><img src="../../assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="不可能几何图，四段上行楼梯围成一圈，最后通回同一间暖亮的阅览室"></a><br><sub><b>不可能几何</b><br><a href="../../examples/every-landing-is-higher/README.md">闭馆之后</a></sub></td>
    <td align="center"><a href="../../examples/on-either-side-of-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="岸鸟与鱼沿斜向潮线交替出现，彼此共用轮廓的镶嵌图案"></a><br><sub><b>程序化镶嵌</b><br><a href="../../examples/on-either-side-of-the-tide/README.md">潮线</a></sub></td>
    <td align="center"><a href="../../examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="以反应扩散绘制的退水盐湖，稀疏盐斑向密集的蓝绿色湿地边缘过渡"></a><br><sub><b>反应扩散纹样</b><br><a href="../../examples/after-the-salt-lake-withdrew/README.md">最后一道湿岸</a></sub></td>
    <td align="center"><a href="../../examples/the-bridge-under-moonlight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="浅色绕线勾出的月夜石拱桥，稀疏倒影与桥拱围成近圆形暗部"></a><br><sub><b>绕线画</b><br><a href="../../examples/the-bridge-under-moonlight/README.md">月下的拱桥</a></sub></td>
  </tr>
</table>

## 画风

**10 个大类、101 种画风。** 每种都有风格卡和技法，说明先处理哪些特征、怎样绘制、看图时检查什么。风格卡也可以组合。

<details>
<summary>笔迹、线条与颗粒 (10)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [石墨素描](../../styles/graphite/STYLE.md) | 柔和的石墨灰阶和细排线表现体积的缓慢转折。 |
| 2 | [炭笔](../../styles/charcoal/STYLE.md) | 粉质炭黑连成大片暗部，擦去炭粉后露出亮部。 |
| 3 | [彩铅](../../styles/colored-pencil/STYLE.md) | 层叠的彩色笔触顺着形体转折，保留可见的纸纹。 |
| 4 | [钢笔画](../../styles/pen-drawing/STYLE.md) | 用线条粗细区分边缘，以有方向的排线表现体积。 |
| 5 | [马克笔](../../styles/marker/STYLE.md) | 宽阔的斜头笔带概括平面，笔触叠压处颜色更深。 |
| 6 | [点描](../../styles/stippling/STYLE.md) | 通过点的疏密变化形成明暗和体积。 |
| 7 | [蜡笔](../../styles/crayon/STYLE.md) | 蜡质笔触擦过凸起的纸纹，重压处颜色更饱满。 |
| 8 | [粉笔素描](../../styles/chalk-drawing/STYLE.md) | 有色纸承担中间调，白色粉笔提亮受光面。 |
| 9 | [银尖笔素描](../../styles/silverpoint/STYLE.md) | 在处理过的底面上用纤细银线叠出微妙灰阶。 |
| 10 | [连续线描](../../styles/continuous-line/STYLE.md) | 一根连贯的线勾勒姿态，再用回转交代遮挡关系。 |

</details>

<details>
<summary>颜料、色层与塑形 (10)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [水彩](../../styles/watercolor/STYLE.md) | 透明色层、纸面留白，以及清晰与晕开的边缘。 |
| 2 | [水粉](../../styles/gouache/STYLE.md) | 哑光厚色把明暗归纳成色块，浅色细节可盖在深色上。 |
| 3 | [丙烯画](../../styles/acrylic/STYLE.md) | 快干色层既能薄涂罩色，也能用清晰的不透明笔触覆盖前一层。 |
| 4 | [油画／厚涂](../../styles/oil-impasto/STYLE.md) | 厚重笔触顺着形体走，隆起的颜料脊会接住亮光。 |
| 5 | [油画棒](../../styles/oil-pastel/STYLE.md) | 厚实的油性色层可以拖擦相混，也可以刮开上层露出锐利痕迹。 |
| 6 | [粉彩](../../styles/soft-pastel/STYLE.md) | 冷暖粉质笔触并置，在形体转折处柔和混合。 |
| 7 | [钢笔淡彩](../../styles/pen-wash/STYLE.md) | 墨线确定结构，半透明的晕染贯穿各部分的明暗。 |
| 8 | [蛋彩画](../../styles/egg-tempera/STYLE.md) | 浅色底上的细密快干笔触层层叠加，塑造细微体积。 |
| 9 | [湿壁画](../../styles/fresco/STYLE.md) | 宽大的形体适合在墙面远观，分段绘制的湿灰泥沿轮廓接合。 |
| 10 | [喷枪插画](../../styles/airbrush/STYLE.md) | 细雾喷涂形成平滑渐变，遮罩保住需要锐利的边缘。 |

</details>

<details>
<summary>分色、制版与压印 (9)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [网点印刷](../../styles/halftone/STYLE.md) | 规则网点的大小随明暗变化，从稀疏亮部过渡到密实暗部。 |
| 2 | [蚀刻版画](../../styles/etching/STYLE.md) | 蚀刻凹槽印出纤细线条，交叉叠加后形成深暗部。 |
| 3 | [蓝晒](../../styles/cyanotype/STYLE.md) | 浅色剪影浮在普鲁士蓝底上，物体离纸处的边缘更柔和。 |
| 4 | [木刻版画](../../styles/woodcut/STYLE.md) | 刻出的白色刀痕穿过实墨色块，随形体转折。 |
| 5 | [Riso](../../styles/riso/STYLE.md) | 多种专色油墨分别印制，叠印处形成新颜色并保留印刷颗粒。 |
| 6 | [丝网印刷](../../styles/screenprint/STYLE.md) | 平整的专色色块沿模板形成的清晰边界相接。 |
| 7 | [石版画](../../styles/lithography/STYLE.md) | 颗粒状蜡笔痕迹和流动的石版墨水色层出现在同一张印面上。 |
| 8 | [铜版美柔汀](../../styles/mezzotint/STYLE.md) | 天鹅绒般的深黑底上，刮磨过的铜版区域印出平滑亮部。 |
| 9 | [单版画](../../styles/monotype/STYLE.md) | 推抹湿墨留下宽阔而有方向的痕迹，主要画面在一次转印中形成。 |

</details>

<details>
<summary>折叠、拼合与工艺表面 (10)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [剪纸](../../styles/papercut/STYLE.md) | 镂空和留下的纸桥相互咬合，形成连成一体的剪影。 |
| 2 | [纸拼贴](../../styles/paper-collage/STYLE.md) | 纸片彼此叠压，剪边、撕边和叠层交界各有质感。 |
| 3 | [纸雕](../../styles/paper-sculpture/STYLE.md) | 折痕、露出的纸边和投影交代纸层之间的深度。 |
| 4 | [刺绣](../../styles/embroidery/STYLE.md) | 成排针脚顺着形体走，叠起的绣线高出底布。 |
| 5 | [马赛克](../../styles/mosaic/STYLE.md) | 成排镶嵌小片随形体转向，片间可见勾缝。 |
| 6 | [彩色玻璃](../../styles/stained-glass/STYLE.md) | 铅条勾出轮廓，围合能透过彩色光线的玻璃片。 |
| 7 | [织锦挂毯](../../styles/brocade-tapestry/STYLE.md) | 织锦通过附加纹线重复图案，挂毯则用分区纬线织出相邻色块。 |
| 8 | [陶釉浮雕](../../styles/ceramic-glaze-relief/STYLE.md) | 釉料在凹槽里积聚，凸起的边缘接住亮光。 |
| 9 | [木片镶嵌](../../styles/wood-marquetry/STYLE.md) | 齐平拼接的木皮靠不同的木纹方向和色泽区分各个面。 |
| 10 | [漆器螺钿](../../styles/mother-of-pearl-lacquer/STYLE.md) | 抛光漆面衬着闪动虹彩的贝壳嵌片，突出小形状及轮廓。 |

</details>

<details>
<summary>地域图像传统 (10)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [中国水墨](../../styles/chinese-ink/STYLE.md) | 通过墨色浓淡、干湿笔触和留白拉开远近。 |
| 2 | [工笔重彩](../../styles/gongbi/STYLE.md) | 细线勾出形体和遮挡，层层设色形成饱满色彩。 |
| 3 | [敦煌壁画](../../styles/dunhuang-mural/STYLE.md) | 构图随墙面和时代而变，矿物色层、磨损和露底共同呈现壁画现存的质感。 |
| 4 | [乌克兰彼得里基夫卡装饰画](../../styles/petrykivka/STYLE.md) | 花、叶和果实顺着枝条展开，单个纹样由提按笔触组成。 |
| 5 | [朝鲜民画](../../styles/korean-minhwa/STYLE.md) | 清楚的轮廓、吉祥象征和有规律的排布形成民画的节奏。 |
| 6 | [波斯细密画](../../styles/persian-miniature/STYLE.md) | 倾斜俯视的庭院、层叠的建筑和细线色块让多个叙事情节同时可见。 |
| 7 | [印度贡德绘画](../../styles/gond-painting/STYLE.md) | 成排的点线填入生物轮廓，引导视线沿形体流动。 |
| 8 | [墨西哥阿马特树皮纸画](../../styles/amate-painting/STYLE.md) | 鲜明轮廓、笔绘色彩和露出的树皮纸构成格雷罗地区的风景与叙事。 |
| 9 | [西欧中世纪彩饰手抄本插画](../../styles/medieval-manuscript-illumination/STYLE.md) | 界线排定的文字、装饰首字母、金箔和页边插图共同构成手抄本页面。 |
| 10 | [藏传唐卡](../../styles/tibetan-thangka/STYLE.md) | 布面上的宗教人物遵循对应画派的比例、持物及位置规范。 |

</details>

<details>
<summary>图形构成与版式 (10)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [粗野主义海报](../../styles/brutalist-poster/STYLE.md) | 超大字形、外露网格和突兀裁切形成直接的视觉层级。 |
| 2 | [Art Deco](../../styles/art-deco/STYLE.md) | 阶梯形和放射形结构在剪影、边框和字形中反复呼应。 |
| 3 | [包豪斯](../../styles/bauhaus/STYLE.md) | 文字、几何形与照片通过大小及位置变化组织在同一版面。 |
| 4 | [Swiss 排版](../../styles/swiss-typography/STYLE.md) | 非对称版面用统一的栏线和基线对齐信息。 |
| 5 | [德斯蒂尔](../../styles/de-stijl/STYLE.md) | 横竖线框住大小不一的矩形色块和留白。 |
| 6 | [孟菲斯设计](../../styles/memphis-design/STYLE.md) | 偏心构图、对比色和活泼纹样形成轻快的版面节奏。 |
| 7 | [新艺术](../../styles/art-nouveau/STYLE.md) | 有机曲线从主体延伸到边框和字形。 |
| 8 | [字体主导海报](../../styles/typographic-poster/STYLE.md) | 字形、断行和留白让文字本身成为主体画面。 |
| 9 | [极简平面设计](../../styles/minimalist-graphic-design/STYLE.md) | 一个主要反差配合充足留白，把视线集中在一条信息上。 |
| 10 | [欧普艺术](../../styles/op-art/STYLE.md) | 规则网格局部偏移，让平面看起来隆起、凹陷或移动。 |

</details>

<details>
<summary>角色表演与叙事插画 (11)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [漫画墨线](../../styles/comic-inking/STYLE.md) | 粗细渐变的墨线、实黑色块和刻意留白表现重量与动作。 |
| 2 | [剪影叙事插画](../../styles/silhouette-narrative/STYLE.md) | 实色轮廓、接触点和肢体之间的空隙交代动作。 |
| 3 | [扁平矢量插画](../../styles/flat-vector-illustration/STYLE.md) | 相叠的平涂色块和清楚的负形表现姿态与前后关系。 |
| 4 | [黑色电影漫画](../../styles/noir-comics/STYLE.md) | 大面积单色暗部与局部光线只显出必要细节，营造悬念。 |
| 5 | [清线漫画](../../styles/ligne-claire/STYLE.md) | 均匀的轮廓线和平涂色让人物、道具与环境都清晰可读。 |
| 6 | [几何童书插画](../../styles/geometric-picture-book/STYLE.md) | 少量反复出现的几何形让角色在不同姿势和页面中保持辨识度。 |
| 7 | [社论隐喻插画](../../styles/editorial-metaphor/STYLE.md) | 熟悉的物体发生意外互动，把抽象观点变成可见的情节。 |
| 8 | [讽刺漫画](../../styles/caricature/STYLE.md) | 有选择地夸张五官、表情或姿态，让人物性格与讽刺意味一眼可见。 |
| 9 | [Q版卡通渲染](../../styles/cel-shading/STYLE.md) | 大头短身配合边缘利落的阴影色块，形成 Q 版卡通效果。 |
| 10 | [超现实插画](../../styles/surreal-illustration/STYLE.md) | 用一致的透视和光线，让尺度、身份或空间的超现实变化显得可信。 |
| 11 | [无字连环叙事](../../styles/wordless-sequential-art/STYLE.md) | 反复出现的道具和视线关系串起分格，画面独立讲完故事。 |

</details>

<details>
<summary>空间建模与光照 (9)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [透明材质折射渲染](../../styles/transparent-refraction/STYLE.md) | 背景细节的偏移与色调变化显出透明物的形状和壁厚。 |
| 2 | [柔光 3D 插画](../../styles/soft-3d/STYLE.md) | 宽大的光源和柔和的接触阴影交代模型相接的位置。 |
| 3 | [写实产品静物](../../styles/product-still-life/STYLE.md) | 经过控制的棚拍反射凸显产品的表面质感、倒角和轮廓。 |
| 4 | [黏土定格质感](../../styles/claymation/STYLE.md) | 手捏表面、可见接缝和压扁的接触处呈现黏土偶质感。 |
| 5 | [低多边形](../../styles/low-poly/STYLE.md) | 少量多边形面塑造轮廓，光线区分各个切面。 |
| 6 | [等轴插画](../../styles/isometric/STYLE.md) | 三个轴向等比例缩短，平行边保持平行，物体在各处保持同样的比例。 |
| 7 | [微缩模型渲染](../../styles/miniature-diorama/STYLE.md) | 实体底座、比例一致的小道具和选择性对焦让场景像微缩模型。 |
| 8 | [线框渲染](../../styles/wireframe-rendering/STYLE.md) | 可见网格线勾勒表面曲率和截面的变化。 |
| 9 | [模块化游戏场景渲染](../../styles/modular-game-environment/STYLE.md) | 可复用的 3D 模块组成可穿行的空间，地标、光照和高差引导路线。 |

</details>

<details>
<summary>科学绘图与视觉说明 (12)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [工程蓝图](../../styles/blueprint/STYLE.md) | 对齐的正投影视图和尺寸标注从多个方向说明同一物体。 |
| 2 | [剖视图解](../../styles/cutaway-diagram/STYLE.md) | 通过局部剖切显露装配体内部的通道和接触关系。 |
| 3 | [科研结果图](../../styles/scientific-results-figures/STYLE.md) | 在可比较的尺度上展示观测值、效应估计和不确定性，并明确分析单位。 |
| 4 | [财务与经营分析图](../../styles/financial-business-charts/STYLE.md) | 用统一的口径和基准比较实际值、预算、预测或变化来源。 |
| 5 | [地形晕渲地图](../../styles/shaded-relief-map/STYLE.md) | 用地形高程的光影表现山脊、河谷和流域。 |
| 6 | [交通线路图](../../styles/transit-map/STYLE.md) | 简化的线路和醒目的换乘符号让人容易顺着站点读路线。 |
| 7 | [爆炸装配图](../../styles/exploded-assembly/STYLE.md) | 零件沿装配轴分开摆放，保持安装位置和连接关系清晰。 |
| 8 | [机制与原理示意图](../../styles/mechanism-principle-diagrams/STYLE.md) | 箭头、接触点和信号路径说明输入如何引起响应。 |
| 9 | [ISOTYPE 图像统计](../../styles/isotype/STYLE.md) | 重复的图标各代表同样数量，单个图标的单位由图例标明。 |
| 10 | [数据叙事图](../../styles/data-story/STYLE.md) | 一连串带标注的数据对比引导读者看出结论。 |
| 11 | [分步操作图解](../../styles/step-by-step-diagram/STYLE.md) | 连续分图说明每步怎么做，以及操作后应出现的状态。 |
| 12 | [数据仪表盘](../../styles/data-dashboard/STYLE.md) | 将当前值、基准与趋势并列组织，便于快速浏览和比较。 |

</details>

<details>
<summary>像素约束与程序图形 (10)</summary>

| # | 风格卡 | 风格特点 |
| ---: | --- | --- |
| 1 | [像素画](../../styles/pixel-art/STYLE.md) | 在固定像素网格上用成组色块构成轮廓和细节。 |
| 2 | [1-bit 抖动](../../styles/one-bit-dither/STYLE.md) | 只用两种像素值，通过不同疏密的图案表现中间调。 |
| 3 | [ASCII 字符画](../../styles/ascii-art/STYLE.md) | 等宽字符凭借字形和墨量差异表现明暗与方向。 |
| 4 | [粒子系统与群集图形](../../styles/particle-flocking/STYLE.md) | 许多小粒子对齐、聚拢或分流，形成更大的运动轮廓。 |
| 5 | [流场生成艺术](../../styles/flow-field/STYLE.md) | 曲线沿方向场行进，形成连续的流线、涡旋和间隙。 |
| 6 | [分形图形](../../styles/fractal-art/STYLE.md) | 用同一条生成规则，让相关形状在不同尺度反复出现。 |
| 7 | [不可能几何](../../styles/impossible-geometry/STYLE.md) | 各处接合看起来合理，连成整体后却构成无法存在的空间。 |
| 8 | [程序化镶嵌](../../styles/voronoi/STYLE.md) | 通过轮廓相吻的图块、替换式拼砖或 Voronoi 单元铺满平面。 |
| 9 | [反应扩散纹样](../../styles/reaction-diffusion/STYLE.md) | 耦合的扩散过程生成斑点、分叉条带或迷宫状纹样。 |
| 10 | [绕线画](../../styles/string-art/STYLE.md) | 钉点间的直线绕线相互叠加，形成曲线包络和明暗层次。 |

</details>

[全部画风](../../references/style-library.md)

## 工具与技法

**61 项工具与技法。** Agent 可以按画面需求和交付格式搭配使用。

<details>
<summary>建模、机位与光照 (8)</summary>

| 工具 | 用途 |
| --- | --- |
| [Three.js](../../catalog/references/threejs.md) | 用 JavaScript 搭建浏览器 3D 场景并比较机位。 |
| [Babylon.js](../../catalog/references/babylonjs.md) | 搭建使用物理材质的交互式 3D 场景，将支持的素材导出为 GLB。 |
| [Blender Python](../../catalog/references/blender.md) | 用 Python 设置几何体、相机、材质和灯光，离线渲染。 |
| [Mitsuba](../../catalog/references/mitsuba.md) | 渲染光线在玻璃和散射介质中的传播。 |
| [POV-Ray](../../catalog/references/pov-ray.md) | 用光线追踪渲染由解析几何和布尔实体构成的场景。 |
| [OpenSCAD](../../catalog/references/openscad.md) | 用代码定义尺寸明确的实体，导出剖切或投影所需的几何。 |
| [FreeCAD](../../catalog/references/freecad.md) | 用带尺寸的草图建立参数化零件和装配体。 |
| [Zdog](../../catalog/references/zdog.md) | 用粗路径和可旋转的组构造圆润的伪 3D 图形。 |

</details>

<details>
<summary>笔触、纹理与程序图形 (15)</summary>

| 工具 | 用途 |
| --- | --- |
| [p5.js](../../catalog/references/p5js.md) | 用 JavaScript 生成图案和动画。 |
| [p5.brush](../../catalog/references/p5-brush.md) | 用 WebGL2 笔刷绘制水彩晕染、排线和铅笔笔触。 |
| [Rough.js](../../catalog/references/roughjs.md) | 为图形生成手绘轮廓和排线。 |
| [Canvas 2D](../../catalog/references/canvas2d.md) | 在浏览器画布上直接绘制笔触和像素画。 |
| [canvas-sketch](../../catalog/references/canvas-sketch.md) | 管理 JavaScript 绘图的印刷尺寸、随机种子和帧时间。 |
| [Pillow](../../catalog/references/pillow.md) | 用 Python 绘制像素簇和遮罩，生成位图作品。 |
| [NumPy](../../catalog/references/numpy.md) | 用数组计算纸张颗粒、颜料分布和遮罩。 |
| [Processing](../../catalog/references/processing.md) | 用 Java 模式生成静帧或帧序列。 |
| [openFrameworks](../../catalog/references/openframeworks.md) | 用 C++ 绘制折线、网格和 GPU 图形。 |
| [Cinder](../../catalog/references/cinder.md) | 用可复用的 OpenGL 几何和着色器实现 C++ 绘图。 |
| [nannou](../../catalog/references/nannou.md) | 用 Rust 将模拟状态转成几何图形并捕获画面。 |
| [GLSL/WebGL](../../catalog/references/glsl-webgl.md) | 用顶点和片元着色器生成纹理、距离场和材质。 |
| [WGSL/WebGPU](../../catalog/references/wgsl-webgpu.md) | 在 GPU 上计算场数据，并通过多趟渲染生成图形。 |
| [regl](../../catalog/references/regl.md) | 用可复用的 JavaScript 绘制命令执行 WebGL 重复绘图和纹理更新。 |
| [SkSL](../../catalog/references/sksl.md) | 在 Skia 中实现自定义材质和像素效果。 |

</details>

<details>
<summary>路径、图层与可编辑图稿 (14)</summary>

| 工具 | 用途 |
| --- | --- |
| [SVG](../../catalog/references/svg.md) | 保留可编辑的矢量路径、分组和文字。 |
| [SVG.js](../../catalog/references/svgjs.md) | 用 JavaScript 逐个创建和调整 SVG 元素。 |
| [svgwrite](../../catalog/references/svgwrite.md) | 从 Python 数据生成 SVG 路径、可复用符号和文字。 |
| [drawsvg](../../catalog/references/drawsvg.md) | 用 Python 构造矢量曲线、裁切区域和可复用定义。 |
| [Paper.js](../../catalog/references/paperjs.md) | 编辑贝塞尔手柄，通过路径布尔运算组合形状。 |
| [Fabric.js](../../catalog/references/fabricjs.md) | 创建可拖动的画布对象，将可编辑场景存为 JSON。 |
| [Konva](../../catalog/references/konva.md) | 将图形组织成画布图层，添加选取和缩放手柄。 |
| [Two.js](../../catalog/references/twojs.md) | 用同一套 2D 场景树管理图形和分组，可用 SVG、Canvas 或 WebGL 渲染。 |
| [PixiJS](../../catalog/references/pixijs.md) | 将 2D 精灵组织到容器中，从纹理图集复用素材。 |
| [Luxor.jl](../../catalog/references/luxor.md) | 用 Julia 构造精确的二维路径和坐标变换。 |
| [Illustrator](../../catalog/references/illustrator.md) | 在 AI 源文件中保留可编辑的路径、文本框和画板。 |
| [Inkscape](../../catalog/references/inkscape.md) | 编辑 SVG 曲线、独立对象和文字。 |
| [Aseprite](../../catalog/references/aseprite.md) | 用固定色板、图层和独立帧编辑像素精灵。 |
| [Krita](../../catalog/references/krita.md) | 将数字绘画保留为可编辑的分层位图文档。 |

</details>

<details>
<summary>排版、图表与图解 (19)</summary>

| 工具 | 用途 |
| --- | --- |
| [HTML/CSS](../../catalog/references/html-css.md) | 用可编辑的文字和图像素材排版海报与页面。 |
| [Typst](../../catalog/references/typst.md) | 编排跨页的公式、插图和图注。 |
| [TikZ/PGF](../../catalog/references/tikz.md) | 在 TeX 文档中用节点和锚点绘制矢量图。 |
| [Asymptote](../../catalog/references/asymptote.md) | 用精确坐标绘制数学曲线、几何图和公式标注。 |
| [Matplotlib](../../catalog/references/matplotlib.md) | 用 Python 绘制可精确控制坐标轴和标注的科研图。 |
| [Seaborn](../../catalog/references/seaborn.md) | 用统计图和分面展示分布、比较不同组。 |
| [R](../../catalog/references/r.md) | 用 R 进行统计计算并通过基础绘图功能出图。 |
| [ggplot2](../../catalog/references/ggplot2.md) | 在 R 中用图层、标度和分面构建图表。 |
| [Gnuplot](../../catalog/references/gnuplot.md) | 用脚本设定坐标轴和范围，绘制函数与测量数据。 |
| [D3](../../catalog/references/d3.md) | 将数据绑定到图形元素，定制浏览器图表和标注。 |
| [ECharts](../../catalog/references/echarts.md) | 搭建带联动图例和时间轴的浏览器图表与仪表盘。 |
| [Plotly](../../catalog/references/plotly.md) | 制作支持缩放、悬停读数和多面板的交互图表。 |
| [Bokeh](../../catalog/references/bokeh.md) | 让共享数据源的浏览器图表联动选中项。 |
| [Observable Plot](../../catalog/references/observable-plot.md) | 用图形元素、分面和标注层制作解释型图表。 |
| [Vega](../../catalog/references/vega.md) | 声明图表的数据流、图形元素、标度和交互。 |
| [Vega-Lite](../../catalog/references/vega-lite.md) | 用简洁的声明描述图表叠层、指标比较和分面。 |
| [Mermaid](../../catalog/references/mermaid.md) | 用文本描述流程、时序和状态转换。 |
| [Graphviz](../../catalog/references/graphviz.md) | 根据节点、连接和约束自动排布关系图。 |
| [D2](../../catalog/references/d2.md) | 用命名容器和连接关系描述架构图。 |

</details>

<details>
<summary>合成、栅格化与导出 (5)</summary>

| 工具 | 用途 |
| --- | --- |
| [resvg](../../catalog/references/resvg.md) | 把 SVG 渲染为指定尺寸的 PNG。 |
| [ImageMagick](../../catalog/references/imagemagick.md) | 通过命令行裁切、拼接位图并处理透明通道。 |
| [Cairo](../../catalog/references/cairo.md) | 复用路径、裁切和合成指令，输出 PNG、SVG 或 PDF。 |
| [Skia](../../catalog/references/skia.md) | 通过滤镜合成路径和图像图层，也可记录绘制指令以供回放。 |
| [GIMP](../../catalog/references/gimp.md) | 使用可编辑的位图图层和遮罩合成选定区域。 |

</details>

[工具与技法选用](../../references/tool-selection.md)

## 字体

**31 个字体资源、25 个字体家族，覆盖 8 种语言。** 每款字体都登记语言、用途、风格标签和搭配建议。

<p align="center">
  <a href="../../assets/font-specimens.png"><img src="../../assets/font-specimens.png" width="1120" alt="八种语言各三款字体样张：简体中文、日语、韩语、阿拉伯语、英语、法语、西班牙语和俄语"></a>
</p>

[选字指南](../../fonts/README.md)

## 资源

| 目录 | 内容 |
| --- | --- |
| [文档索引](../../docs/README.md) | 安装、作品复跑、工作台使用指南和技术契约 |
| [Skill 入口](../../SKILL.md) | 绘制流程和方法参考 |
| [绘制流程](../../references/workflow.md) | 从理解题目、设计草稿到独立评审和正稿修订 |
| [作品索引](../../examples/README.md) | 2K 展示图、题目、可编辑源码和复跑说明 |
| [运行示例](../../docs/execution-examples.md) | 从源码复跑作品并在工作台打开成图的命令 |
| [工作台使用指南](../../docs/workbench-guide.md) | 图层和参数编辑、批注、版本对比与导出 |
| [风格库](../../references/style-library.md) | 风格卡及对应技法 |
| [工具参考](../../catalog/references/) | 绘图工具和实现说明 |
| [字体指南](../../fonts/README.md) | 字体目录和工作台字体 |
| [运行命令](../../runtime/README.md) | 本地运行、依赖准备和导出工具 |

[Apache License 2.0](../../LICENSE) · [第三方资源说明](../../THIRD_PARTY_NOTICES.md)
