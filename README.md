<h1 align="center">Code2Image Master</h1>

<p align="center">
  <strong>A powerful toolkit packaged as a Skill that lets coding agents turn your ideas into editable artwork.</strong><br>
  一套强大的创作工具包，以 Skill 的形式让 coding agent 把你的想法画成可编辑的作品。
</p>

<p align="center">
  <a href="#highlights--亮点">Highlights · 亮点</a> ·
  <a href="#install--安装">Install · 安装</a> ·
  <a href="#quick-start--快速上手">Quick start · 快速上手</a> ·
  <a href="#workbench--交互式工作台">Workbench · 交互式工作台</a> ·
  <a href="#gallery--作品">Gallery · 作品</a> ·
  <a href="#styles--画风">Styles · 画风</a> ·
  <a href="#tools-and-techniques--工具与技法">Tools and techniques · 工具与技法</a> ·
  <a href="#typography--字体">Typography · 字体</a> ·
  <a href="docs/README.md">Docs · 文档</a>
</p>

## Highlights · 亮点

- **Supports 101 styles, 61 tools and techniques, and 31 fonts across 8 languages.** Fine art, graphic design, scientific visualization, and 3D scenes in one toolkit.  
  **支持 101 种风格、61 项工具与技法，以及覆盖 8 种语言的 31 种字体。** 艺术绘画、平面设计、科研可视化和 3D 场景，一套工具全覆盖。
- **Draft first. Refine the final in rounds.** Independent reviewing agents pinpoint issues in the rendered artwork, and the drawing agent revises, rerenders, and resubmits.  
  **草稿定章法，正稿几番推敲。** 独立评审 Agent 看图定位问题，绘图 Agent 改稿、出图、再送审。
- **Shape the picture with computation.** Test camera angles in 3D, solve poses with inverse kinematics, and calculate occlusion, lighting, support, deformation, refraction, and liquid shape.  
  **用计算塑造画面。** 3D 场景试机位，逆运动学定姿态，并计算遮挡、光照、支撑、形变、折射和液体形态。
- **Edit the artwork in your browser.** Edit text, move layers, tune parameters, and pin notes right on the canvas.  
  **打开工作台，直接改图。** 改文字、移图层、调参数，批注直接落在画上。

<p align="center">
  <a href="assets/drawing-highlights.png"><img src="assets/drawing-highlights.png" width="1120" alt="Code2Image Master overview with a watercolor draft and final painting, two review loops, six computational drawing examples, and a workbench screenshot · Code2Image Master 简介、水彩草稿与正稿、两处评审修订回环、六项计算绘制示例及工作台截图"></a>
</p>

## Install · 安装

### Install with Agents · 交给 Agent 安装

Paste this into Codex or Claude Code. Once it verifies the installation, go straight to [Quick start](#quick-start--快速上手).  
把下面一句发给 Codex 或 Claude Code。Agent 完成安装和验证后，直接进入[快速上手](#quick-start--快速上手)。

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

### Manual install · 手动安装

Run these commands to download the repository and install its dependencies. You’ll need Git, Node.js 22 or later, and npm.  
运行下面的命令，下载仓库并安装依赖。需要 Git、Node.js 22 或更高版本和 npm。

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

From the repository root, register the Skill with the command for your host.  
在仓库根目录按你使用的宿主选择一组注册命令。

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

Check the installation by looking up the graphite style.  
查询石墨素描风格，确认安装成功。

```sh
node scripts/c2i.mjs styles show graphite
```

[Setup guide · 环境准备](docs/installation.md)

## Quick start · 快速上手

### Create an image · 创作图像

Give your coding agent its first scene to paint by pasting the prompt below.  
把下面的提示词发给你的 coding agent，画出第一幅作品。

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### Rerun a showcase · 复跑作品

Each Showcase includes the source and its own rerun instructions. To rerun [Borrowed Hands](examples/borrowed-hands/README.md), run these commands from the repository root.  
每个 Showcase 都附有源码和复跑说明。要复跑[《借来的手》](examples/borrowed-hands/README.md)，请从仓库根目录执行下面的命令。

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[All Showcase cases · 作品索引](examples/README.md)

## Workbench · 交互式工作台

Ask your agent to open a finished artwork in the workbench. In the browser, select editable text in Layers, leave point or rectangle notes, and adjust registered drawing parameters. Click Update to regenerate the preview. You can compare completed versions and export the latest one as a PNG or a source bundle.  
成图后，可以让 agent 打开交互式工作台。在浏览器中可以用图层面板编辑独立文字，点选或框选位置写批注，也可以修改已登记的绘图参数。点击更新后，可以比较成图版本，或将最新版本导出为 PNG 或源码包。

<p align="center">
  <a href="assets/workbench-scientific-results.png"><img src="assets/workbench-scientific-results.png" width="1120" alt="English Code2Image Master workbench with the headline of a scientific results figure selected and its text properties open in Layers · 英文 Code2Image Master 工作台，科研结果图的标题文本框已选中，图层面板显示文字属性"></a>
</p>

[Open a Showcase example · 在工作台打开示例](docs/execution-examples.md#how-much-evidence-fits--多少证据才够) · [Workbench guide · 工作台使用指南](docs/workbench-guide.md)

## Gallery · 作品

**101 original artworks across ten style families.** Click any image for the 2K JPEG or its title for the original brief, editable source and rerun commands.  
十个风格大类共 101 幅原创作品。点图打开 2K JPEG，点作品名查看原始题目、可编辑源码及复跑命令。

[Showcase index · 作品总索引](examples/README.md) · [Style library · 风格库](references/style-library.md)

### Marks, lines and grain · 笔迹、线条与颗粒

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/borrowed-hands/showcase.jpg"><img src="assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="Two museum restorers passing a bone beneath a suspended whale skeleton · 悬挂鲸骨下两位修复师交接骨骼"></a><br><sub><b>Graphite sketch</b><br>石墨素描<br><a href="examples/borrowed-hands/README.md">Borrowed Hands · 借来的手</a></sub></td>
    <td align="center" colspan="2"><a href="examples/after-the-curtain/showcase.jpg"><img src="assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="A stagehand picking up a flower in an empty theatre · 空剧院里拾花的舞台工人"></a><br><sub><b>Charcoal</b><br>炭笔<br><a href="examples/after-the-curtain/README.md">When the Curtain Fell Quiet · 幕布静下来以后</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/a-blue-the-sea-sent/showcase.jpg"><img src="assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="Cobalt sea glass between two tide-pool rocks · 潮池两块岩石之间的钴蓝玻璃"></a><br><sub><b>Colored pencil</b><br>彩铅<br><a href="examples/a-blue-the-sea-sent/README.md">A Blue the Sea Sent · 海寄来的蓝</a></sub></td>
    <td align="center"><a href="examples/spring-beneath-the-bridge/showcase.jpg"><img src="assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="Swallows beneath a riveted railway bridge · 铆接铁路桥下的飞燕"></a><br><sub><b>Pen drawing</b><br>钢笔画<br><a href="examples/spring-beneath-the-bridge/README.md">Spring Beneath the Bridge · 桥腹里的春天</a></sub></td>
    <td align="center"><a href="examples/the-wind-through-the-coats/showcase.jpg"><img src="assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="Two road workers passing an orange jacket in the wind · 两名养路工在风中交接橙色外套"></a><br><sub><b>Marker</b><br>马克笔<br><a href="examples/the-wind-through-the-coats/README.md">The Wind Through the Coats · 风从衣服里经过</a></sub></td>
    <td align="center"><a href="examples/night-beneath-the-surface/showcase.jpg"><img src="assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="A moth lifting away from a lichen-covered stone · 从地衣覆盖的石面飞起的蛾"></a><br><sub><b>Stippling</b><br>点描<br><a href="examples/night-beneath-the-surface/README.md">Night Beneath the Surface · 地表之下的夜</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="An empty greenhouse seen from the doorway. Snow lies across the pitched roof around a missing pane at upper left. A diagonal of pale gold crosses three terracotta pots and two green seedlings on a workbench, with blue-gray drifts beyond the glazing. · 从门口望进无人的小温室。坡屋顶覆着雪，左上方少了一块玻璃。淡金色斜光落在木台的三只陶盆和两棵绿苗上，窗外是蓝灰色的雪堆。"></a><br><sub><b>Crayon</b><br>蜡笔<br><a href="examples/the-greenhouse-after-the-snow/README.md">The Greenhouse After the Snow · 雪后的温室</a></sub></td>
    <td align="center"><a href="examples/a-constellation-in-cold-storage/showcase.jpg"><img src="assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="A flashlight illuminating white tuberoses in a dark cold room · 冷藏室里被手电照亮的白色晚香玉"></a><br><sub><b>Chalk drawing</b><br>粉笔素描<br><a href="examples/a-constellation-in-cold-storage/README.md">A Constellation in Cold Storage · 冷藏室里的星群</a></sub></td>
    <td align="center"><a href="examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="A cutaway nautilus shell propped against a scroll with dried seaweed spilling onto the paper · 鹦鹉螺剖壳倚在纸卷上，干海藻从壳内垂到纸面"></a><br><sub><b>Silverpoint</b><br>银尖笔素描<br><a href="examples/tides-in-a-trace-of-salt/README.md">Tides in a Trace of Salt · 盐迹上的潮汐</a></sub></td>
    <td align="center"><a href="examples/a-belated-embrace/showcase.jpg"><img src="assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="Two people embracing by a suitcase and station gates in a single continuous line · 一条连续线画出站口闸机、行李与相拥的两个人"></a><br><sub><b>Continuous line</b><br>连续线描<br><a href="examples/a-belated-embrace/README.md">A Belated Embrace · 迟到的拥抱</a></sub></td>
  </tr>
</table>

### Pigment, layers and modeling · 颜料、色层与塑形

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="A white egret lifting off from flooded rice terraces in morning mist · 白鹭从晨雾中的水稻梯田起飞"></a><br><sub><b>Watercolor</b><br>水彩<br><a href="examples/the-rice-fields-hold-the-sky/README.md">The Rice Fields Hold the Sky · 稻田托住天空</a></sub></td>
    <td align="center" colspan="2"><a href="examples/before-the-whiteout/showcase.jpg"><img src="assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="On the right, dark spruces stand on a slender rocky island and reflect in still gray water. A faint ridge shows through the slanting snow on the left, above a narrow strip of pale blue light. · 画面右侧，深色云杉立在细长的岩石小岛上，倒映于平静的灰色湖水中。左侧斜掠的雪幕间露出淡淡的山脊，下方的水面泛起一带浅蓝色冷光。"></a><br><sub><b>Gouache</b><br>水粉<br><a href="examples/before-the-whiteout/README.md">Before the Whiteout · 白茫降临之前</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-pool-in-winter/showcase.jpg"><img src="assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="Two caretakers gather a red lane divider in an empty swimming pool · 两名看护员在空泳池中收起红色泳道线"></a><br><sub><b>Acrylic painting</b><br>丙烯画<br><a href="examples/the-pool-in-winter/README.md">The Pool in Winter · 冬天的泳池</a></sub></td>
    <td align="center"><a href="examples/a-bell-full-of-rain/showcase.jpg"><img src="assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="A weathered bronze bell holding rainwater in a timber cradle at dawn · 黎明时分，木托架上的旧铜钟里盛着雨水"></a><br><sub><b>Oil painting / impasto</b><br>油画／厚涂<br><a href="examples/a-bell-full-of-rain/README.md">A Bell Full of Rain · 盛满雨水的钟</a></sub></td>
    <td align="center"><a href="examples/the-windfall/showcase.jpg"><img src="assets/showcase-thumbs/the-windfall.jpg" width="176" alt="Blood oranges rolling out of a split crate onto a cobbled slope · 血橙从裂开的木箱滚下石板坡"></a><br><sub><b>Oil pastel</b><br>油画棒<br><a href="examples/the-windfall/README.md">The Windfall · 滚落的橙子</a></sub></td>
    <td align="center"><a href="examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="A fox pausing where dune grass meets the last warm sand at dusk · 暮色中，狐狸停在草丛与尚有余温的沙丘之间"></a><br><sub><b>Soft pastel</b><br>粉彩<br><a href="examples/where-the-dunes-keep-the-day/README.md">Where the Dunes Keep the Day · 沙丘留住白昼</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-shadow-of-the-stair/showcase.jpg"><img src="assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="A caretaker sweeps wet blossoms below a stone stair and its shadow · 看护员在石楼梯的投影下清扫湿落花"></a><br><sub><b>Pen and wash</b><br>钢笔淡彩<br><a href="examples/the-shadow-of-the-stair/README.md">The Shadow of the Stair · 楼梯投下的影子</a></sub></td>
    <td align="center"><a href="examples/the-falcons-hood/showcase.jpg"><img src="assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="An apprentice mends a leather hood while a falcon watches from a perch · 学徒缝补皮眼罩，隼站在栖架上注视"></a><br><sub><b>Egg tempera</b><br>蛋彩画<br><a href="examples/the-falcons-hood/README.md">The Falcon’s Hood · 隼的眼罩</a></sub></td>
    <td align="center"><a href="examples/the-orchard-on-the-stair/showcase.jpg"><img src="assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="A worker in terracotta steadies a fruiting branch with one hand and lowers a quince with the other. A blue-clad worker seated below receives it above a wicker basket. Orchard rows and villages cross the distant hills. · 一位穿陶红色衣服的工人一手扶着挂果的树枝，一手向下递榅桲。下方穿蓝衣的工人坐在石上伸手接果，身旁放着编篮。远处的山坡上分布着果树和村落。"></a><br><sub><b>Fresco</b><br>湿壁画<br><a href="examples/the-orchard-on-the-stair/README.md">The Orchard on the Stair · 楼梯上的果园</a></sub></td>
    <td align="center"><a href="examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="A glossy carousel horse beneath a row of lights fading into darkness · 亮釉木马上方，一排灯泡由亮到暗"></a><br><sub><b>Airbrush illustration</b><br>喷枪插画<br><a href="examples/the-last-turn-of-the-carousel/README.md">The Last Turn of the Carousel · 旋转木马的最后一圈</a></sub></td>
  </tr>
</table>

### Separations, plates and impressions · 分色、制版与压印

<table>
  <tr>
    <td align="center"><a href="examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="Three track cyclists on a banked indoor bend printed in monochrome halftone · 室内自行车场的弯道上，三名骑手以单色网点印出"></a><br><sub><b>Halftone printing</b><br>网点印刷<br><a href="examples/the-velodrome-holds-its-breath/README.md">The Velodrome Holds Its Breath · 屏息的自行车场</a></sub></td>
    <td align="center"><a href="examples/the-winter-conservatory/showcase.jpg"><img src="assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="A palm reaches across the aisle of a winter iron-and-glass conservatory · 冬日铁架玻璃温室里，棕榈叶伸向走道"></a><br><sub><b>Etching</b><br>蚀刻版画<br><a href="examples/the-winter-conservatory/README.md">The Winter Conservatory · 冬日温室</a></sub></td>
    <td align="center"><a href="examples/the-garden-in-negative/showcase.jpg"><img src="assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="A broken ginkgo branch with layered translucent leaves in blue and paper white · 蓝底白纸上的断银杏枝，扇形叶片彼此透叠"></a><br><sub><b>Cyanotype</b><br>蓝晒<br><a href="examples/the-garden-in-negative/README.md">The Garden in Negative · 负片里的花园</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-sail-comes-down/showcase.jpg"><img src="assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="Two crew members lower a wind-filled sail on a moored fishing boat · 两名船员在系泊的渔船上降下被风鼓起的帆"></a><br><sub><b>Woodcut</b><br>木刻版画<br><a href="examples/the-sail-comes-down/README.md">The Sail Comes Down · 降下风帆</a></sub></td>
    <td align="center"><a href="examples/night-garden/showcase.jpg"><img src="assets/showcase-thumbs/night-garden.jpg" width="240" alt="Night Garden poster in indigo and vermilion, with a moth feeding at a bloom · 靛蓝和朱红双色的夜间花园海报，飞蛾在花上取食"></a><br><sub><b>Riso</b><br>Riso<br><a href="examples/night-garden/README.md">Night Garden · 夜间花园</a></sub></td>
    <td align="center"><a href="examples/the-umbrella-crossing/showcase.jpg"><img src="assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="Red and yellow umbrellas among pedestrians on a rain-soaked crossing · 雨中的斑马线上，一大一小两把红黄伞混在人群里"></a><br><sub><b>Screen printing</b><br>丝网印刷<br><a href="examples/the-umbrella-crossing/README.md">The Umbrella Crossing · 雨伞过街</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-field-before-snow/showcase.jpg"><img src="assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="Three horses turn toward a dry-stone wall opening before snow · 落雪前，三匹马转向干砌石墙的缺口"></a><br><sub><b>Lithography</b><br>石版画<br><a href="examples/the-field-before-snow/README.md">The Field Before Snow · 落雪前的原野</a></sub></td>
    <td align="center"><a href="examples/the-watchmakers-midnight/showcase.jpg"><img src="assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="An open pocket watch, a loose gear and black cloth in subdued light · 微光中，打开的怀表和一枚齿轮躺在黑布上"></a><br><sub><b>Copperplate mezzotint</b><br>铜版美柔汀<br><a href="examples/the-watchmakers-midnight/README.md">The Watchmaker’s Midnight · 钟表匠的午夜</a></sub></td>
    <td align="center"><a href="examples/the-tide-erases-the-path/showcase.jpg"><img src="assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="A trail of footprints fading under the leading edge of an incoming tide · 涨潮的水缘下，一串脚印逐渐消失"></a><br><sub><b>Monotype</b><br>单版画<br><a href="examples/the-tide-erases-the-path/README.md">The Tide Erases the Path · 潮水抹去来路</a></sub></td>
  </tr>
</table>

### Folds, assemblage and craft surfaces · 折叠、拼合与工艺表面

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-hares-between-the-rows/showcase.jpg"><img src="assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="Two dark paper-cut hares, one crouching and one leaping between pale winter furrows · 浅色冬季田垄间的两只深色剪纸野兔，一只伏卧，一只腾跃"></a><br><sub><b>Paper cutting</b><br>剪纸<br><a href="examples/the-hares-between-the-rows/README.md">The Hares Between the Rows · 田垄间的野兔</a></sub></td>
    <td align="center" colspan="2"><a href="examples/the-lost-mitten/showcase.jpg"><img src="assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="A child reaches for a bright mitten in a rain-soaked laundromat · 雨天的洗衣房里，孩子伸手接回亮色手套"></a><br><sub><b>Paper collage</b><br>纸拼贴<br><a href="examples/the-lost-mitten/README.md">The Lost Mitten · 遗失的手套</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-gorge-opens/showcase.jpg"><img src="assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="A red paper footbridge across a river between folded paper banks · 折纸峡谷之间，一座红纸桥横跨河面"></a><br><sub><b>Paper sculpture</b><br>纸雕<br><a href="examples/the-gorge-opens/README.md">The Gorge Opens · 峡谷展开</a></sub></td>
    <td align="center"><a href="examples/the-kingfishers-wake/showcase.jpg"><img src="assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="A stitched blue-and-orange kingfisher rises from ripples with a silver fish in its beak · 蓝橙相间的刺绣翠鸟从水纹中飞起，嘴里叼着一条银鱼"></a><br><sub><b>Embroidery</b><br>刺绣<br><a href="examples/the-kingfishers-wake/README.md">The Kingfisher’s Wake · 翠鸟留下的水纹</a></sub></td>
    <td align="center"><a href="examples/where-the-current-splits/showcase.jpg"><img src="assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="Edge-to-edge mosaic of two curved, fork-tailed fish parting around a gray and plum-colored stone, surrounded by long green and blue tile courses. · 满幅马赛克中，两尾叉尾鱼弯身绕过灰紫色石头，周围青绿色的长排石片随水流转弯。"></a><br><sub><b>Mosaic</b><br>马赛克<br><a href="examples/where-the-current-splits/README.md">Where the Current Splits · 水流分岔之处</a></sub></td>
    <td align="center"><a href="examples/a-window-for-returning/showcase.jpg"><img src="assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="A backlit stained-glass seascape fills the frame. A red-hulled sailboat left of center heads right between sweeping teal waves toward a small lighthouse encircled by amber and violet panes. · 透光彩窗铺满画面。中央偏左的红船扬着浅色风帆，沿着两道青绿波浪之间的水道向右驶去，远处的灯塔被琥珀色和紫色玻璃围绕。"></a><br><sub><b>Stained glass</b><br>彩色玻璃<br><a href="examples/a-window-for-returning/README.md">A Window for Returning · 归航之窗</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-flock-through-the-pass/showcase.jpg"><img src="assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="A hanging tapestry of sheep spreading out from a gap between cypresses · 织锦挂毯上，羊群从柏树林间的窄口走向开阔地"></a><br><sub><b>Weft-faced tapestry</b><br>织锦挂毯<br><a href="examples/the-flock-through-the-pass/README.md">The Flock Through the Pass · 羊群穿过山口</a></sub></td>
    <td align="center"><a href="examples/the-first-blossom/showcase.jpg"><img src="assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="Full-bleed celadon relief. A thick ridged branch enters from the lower left and ends at a broken tip. A thinner shoot curves beneath the break, past small buds, to a pale five-petalled flower at the upper right. · 青釉浮雕铺满画面。左下方伸来的虬枝在断口处收住，较细的新枝从断口下方上弯，沿途有小花苞，右上方盛开一朵浅色五瓣梅花。"></a><br><sub><b>Glazed ceramic relief</b><br>陶釉浮雕<br><a href="examples/the-first-blossom/README.md">The First Blossom · 第一朵梅花</a></sub></td>
    <td align="center"><a href="examples/the-house-above-the-ravine/showcase.jpg"><img src="assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="A small house and a cluster of firs occupy the upper left of a wood-marquetry landscape. Light treads descend to a lip above a dark cliff. Angled strips of reddish and pale wood form the opposite slopes and distant ridges. · 木镶嵌风景的左上方有一栋小屋和一簇冷杉。浅色台阶向下延伸，在深色悬崖的突起处隐没。红褐色与浅色木皮斜向拼出对岸山坡和远处的山脊。"></a><br><sub><b>Wood marquetry</b><br>木片镶嵌<br><a href="examples/the-house-above-the-ravine/README.md">The House Above the Ravine · 峡谷上的房子</a></sub></td>
    <td align="center"><a href="examples/magnolia-at-midnight/showcase.jpg"><img src="assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="On a black field, a branch curves in from the lower left past a small bloom to a large fan of pearly magnolia petals. A gold-toned flower center and three progressively smaller loose petals lead to the right. · 黑色底面上，一条枝干从左下方弯入，经过一朵小花，托起一朵花瓣呈扇形展开的珠光玉兰。花心泛金，右方三片落瓣逐渐变小。"></a><br><sub><b>Mother-of-pearl inlay in lacquer</b><br>漆器螺钿<br><a href="examples/magnolia-at-midnight/README.md">Magnolia at Midnight · 午夜玉兰</a></sub></td>
  </tr>
</table>

### Regional visual traditions · 地域图像传统

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-clouds-leave-a-passage/showcase.jpg"><img src="assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="An ink landscape with a lone walker on a narrow bridge between mist-filled mountains · 水墨山谷中的归人走过小桥，远处山岭浮出云气"></a><br><sub><b>Chinese ink painting</b><br>中国水墨<br><a href="examples/the-clouds-leave-a-passage/README.md">The Clouds Leave a Passage · 云开一径</a></sub></td>
    <td align="center" colspan="2"><a href="examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="A red dragonfly above a clear bead on the folded edge of a blue-green lotus leaf · 一只红色蜻蜓飞离蓝绿色荷叶，叶缘翻起处托着一粒雨珠"></a><br><sub><b>Gongbi heavy-color painting</b><br>工笔重彩<br><a href="examples/the-lotus-leaf-lets-go/README.md">The Lotus Leaf Lets Go · 荷叶将珠放下</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/before-the-deer-crosses/showcase.jpg"><img src="assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="A pale, spotted deer stands in profile on a narrow ochre bank at left. Its bent foreleg hangs above the rising green current. Small pointed rock formations interrupt the worn red field. · 一只浅色斑鹿侧立在画面左侧的赭石色河岸上，一只前蹄屈起，悬在青绿色水流上方。几处尖峭山石散落在磨蚀的暗红色底面上。"></a><br><sub><b>Dunhuang mural painting</b><br>敦煌壁画<br><a href="examples/before-the-deer-crosses/README.md">Before the Deer Crosses · 鹿未渡河</a></sub></td>
    <td align="center"><a href="examples/the-first-ripe-berry/showcase.jpg"><img src="assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="Flat Ukrainian Petrykivka painting on warm ivory. A blue-green bird perches on a branch climbing from lower left to upper right, its long tapered tail below pink blossoms. Its beak stops just short of a red berry hanging from a curved stem. · 暖象牙色画底上的乌克兰佩特里基夫卡装饰画。青蓝色的鸟立在自左下伸向右上的枝条上，长尾掠过粉色花朵下方。回弯的细枝垂下一颗红果，与向前伸出的鸟喙相隔一线。"></a><br><sub><b>Petrykivka decorative painting</b><br>乌克兰彼得里基夫卡装饰画<br><a href="examples/the-first-ripe-berry/README.md">The First Ripe Berry · 第一颗熟浆果</a></sub></td>
    <td align="center"><a href="examples/the-vase-holds-the-spring/showcase.jpg"><img src="assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="A painted folding screen with pink, vermilion, pale blue and ochre peonies gathered in a blue-and-white porcelain vase. Two small birds face one another above a blue-green rock and detached petals cross the upper panels. · 六扇屏风上，粉红、朱红、淡青和赭黄牡丹从青花瓷瓶中伸出。两只小鸟在青绿色山石上方相向而栖，几片花瓣飘过上方的折缝。"></a><br><sub><b>Korean minhwa</b><br>朝鲜民画<br><a href="examples/the-vase-holds-the-spring/README.md">The Vase Holds the Spring · 一瓶留住春天</a></sub></td>
    <td align="center"><a href="examples/the-falcon-crosses-the-court/showcase.jpg"><img src="assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="A Persian miniature of a falcon crossing above a tilted pool between a keeper and a gallery · 波斯细密画中的猎隼飞过斜向水池，两侧是驯鸟人和宫殿楼廊"></a><br><sub><b>Persian miniature</b><br>波斯细密画<br><a href="examples/the-falcon-crosses-the-court/README.md">The Falcon Crosses the Court · 隼过庭院</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-river-remembers-the-rain/showcase.jpg"><img src="assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="A large patterned Gond fish turning toward a brown current with a school of smaller fish · 一条带有细密色纹的贡德风格大鱼转向褐色水流，小鱼群从下方回旋"></a><br><sub><b>Indian Gond painting</b><br>印度贡德绘画<br><a href="examples/the-river-remembers-the-rain/README.md">The River Remembers the Rain · 河流记得雨</a></sub></td>
    <td align="center"><a href="examples/when-the-balsas-bends/showcase.jpg"><img src="assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="A blue-green river enters at lower left, loops around tawny terraces and rocks, and recedes between russet and olive hills. Small branching trees and reeds line the banks on fibrous ochre paper. · 青绿河道自左下方入画，环绕黄褐色梯田与岩石，消失在赭红与橄榄色山丘间。细枝树木和芦草分布在岸边，赭色纸面露出树皮纤维。"></a><br><sub><b>Mexican amate bark paper painting</b><br>墨西哥阿马特树皮纸画<br><a href="examples/when-the-balsas-bends/README.md">When the Balsas Bends · 巴尔萨斯河转弯处</a></sub></td>
    <td align="center"><a href="examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="Two facing vellum leaves with red and blue ivy borders. A starry town stands beneath a Latin rubric on the left. On the right, a hare braces its paws on a bending stem and pulls a tilted gold O away from an O-shaped bare patch in a blue initial panel. · 两页羊皮纸摊开，红蓝常春藤沿页边伸展。左页的拉丁文红题下有一座星夜小城。右页的野兔前爪抵住弯曲的藤枝，衔绳拖走倾斜的金色 O，蓝色字框里留下同形的裸露底层。"></a><br><sub><b>Western medieval manuscript illumination</b><br>西欧中世纪彩饰手抄本插画<br><a href="examples/the-hare-that-stole-the-moon/README.md">The Hare That Stole the Moon · 兔子偷走了月亮</a></sub></td>
    <td align="center"><a href="examples/the-garden-of-green-tara/showcase.jpg"><img src="assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="A Tibetan thangka-style painting of Green Tara above a lotus pond and mountain garden · 莲池和山间花园上方，绿度母端坐莲台的藏传唐卡风格画作"></a><br><sub><b>Tibetan thangka</b><br>藏传唐卡<br><a href="examples/the-garden-of-green-tara/README.md">The Garden of Green Tara · 绿度母之园</a></sub></td>
  </tr>
</table>

### Graphic composition and layout · 图形构成与版式

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/after-the-factory/showcase.jpg"><img src="assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="A red and black brutalist factory poster with large letterforms and an abruptly cut waveform · 红黑粗野主义工厂海报，大字之间是一道戛然而止的声波"></a><br><sub><b>Brutalist poster</b><br>粗野主义海报<br><a href="examples/after-the-factory/README.md">After the Factory · 工厂之后</a></sub></td>
    <td align="center" colspan="2"><a href="examples/at-the-edge-of-the-sky/showcase.jpg"><img src="assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="Art Deco planetarium poster with a stepped facade beneath a fan-shaped celestial chart · 阶梯式天文馆立面上方展开扇形星空图的 Art Deco 海报"></a><br><sub><b>Art Deco</b><br>Art Deco<br><a href="examples/at-the-edge-of-the-sky/README.md">At the Edge of the Sky · 天幕边缘</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/sound-in-space/showcase.jpg"><img src="assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="Bauhaus acoustics poster with red outgoing waves and smaller black reflections · 包豪斯声学海报，红色波前向墙面推进，黑色回波向内折返"></a><br><sub><b>Bauhaus</b><br>包豪斯<br><a href="examples/sound-in-space/README.md">Sound in Space · 空间里的声音</a></sub></td>
    <td align="center"><a href="examples/read-the-city/showcase.jpg"><img src="assets/showcase-thumbs/read-the-city.jpg" width="176" alt="A Swiss typography poster with a large black headline and four red route bands · 黑色大标题与四条红色转弯路线组成的 Swiss 排版海报"></a><br><sub><b>Swiss typography</b><br>Swiss 排版<br><a href="examples/read-the-city/README.md">Read the City · 读城</a></sub></td>
    <td align="center"><a href="examples/the-open-interval/showcase.jpg"><img src="assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="A De Stijl composition of red, blue, yellow, white and black with a widening white interval · 红、蓝、黄、白与黑构成的德斯蒂尔图案，白色间隔逐渐打开"></a><br><sub><b>De Stijl</b><br>德斯蒂尔<br><a href="examples/the-open-interval/README.md">The Open Interval · 敞开的间隔</a></sub></td>
    <td align="center"><a href="examples/side-b/showcase.jpg"><img src="assets/showcase-thumbs/side-b.jpg" width="176" alt="Memphis poster with a turning record, violet ground, B-side label, and coral zigzag · 淡紫底色上的孟菲斯海报，唱片翻到 B 面并带出珊瑚红折线"></a><br><sub><b>Memphis design</b><br>孟菲斯设计<br><a href="examples/side-b/README.md">Side B · 唱片 B 面</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-night-orchard/showcase.jpg"><img src="assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="Art Nouveau botanical poster with sweeping cactus branches and a luminous flower beside ivory lettering · 弧形仙人掌枝条托起浅色花朵，旁边是象牙色标题字的新艺术海报"></a><br><sub><b>Art Nouveau</b><br>新艺术<br><a href="examples/the-night-orchard/README.md">The Night Orchard · 夜之果园</a></sub></td>
    <td align="center"><a href="examples/breath-between-bells/showcase.jpg"><img src="assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="Ultramarine lettering that diminishes from two large capital B shapes with a long interval between them · 两组以大写 B 涌起并逐渐收小的群青字形，中间留出长停顿"></a><br><sub><b>Typographic poster</b><br>字体主导海报<br><a href="examples/breath-between-bells/README.md">Breath Between Bells · 钟声之间</a></sub></td>
    <td align="center"><a href="examples/room-for-a-pause/showcase.jpg"><img src="assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="A minimal blue pause sign on cream, with a human profile cut out of the center · 米白底上的蓝色极简暂停符号，中间留出人的侧脸"></a><br><sub><b>Minimalist graphic design</b><br>极简平面设计<br><a href="examples/room-for-a-pause/README.md">Room for a Pause · 留一处停顿</a></sub></td>
    <td align="center"><a href="examples/the-still-point/showcase.jpg"><img src="assets/showcase-thumbs/the-still-point.jpg" width="176" alt="A cream opening in a wavy field of fine blue and orange stripes · 蓝橙色细条纹弯绕着米白色开口的欧普艺术图案"></a><br><sub><b>Op art</b><br>欧普艺术<br><a href="examples/the-still-point/README.md">The Still Point · 静止之点</a></sub></td>
  </tr>
</table>

### Character performance and narrative illustration · 角色表演与叙事插画

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-weight-of-the-bell/showcase.jpg"><img src="assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="An inked bell tower scene with a ringer braced against the rope of a massive swinging bell · 漫画墨线画出的钟楼里，敲钟人在巨钟下站稳双脚拉住绳索"></a><br><sub><b>Comic inking</b><br>漫画墨线<br><a href="examples/the-weight-of-the-bell/README.md">The Weight of the Bell · 钟的重量</a></sub></td>
    <td align="center"><a href="examples/the-third-dancer/showcase.jpg"><img src="assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="Two dancers join hands and cast the silhouette of a single larger dancer onto a rehearsal-room wall · 排练室里两位舞者牵手，墙上的影子合成一个更大的舞者剪影"></a><br><sub><b>Narrative silhouette illustration</b><br>剪影叙事插画<br><a href="examples/the-third-dancer/README.md">The Third Dancer · 第三位舞者</a></sub></td>
    <td align="center"><a href="examples/an-island-for-two/showcase.jpg"><img src="assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="A person in an orange raincoat offers a dry stepping stone to a hesitant small dog · 橙色雨衣的人在干燥的踏石上让出空位，等抬爪犹豫的小狗过来"></a><br><sub><b>Flat vector illustration</b><br>扁平矢量插画<br><a href="examples/an-island-for-two/README.md">An Island for Two · 两个人的小岛</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/someone-left-the-light-running/showcase.jpg"><img src="assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="Wordless black-and-white depot interior. A peaked-cap inspector stands left of a dark streetcar with empty windows. The inspection lamp catches the lower front apron, one wheel and wet shoeprints approaching from the lower right. · 无字黑白漫画。头戴大檐帽的巡检员站在电车左侧，车窗空无一人。手灯擦亮车头下沿、一只车轮和从右下方延伸过来的湿鞋印。"></a><br><sub><b>Film noir comics</b><br>黑色电影漫画<br><a href="examples/someone-left-the-light-running/README.md">Someone Left the Light Running · 有人忘了关灯</a></sub></td>
    <td align="center"><a href="examples/one-floor-too-high/showcase.jpg"><img src="assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="A courier with a red parcel at the upper door notices a resident gesturing from downstairs · 拿着红色包裹的快递员站在楼上门前，回头看见楼下招手的住户"></a><br><sub><b>Ligne claire comics</b><br>清线漫画<br><a href="examples/one-floor-too-high/README.md">One Floor Too High · 多走了一层</a></sub></td>
    <td align="center"><a href="examples/the-last-seat-on-the-branch/showcase.jpg"><img src="assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="A round warm-colored owl makes space on a curved branch for a little blue bird · 暖橙色圆身猫头鹰在弧形树枝上让出座位，迎接飞来的蓝色小鸟"></a><br><sub><b>Geometric picture-book illustration</b><br>几何童书插画<br><a href="examples/the-last-seat-on-the-branch/README.md">The Last Seat on the Branch · 枝头最后一个座位</a></sub></td>
    <td align="center"><a href="examples/the-city-on-mute/showcase.jpg"><img src="assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="A giant red key marked with a speaker and a cross presses down on a gold bell. Beneath its left support, a dark roof crack opens into a pale, jagged gap between the two halves of a blue-green building. · 巨大的红色按键上有扬声器和叉号，压在金色警钟上。左侧钟座下的深色裂缝穿过屋顶，在蓝绿色楼体之间张开一道浅色锯齿状缺口。"></a><br><sub><b>Editorial metaphor illustration</b><br>社论隐喻插画<br><a href="examples/the-city-on-mute/README.md">The City on Mute · 静音的城市</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/public-consultation/showcase.jpg"><img src="assets/showcase-thumbs/public-consultation.jpg" width="176" alt="A silver-haired chair grins behind a wooden dais. An envelope enters the brass slot, others slide through a clear chute, and another drops into a wastebasket. · 银发议长坐在木制讲台后微笑。一封信正进入黄铜投口，几封信沿着透明滑道下行，另一封落向装满信件的纸篓。"></a><br><sub><b>Satirical cartoon</b><br>讽刺漫画<br><a href="examples/public-consultation/README.md">Public Consultation · 公开征求意见</a></sub></td>
    <td align="center"><a href="examples/the-dandelion-takes-off/showcase.jpg"><img src="assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="A cream-colored ghost with a trailing lavender hem grips a bowed green stem above wind-bent grass. A dandelion seed head rises to the upper right, shedding a few pale seeds into the violet sky. · 浅奶油色的小幽灵拖着淡紫色尾摆，悬在随风弯曲的草尖上方。它抓住弯弯的绿色花茎，右上方的蒲公英种子球向紫色天空放出几颗带伞毛的种子。"></a><br><sub><b>Chibi cel shading</b><br>Q版卡通渲染<br><a href="examples/the-dandelion-takes-off/README.md">The Dandelion Takes Off · 蒲公英起飞了</a></sub></td>
    <td align="center"><a href="examples/the-room-that-holds-the-tide/showcase.jpg"><img src="assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="A rising blue wave appears inside a mirror at the end of an ordinary seaside guesthouse hallway · 普通的海边旅店走廊尽头，镜子里卷起一道蓝色海浪"></a><br><sub><b>Surreal illustration</b><br>超现实插画<br><a href="examples/the-room-that-holds-the-tide/README.md">The Room That Holds the Tide · 把潮水留住的房间</a></sub></td>
    <td align="center"><a href="examples/a-place-in-the-sun/showcase.jpg"><img src="assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="Three wordless panels show a café worker moving a chair into sunlight for a returning customer · 三格无字连环画中，咖啡馆店员把椅子移进阳光，让熟客坐下"></a><br><sub><b>Wordless sequential art</b><br>无字连环叙事<br><a href="examples/a-place-in-the-sun/README.md">A Place in the Sun · 有阳光的座位</a></sub></td>
  </tr>
</table>

### Spatial modeling and lighting · 空间建模与光照

<table>
  <tr>
    <td align="center"><a href="examples/a-window-in-a-pitcher/showcase.jpg"><img src="assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="A partly filled clear pitcher bends the blue window grille and focuses sunlight on a stone surface · 半壶清水和厚玻璃折弯了蓝色窗格，台面上可见玻璃聚起的阳光"></a><br><sub><b>Rendering refraction in transparent materials</b><br>透明材质折射渲染<br><a href="examples/a-window-in-a-pitcher/README.md">A Window in a Pitcher · 水壶里的窗</a></sub></td>
    <td align="center"><a href="examples/shelter-at-three-ten/showcase.jpg"><img src="assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="A small wheeled robot shelters beneath a blue shop awning near rainy pavement and warm lamplight · 蓝色商铺屋檐下的小型轮式机器人，旁边洒着暖灯，面前路面落着雨"></a><br><sub><b>Soft-lit 3D illustration</b><br>柔光 3D 插画<br><a href="examples/shelter-at-three-ten/README.md">Shelter at 03:10 · 凌晨三点十分的屋檐</a></sub></td>
    <td align="center"><a href="examples/the-after-hours-radio/showcase.jpg"><img src="assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="A dark enamel tabletop radio with a perforated metal speaker grille and knurled silver tuning dial · 深色搪瓷台式收音机，带冲孔金属网罩和银色滚花调谐旋钮"></a><br><sub><b>Photorealistic product still life</b><br>写实产品静物<br><a href="examples/the-after-hours-radio/README.md">The After-Hours Radio · 深夜电台</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-jar-wont-budge/showcase.jpg"><img src="assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="A clay raccoon puppet braces itself with both paws against a red jam jar on a kitchen workbench · 厨房工作台上，黏土浣熊用两只爪子使劲拧红色果酱罐"></a><br><sub><b>Clay stop-motion look</b><br>黏土定格质感<br><a href="examples/the-jar-wont-budge/README.md">The Jar Won’t Budge · 拧不开的果酱罐</a></sub></td>
    <td align="center"><a href="examples/the-glaciers-blue-door/showcase.jpg"><img src="assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="A faceted blue glacier spanning a meltwater stream beneath a large natural arch · 低多边形蓝色冰川形成巨大的天然冰拱，下方流过融水"></a><br><sub><b>Low-poly</b><br>低多边形<br><a href="examples/the-glaciers-blue-door/README.md">The Glacier’s Blue Door · 冰川的蓝门</a></sub></td>
    <td align="center"><a href="examples/a-garden-on-three-levels/showcase.jpg"><img src="assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="A three-level isometric rooftop garden with a central cistern, steps, water channels and gardeners · 等轴视角的三层屋顶花园，中央水池、台阶和细水渠把花床与园丁连在一起"></a><br><sub><b>Isometric illustration</b><br>等轴插画<br><a href="examples/a-garden-on-three-levels/README.md">A Garden on Three Levels · 三层花园</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/last-stop-in-miniature/showcase.jpg"><img src="assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="A lit miniature tram beside an empty shelter on a wood-edged model railway base at dusk · 黄昏里亮着灯的微缩电车停在空候车亭旁，铁轨和站台置于包木的模型底座上"></a><br><sub><b>Miniature model rendering</b><br>微缩模型渲染<br><a href="examples/last-stop-in-miniature/README.md">Last Stop, in Miniature · 微缩终点站</a></sub></td>
    <td align="center"><a href="examples/the-shape-of-a-note/showcase.jpg"><img src="assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="A wireframe cello with copper-colored curved plates, blue ribs, and a highlighted bridge and strings · 线框大提琴的琴板呈铜色、侧板呈冷蓝色，琴码和四根琴弦从网格中亮起"></a><br><sub><b>Wireframe rendering</b><br>线框渲染<br><a href="examples/the-shape-of-a-note/README.md">The Shape of a Note · 音符的形状</a></sub></td>
    <td align="center"><a href="examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="Two overhead cables cross the setting sun toward a ribbed copper canopy. A suspended green car faces a deck that climbs by stairs to a lit gate, with open steel trestles descending into clouds. · 两条架空缆索越过落日伸向有肋纹的铜色顶棚。青绿色车厢悬在甲板边，楼梯通往亮着灯的换乘门，钢制桁架向下隐入云层。"></a><br><sub><b>Modular game environment rendering</b><br>模块化游戏场景渲染<br><a href="examples/the-waystation-above-the-cloudline/README.md">The Waystation Above the Cloudline · 云海上的中转站</a></sub></td>
  </tr>
</table>

### Scientific illustration and visual explanation · 科学绘图与视觉说明

<table>
  <tr>
    <td align="center"><a href="examples/the-lamp-that-folds-flat/showcase.jpg"><img src="assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="An engineering blueprint for two folding reading-light panels with aligned orthographic views and three dimensioned positions · 双片折叠阅读灯工程蓝图，含对齐的正投影视图及三个带尺寸的折叠状态"></a><br><sub><b>Engineering blueprint</b><br>工程蓝图<br><a href="examples/the-lamp-that-folds-flat/README.md">Berth Folio · 卧铺折叠灯</a></sub></td>
    <td align="center"><a href="examples/inside-the-last-lifeboat/showcase.jpg"><img src="assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="An orange polar lifeboat pitched upward on a blue swell, cut away to reveal the boarding stairs, seats and helm · 橙色极地救生艇迎着蓝色浪头抬起，剖面露出登艇台阶、座舱和驾驶台"></a><br><sub><b>Cutaway diagram</b><br>剖视图解<br><a href="examples/inside-the-last-lifeboat/README.md">Inside the Last Lifeboat · 最后一艘救生艇的内部</a></sub></td>
    <td align="center"><a href="examples/how-much-evidence-fits/showcase.jpg"><img src="assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="A curve compares keyword ranking with added reranking at budgets of 1, 2, 4 and 8 passages. At four passages the hit counts are 144 and 192 of 240. Paired bars show hit rates rising from 80% to 85% on fact lookup, 55% to 80% on paraphrase and 45% to 75% on comparison questions. A ring partitions the 48 reranked misses into 24 name collisions, 14 wrong editions and 10 gold passages outside the candidate pool. · 曲线比较关键词排序和增加重排后在 1、2、4、8 个段落预算下的命中率。预算为四个段落时，两种方法在 240 题中分别命中 144 题和 192 题。分组条形图显示，事实查找题的命中率从 80% 升至 85%，改写题从 55% 升至 80%，比较题从 45% 升至 75%。环形图将重排后未命中的 48 题分为三类：24 题名称混淆，14 题版本错误，10 题的正确段落未进入候选集。"></a><br><sub><b>Scientific results figures</b><br>科研结果图<br><a href="examples/how-much-evidence-fits/README.md">How Much Evidence Fits? · 多少证据才够？</a></sub></td>
    <td align="center"><a href="examples/the-cold-ledger/showcase.jpg"><img src="assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="Coral-coloured financial graphic titled The Cold Ledger, with a whole pear and cut pear above a six-row chart. The £80k budgeted loss moves by +£90k spot fruit sales, +£55k contract storage, −£30k electricity and +£25k reduced spoilage to £60k actual operating profit. A cream bar marks the first crossing to £10k above zero. Winter quarter, illustrative figures. · 珊瑚色财务图《The Cold Ledger》，图表上方绘有整只梨与剖开的梨。冬季经营利润从预算亏损 8 万英镑，经水果现货销售增加 9 万、合同仓储增加 5.5 万、电力成本减少利润 3 万和损耗下降增加 2.5 万，最终盈利 6 万英镑。奶油色条显示现货销售使利润超过零线 1 万英镑。数据为示例。"></a><br><sub><b>Financial and business charts</b><br>财务与经营分析图<br><a href="examples/the-cold-ledger/README.md">The Cold Ledger · 冷库的账本</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/a-watershed-in-morning-light/showcase.jpg"><img src="assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="Shaded terrain map of two alpine glaciers, their meltwater confluence and a downstream gorge · 两条高山冰川的地形晕渲图，标出融水交汇处与下游峡谷"></a><br><sub><b>Shaded relief map</b><br>地形晕渲地图<br><a href="examples/a-watershed-in-morning-light/README.md">The Serein Watershed · 塞兰分水岭</a></sub></td>
    <td align="center"><a href="examples/last-trains-through-the-bay/showcase.jpg"><img src="assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="A late-night rail map for a fictional bay with four rail services and a shared two-track crossing between two shores · 虚构海湾的夜间轨道地图，四条线路在两岸之间通过一处共线跨海段"></a><br><sub><b>Transit map</b><br>交通线路图<br><a href="examples/last-trains-through-the-bay/README.md">Latchwater Night Rail · 拉奇沃特夜间轨道</a></sub></td>
    <td align="center"><a href="examples/the-lens-comes-apart/showcase.jpg"><img src="assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="Exploded harbor signal lamp on white. A red-handled crank approaches the teal frame from the lower left. A shutter wheel, pale glass lens and three screws separate to the right along dotted guides. · 白底上的港口信号灯爆炸图。红柄曲柄从左下方接入青绿色灯框，快门轮、浅绿色玻璃透镜和三枚螺钉沿虚线向右依次分离。"></a><br><sub><b>Exploded assembly drawing</b><br>爆炸装配图<br><a href="examples/the-lens-comes-apart/README.md">The Lens Comes Apart · 透镜散开之后</a></sub></td>
    <td align="center"><a href="examples/the-cistern-knows-when/showcase.jpg"><img src="assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="Two cutaway cisterns on a light green field. At low water the copper float hangs low, the opposite end of its lever holds a dark pad above an inlet, and water arcs out. At full level the float rises, the lever turns about a fixed pivot and the pad covers the inlet. · 浅绿色背景上并列着两个水箱剖面。低水位时，铜浮球下垂，杠杆另一端的深色密封垫抬离进水口，水从口中流出。水位升高后，浮球抬起，杠杆绕支点转动，密封垫盖住进水口。"></a><br><sub><b>Mechanism and principle diagrams</b><br>机制与原理示意图<br><a href="examples/the-cistern-knows-when/README.md">The Cistern Knows When · 水满之后</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/who-gets-the-night-back/showcase.jpg"><img src="assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="Pictorial statistics poster on a dark violet ground. Each symbol represents ten streetlights. Mint lamps cast striped beams downward. Orange lamps send rays upward. Of 120 lights per neighborhood, North Hill has converted 100, East Works 60 and Low Quay 80. The figures are illustrative. · 深紫色底的图形统计海报，每个图符代表十盏路灯。薄荷绿路灯的光束向下，橙色路灯的光线向上。每区有 120 盏，North Hill 已改造 100 盏，East Works 60 盏，Low Quay 80 盏。数据为示意。"></a><br><sub><b>ISOTYPE pictorial statistics</b><br>ISOTYPE 图像统计<br><a href="examples/who-gets-the-night-back/README.md">Who Gets the Night Back? · 谁拿回了夜晚？</a></sub></td>
    <td align="center"><a href="examples/the-hour-the-city-cooled/showcase.jpg"><img src="assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="An annotated cooling chart for two fictional city locations, highlighting the three-hour gap between their first readings below 30°C · 虚构城市两处地点的降温图，标注首次低于 30°C 的时点相差三小时"></a><br><sub><b>Narrative data graphic</b><br>数据叙事图<br><a href="examples/the-hour-the-city-cooled/README.md">The Hour the City Cooled · 城市凉下来的那一小时</a></sub></td>
    <td align="center"><a href="examples/a-boat-from-one-sheet/showcase.jpg"><img src="assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="Step-by-step instructions for folding a paper boat, with paired corner marks and a finished hull on a dark field · 折纸船分步图，标出两侧折角并在深色背景中展示完成的船身"></a><br><sub><b>Step-by-step diagram</b><br>分步操作图解<br><a href="examples/a-boat-from-one-sheet/README.md">The Paper Boat · 纸船</a></sub></td>
    <td align="center"><a href="examples/river-watch/showcase.jpg"><img src="assets/showcase-thumbs/river-watch.jpg" width="176" alt="River Watch dashboard comparing upstream and downstream stages, alert windows and hourly readings · 河道观测仪表盘，对比上下游水位、超警戒时段及逐小时读数"></a><br><sub><b>Data dashboard design</b><br>数据仪表盘<br><a href="examples/river-watch/README.md">River Watch · 河道观测</a></sub></td>
  </tr>
</table>

### Pixel constraints and procedural graphics · 像素约束与程序图形

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="A rust-red maintenance tram with amber windows and a folded crane in a snowy pixel-art switching yard · 像素画中的积雪调车场，一辆铁锈红维修电车亮着暖窗，车尾装有收起的吊臂"></a><br><sub><b>Pixel art</b><br>像素画<br><a href="examples/the-last-tram-beneath-the-snow/README.md">Before the First Shift · 第一班之前</a></sub></td>
    <td align="center" colspan="2"><a href="examples/a-light-beyond-the-breakers/showcase.jpg"><img src="assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="Two-color dithered lighthouse and sea with a breaking wave interrupting a fan of light · 两色抖动绘制的海上灯塔，翻卷的浪头截断扇形光束"></a><br><sub><b>1-bit dithering</b><br>1-bit 抖动<br><a href="examples/a-light-beyond-the-breakers/README.md">A Light Beyond the Breakers · 碎浪之外的一盏灯</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/signal-through-the-rain/showcase.jpg"><img src="assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="Monospaced ASCII art of a radio mast rising from a night skyline through diagonal rain · 等宽 ASCII 字符画，广播塔从夜间楼群升起，斜雨扫过两侧"></a><br><sub><b>ASCII art</b><br>ASCII 字符画<br><a href="examples/signal-through-the-rain/README.md">Signal Through the Rain · 雨中的信号</a></sub></td>
    <td align="center"><a href="examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="Two streams of small birds split around a dusk clock tower and reunite against the pink sky · 粉色暮空中，两股鸟群绕过钟楼后重新汇合"></a><br><sub><b>Particle systems and flocking graphics</b><br>粒子系统与群集图形<br><a href="examples/the-flock-opens-around-the-tower/README.md">The Flock Opens Around the Tower · 鸟群在钟塔前分开</a></sub></td>
    <td align="center"><a href="examples/where-the-currents-almost-meet/showcase.jpg"><img src="assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="Fine copper and cyan flow-field lines curve past a narrow central pocket of dark negative space · 细密的铜色与青色流线绕过中央狭长的暗色留白"></a><br><sub><b>Generative flow-field art</b><br>流场生成艺术<br><a href="examples/where-the-currents-almost-meet/README.md">Slack Reach · 静水之间</a></sub></td>
    <td align="center"><a href="examples/the-coast-at-every-scale/showcase.jpg"><img src="assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="Fractal ochre coast with a broad cape, small hooked spit, enclosed tide pool and quiet dark sea · 赭色分形海岸包含大岬角、钩状沙嘴和封闭潮池，外侧是一片深色静海"></a><br><sub><b>Fractal graphics</b><br>分形图形<br><a href="examples/the-coast-at-every-scale/README.md">Returning Coast · 回旋海岸</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/every-landing-is-higher/showcase.jpg"><img src="assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="Impossible library staircase with four ascending flights returning to the same amber reading room · 不可能几何图，四段上行楼梯围成一圈，最后通回同一间暖亮的阅览室"></a><br><sub><b>Impossible geometry</b><br>不可能几何<br><a href="examples/every-landing-is-higher/README.md">After Hours · 闭馆之后</a></sub></td>
    <td align="center"><a href="examples/on-either-side-of-the-tide/showcase.jpg"><img src="assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="An interlocking tessellation of shorebirds and fish across a diagonal sand-and-water transition · 岸鸟与鱼沿斜向潮线交替出现，彼此共用轮廓的镶嵌图案"></a><br><sub><b>Procedural tessellation</b><br>程序化镶嵌<br><a href="examples/on-either-side-of-the-tide/README.md">Tide Line · 潮线</a></sub></td>
    <td align="center"><a href="examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="Original reaction–diffusion image of a retreating salt flat, with sparse mineral islands and a dense blue-green wet margin · 以反应扩散绘制的退水盐湖，稀疏盐斑向密集的蓝绿色湿地边缘过渡"></a><br><sub><b>Reaction–diffusion patterns</b><br>反应扩散纹样<br><a href="examples/after-the-salt-lake-withdrew/README.md">The Last Wet Margin · 最后一道湿岸</a></sub></td>
    <td align="center"><a href="examples/the-bridge-under-moonlight/showcase.jpg"><img src="assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="Pale pin-to-pin string art of a moonlit masonry bridge, its sparse reflected threads enclosing a near-circle of darkness · 浅色绕线勾出的月夜石拱桥，稀疏倒影与桥拱围成近圆形暗部"></a><br><sub><b>String art</b><br>绕线画<br><a href="examples/the-bridge-under-moonlight/README.md">The Bridge Under Moonlight · 月下的拱桥</a></sub></td>
  </tr>
</table>

## Styles · 画风

**101 style cards and technique guides across 10 families.** Each style explains which visual features to establish, how to draw them and what to check in the rendered image. Style cards can be combined.  
**10 个大类、101 种画风。** 每种都有风格卡和技法，说明先处理哪些特征、怎样绘制、看图时检查什么。风格卡也可以组合。

<details>
<summary>Marks, lines and grain · 笔迹、线条与颗粒 (10)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Graphite sketch · 石墨素描](styles/graphite/STYLE.md) | Soft graphite tones and fine hatching describe gradual turns in form. · 柔和的石墨灰阶和细排线表现体积的缓慢转折。 |
| 2 | [Charcoal · 炭笔](styles/charcoal/STYLE.md) | Powdery blacks form broad shadow masses, with bright marks lifted out of the charcoal. · 粉质炭黑连成大片暗部，擦去炭粉后露出亮部。 |
| 3 | [Colored pencil · 彩铅](styles/colored-pencil/STYLE.md) | Layered color strokes follow the form and leave the grain of the paper visible. · 层叠的彩色笔触顺着形体转折，保留可见的纸纹。 |
| 4 | [Pen drawing · 钢笔画](styles/pen-drawing/STYLE.md) | Varied line weight defines edges, and directional hatching gives the surface volume. · 用线条粗细区分边缘，以有方向的排线表现体积。 |
| 5 | [Marker · 马克笔](styles/marker/STYLE.md) | Broad chisel-tip bands describe planes, with darker overlaps between passes. · 宽阔的斜头笔带概括平面，笔触叠压处颜色更深。 |
| 6 | [Stippling · 点描](styles/stippling/STYLE.md) | Shadows and highlights emerge from changes in the spacing of individual dots. · 通过点的疏密变化形成明暗和体积。 |
| 7 | [Crayon · 蜡笔](styles/crayon/STYLE.md) | Waxy strokes catch the raised grain of the paper, with denser color where pressure increases. · 蜡质笔触擦过凸起的纸纹，重压处颜色更饱满。 |
| 8 | [Chalk drawing · 粉笔素描](styles/chalk-drawing/STYLE.md) | Toned paper supplies the midtones, and white chalk picks out the lit planes. · 有色纸承担中间调，白色粉笔提亮受光面。 |
| 9 | [Silverpoint · 银尖笔素描](styles/silverpoint/STYLE.md) | Fine silver lines on a prepared ground build delicate changes in tone. · 在处理过的底面上用纤细银线叠出微妙灰阶。 |
| 10 | [Continuous line · 连续线描](styles/continuous-line/STYLE.md) | A single unbroken line describes the gesture and loops back to show overlaps. · 一根连贯的线勾勒姿态，再用回转交代遮挡关系。 |

</details>

<details>
<summary>Pigment, layers and modeling · 颜料、色层与塑形 (10)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Watercolor · 水彩](styles/watercolor/STYLE.md) | Transparent washes, paper-white highlights and a mix of crisp and bleeding edges. · 透明色层、纸面留白，以及清晰与晕开的边缘。 |
| 2 | [Gouache · 水粉](styles/gouache/STYLE.md) | Matte, opaque color groups light and shadow, with pale accents painted over darker passages. · 哑光厚色把明暗归纳成色块，浅色细节可盖在深色上。 |
| 3 | [Acrylic painting · 丙烯画](styles/acrylic/STYLE.md) | Quick-drying layers support both transparent glazes and crisp, opaque corrections. · 快干色层既能薄涂罩色，也能用清晰的不透明笔触覆盖前一层。 |
| 4 | [Oil painting / impasto · 油画／厚涂](styles/oil-impasto/STYLE.md) | Loaded strokes follow the form, and raised ridges of paint catch the light. · 厚重笔触顺着形体走，隆起的颜料脊会接住亮光。 |
| 5 | [Oil pastel · 油画棒](styles/oil-pastel/STYLE.md) | Thick, oily colors drag into one another, with sharp marks scratched through the surface. · 厚实的油性色层可以拖擦相混，也可以刮开上层露出锐利痕迹。 |
| 6 | [Soft pastel · 粉彩](styles/soft-pastel/STYLE.md) | Powdery warm and cool strokes sit side by side and blend where forms turn. · 冷暖粉质笔触并置，在形体转折处柔和混合。 |
| 7 | [Pen and wash · 钢笔淡彩](styles/pen-wash/STYLE.md) | Ink lines fix the structure, and translucent washes carry light and shadow across it. · 墨线确定结构，半透明的晕染贯穿各部分的明暗。 |
| 8 | [Egg tempera · 蛋彩画](styles/egg-tempera/STYLE.md) | Fine, quick-drying strokes build subtle form in layers over a light ground. · 浅色底上的细密快干笔触层层叠加，塑造细微体积。 |
| 9 | [Fresco · 湿壁画](styles/fresco/STYLE.md) | Broad shapes read at wall scale, with sections of painted plaster meeting along contours. · 宽大的形体适合在墙面远观，分段绘制的湿灰泥沿轮廓接合。 |
| 10 | [Airbrush illustration · 喷枪插画](styles/airbrush/STYLE.md) | Feathered spray makes smooth gradients, with masks keeping selected edges sharp. · 细雾喷涂形成平滑渐变，遮罩保住需要锐利的边缘。 |

</details>

<details>
<summary>Separations, plates and impressions · 分色、制版与压印 (9)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Halftone printing · 网点印刷](styles/halftone/STYLE.md) | Dots sit on a regular grid and vary in size to produce light and shadow. · 规则网点的大小随明暗变化，从稀疏亮部过渡到密实暗部。 |
| 2 | [Etching · 蚀刻版画](styles/etching/STYLE.md) | Fine lines printed from etched grooves cross and thicken into shadow. · 蚀刻凹槽印出纤细线条，交叉叠加后形成深暗部。 |
| 3 | [Cyanotype · 蓝晒](styles/cyanotype/STYLE.md) | Pale silhouettes sit on a Prussian blue ground, with softer edges where objects lift off the paper. · 浅色剪影浮在普鲁士蓝底上，物体离纸处的边缘更柔和。 |
| 4 | [Woodcut · 木刻版画](styles/woodcut/STYLE.md) | Carved white channels break up solid ink shapes and follow the form. · 刻出的白色刀痕穿过实墨色块，随形体转折。 |
| 5 | [Riso · Riso](styles/riso/STYLE.md) | Separate spot inks overlap to create extra colors and retain the texture of the print. · 多种专色油墨分别印制，叠印处形成新颜色并保留印刷颗粒。 |
| 6 | [Screen printing · 丝网印刷](styles/screenprint/STYLE.md) | Flat spot colors meet at clean, stencil-defined edges. · 平整的专色色块沿模板形成的清晰边界相接。 |
| 7 | [Lithography · 石版画](styles/lithography/STYLE.md) | Grainy crayon marks and fluid tusche washes share the same printed surface. · 颗粒状蜡笔痕迹和流动的石版墨水色层出现在同一张印面上。 |
| 8 | [Copperplate mezzotint · 铜版美柔汀](styles/mezzotint/STYLE.md) | A velvety black ground gives way to smooth light where the copper plate is scraped and burnished. · 天鹅绒般的深黑底上，刮磨过的铜版区域印出平滑亮部。 |
| 9 | [Monotype · 单版画](styles/monotype/STYLE.md) | Wiped and pushed ink leaves broad, directional marks in a single impression. · 推抹湿墨留下宽阔而有方向的痕迹，主要画面在一次转印中形成。 |

</details>

<details>
<summary>Folds, assemblage and craft surfaces · 折叠、拼合与工艺表面 (10)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Paper cutting · 剪纸](styles/papercut/STYLE.md) | Cutouts and bridges of uncut paper form a single interlocking silhouette. · 镂空和留下的纸桥相互咬合，形成连成一体的剪影。 |
| 2 | [Paper collage · 纸拼贴](styles/paper-collage/STYLE.md) | Overlapping paper fragments show contrasting cut, torn and layered edges. · 纸片彼此叠压，剪边、撕边和叠层交界各有质感。 |
| 3 | [Paper sculpture · 纸雕](styles/paper-sculpture/STYLE.md) | Folds, exposed sheet edges and cast shadows reveal the depth of layered paper. · 折痕、露出的纸边和投影交代纸层之间的深度。 |
| 4 | [Embroidery · 刺绣](styles/embroidery/STYLE.md) | Rows of stitches follow the form, and layered threads rise above the surface. · 成排针脚顺着形体走，叠起的绣线高出底布。 |
| 5 | [Mosaic · 马赛克](styles/mosaic/STYLE.md) | Rows of tesserae turn with the form, with visible grout lines between them. · 成排镶嵌小片随形体转向，片间可见勾缝。 |
| 6 | [Stained glass · 彩色玻璃](styles/stained-glass/STYLE.md) | Lead cames trace the contours between pieces of colored, translucent glass. · 铅条勾出轮廓，围合能透过彩色光线的玻璃片。 |
| 7 | [Weft-faced tapestry · 织锦挂毯](styles/brocade-tapestry/STYLE.md) | Supplementary threads repeat brocade motifs, and separate wefts form tapestry’s blocks of color. · 织锦通过附加纹线重复图案，挂毯则用分区纬线织出相邻色块。 |
| 8 | [Glazed ceramic relief · 陶釉浮雕](styles/ceramic-glaze-relief/STYLE.md) | Glaze pools in recessed grooves and catches light on raised edges. · 釉料在凹槽里积聚，凸起的边缘接住亮光。 |
| 9 | [Wood marquetry · 木片镶嵌](styles/wood-marquetry/STYLE.md) | Flush pieces of veneer use contrasting grain directions and tones to describe planes. · 齐平拼接的木皮靠不同的木纹方向和色泽区分各个面。 |
| 10 | [Mother-of-pearl inlay in lacquer · 漆器螺钿](styles/mother-of-pearl-lacquer/STYLE.md) | Iridescent shell inlays flash against polished lacquer, picking out small shapes and contours. · 抛光漆面衬着闪动虹彩的贝壳嵌片，突出小形状及轮廓。 |

</details>

<details>
<summary>Regional visual traditions · 地域图像传统 (10)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Chinese ink painting · 中国水墨](styles/chinese-ink/STYLE.md) | Ink values, wet and dry brushwork and reserved paper establish depth. · 通过墨色浓淡、干湿笔触和留白拉开远近。 |
| 2 | [Gongbi heavy-color painting · 工笔重彩](styles/gongbi/STYLE.md) | Fine contours define forms and overlaps, with rich color built up in layered washes. · 细线勾出形体和遮挡，层层设色形成饱满色彩。 |
| 3 | [Dunhuang mural painting · 敦煌壁画](styles/dunhuang-mural/STYLE.md) | Wall-scaled compositions and mineral colors reflect the period, with wear and exposed plaster visible in aged surfaces. · 构图随墙面和时代而变，矿物色层、磨损和露底共同呈现壁画现存的质感。 |
| 4 | [Petrykivka decorative painting · 乌克兰彼得里基夫卡装饰画](styles/petrykivka/STYLE.md) | Branching sprays of flowers, leaves and berries are built from strokes shaped by brush pressure. · 花、叶和果实顺着枝条展开，单个纹样由提按笔触组成。 |
| 5 | [Korean minhwa · 朝鲜民画](styles/korean-minhwa/STYLE.md) | Clear outlines, emblematic motifs and patterned arrangements give folk subjects their distinctive rhythm. · 清楚的轮廓、吉祥象征和有规律的排布形成民画的节奏。 |
| 6 | [Persian miniature · 波斯细密画](styles/persian-miniature/STYLE.md) | Tilted courtyards, stacked architecture and fine contours show several parts of a story at once. · 倾斜俯视的庭院、层叠的建筑和细线色块让多个叙事情节同时可见。 |
| 7 | [Indian Gond painting · 印度贡德绘画](styles/gond-painting/STYLE.md) | Rows of dots and lines fill living forms, directing the eye along the body. · 成排的点线填入生物轮廓，引导视线沿形体流动。 |
| 8 | [Mexican amate bark paper painting · 墨西哥阿马特树皮纸画](styles/amate-painting/STYLE.md) | Strongly contoured figures, brush color and exposed bark paper shape Guerrero landscapes and narratives. · 鲜明轮廓、笔绘色彩和露出的树皮纸构成格雷罗地区的风景与叙事。 |
| 9 | [Western medieval manuscript illumination · 西欧中世纪彩饰手抄本插画](styles/medieval-manuscript-illumination/STYLE.md) | Ruled text, decorated initials, gold leaf and illustrated margins share the manuscript page. · 界线排定的文字、装饰首字母、金箔和页边插图共同构成手抄本页面。 |
| 10 | [Tibetan thangka · 藏传唐卡](styles/tibetan-thangka/STYLE.md) | Sacred figures on cloth follow established proportions, attributes and placement. · 布面上的宗教人物遵循对应画派的比例、持物及位置规范。 |

</details>

<details>
<summary>Graphic composition and layout · 图形构成与版式 (10)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Brutalist poster · 粗野主义海报](styles/brutalist-poster/STYLE.md) | Oversized lettering, exposed grids and abrupt crops give the poster a blunt visual hierarchy. · 超大字形、外露网格和突兀裁切形成直接的视觉层级。 |
| 2 | [Art Deco · Art Deco](styles/art-deco/STYLE.md) | Stepped and radiating patterns echo across silhouettes, borders and lettering. · 阶梯形和放射形结构在剪影、边框和字形中反复呼应。 |
| 3 | [Bauhaus · 包豪斯](styles/bauhaus/STYLE.md) | Type, geometric shapes and photographs share the layout through shifts in scale and position. · 文字、几何形与照片通过大小及位置变化组织在同一版面。 |
| 4 | [Swiss typography · Swiss 排版](styles/swiss-typography/STYLE.md) | An asymmetric layout uses shared columns and baselines to align the information. · 非对称版面用统一的栏线和基线对齐信息。 |
| 5 | [De Stijl · 德斯蒂尔](styles/de-stijl/STYLE.md) | Horizontal and vertical lines frame unequal color rectangles and open space. · 横竖线框住大小不一的矩形色块和留白。 |
| 6 | [Memphis design · 孟菲斯设计](styles/memphis-design/STYLE.md) | Off-center shapes, contrasting colors and playful patterns give the layout an upbeat rhythm. · 偏心构图、对比色和活泼纹样形成轻快的版面节奏。 |
| 7 | [Art Nouveau · 新艺术](styles/art-nouveau/STYLE.md) | Organic curves run from the subject into the border and lettering. · 有机曲线从主体延伸到边框和字形。 |
| 8 | [Typographic poster · 字体主导海报](styles/typographic-poster/STYLE.md) | Letterforms, line breaks and spacing make the words the main image. · 字形、断行和留白让文字本身成为主体画面。 |
| 9 | [Minimalist graphic design · 极简平面设计](styles/minimalist-graphic-design/STYLE.md) | A single visual contrast and generous spacing direct attention to one message. · 一个主要反差配合充足留白，把视线集中在一条信息上。 |
| 10 | [Op art · 欧普艺术](styles/op-art/STYLE.md) | Local shifts in a repeated grid make a flat surface appear to bulge, recede or move. · 规则网格局部偏移，让平面看起来隆起、凹陷或移动。 |

</details>

<details>
<summary>Character performance and narrative illustration · 角色表演与叙事插画 (11)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Comic inking · 漫画墨线](styles/comic-inking/STYLE.md) | Tapering ink lines, solid blacks and deliberate white gaps show weight and motion. · 粗细渐变的墨线、实黑色块和刻意留白表现重量与动作。 |
| 2 | [Narrative silhouette illustration · 剪影叙事插画](styles/silhouette-narrative/STYLE.md) | Solid profiles, contact points and gaps between limbs make the action legible. · 实色轮廓、接触点和肢体之间的空隙交代动作。 |
| 3 | [Flat vector illustration · 扁平矢量插画](styles/flat-vector-illustration/STYLE.md) | Overlapping flat color shapes and clear negative space describe gestures and depth. · 相叠的平涂色块和清楚的负形表现姿态与前后关系。 |
| 4 | [Film noir comics · 黑色电影漫画](styles/noir-comics/STYLE.md) | Deep monochrome shadows and selective light reveal just enough to build suspense. · 大面积单色暗部与局部光线只显出必要细节，营造悬念。 |
| 5 | [Ligne claire comics · 清线漫画](styles/ligne-claire/STYLE.md) | Even outlines and flat colors keep figures, props and surroundings equally legible. · 均匀的轮廓线和平涂色让人物、道具与环境都清晰可读。 |
| 6 | [Geometric picture-book illustration · 几何童书插画](styles/geometric-picture-book/STYLE.md) | A small family of repeated shapes keeps characters recognizable across poses and pages. · 少量反复出现的几何形让角色在不同姿势和页面中保持辨识度。 |
| 7 | [Editorial metaphor illustration · 社论隐喻插画](styles/editorial-metaphor/STYLE.md) | An unexpected interaction between familiar objects makes an abstract argument visible. · 熟悉的物体发生意外互动，把抽象观点变成可见的情节。 |
| 8 | [Satirical cartoon · 讽刺漫画](styles/caricature/STYLE.md) | Selective exaggeration of a feature, expression or pose makes the character and satire legible. · 有选择地夸张五官、表情或姿态，让人物性格与讽刺意味一眼可见。 |
| 9 | [Chibi cel shading · Q版卡通渲染](styles/cel-shading/STYLE.md) | Oversized heads, compact bodies and crisp blocks of shadow give characters a chibi look. · 大头短身配合边缘利落的阴影色块，形成 Q 版卡通效果。 |
| 10 | [Surreal illustration · 超现实插画](styles/surreal-illustration/STYLE.md) | An impossible change in scale, identity or space is grounded by consistent perspective and light. · 用一致的透视和光线，让尺度、身份或空间的超现实变化显得可信。 |
| 11 | [Wordless sequential art · 无字连环叙事](styles/wordless-sequential-art/STYLE.md) | Repeated props and eyelines carry the story visually from panel to panel. · 反复出现的道具和视线关系串起分格，画面独立讲完故事。 |

</details>

<details>
<summary>Spatial modeling and lighting · 空间建模与光照 (9)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Rendering refraction in transparent materials · 透明材质折射渲染](styles/transparent-refraction/STYLE.md) | Shifted background details and changes in tint reveal a transparent object’s shape and thickness. · 背景细节的偏移与色调变化显出透明物的形状和壁厚。 |
| 2 | [Soft-lit 3D illustration · 柔光 3D 插画](styles/soft-3d/STYLE.md) | Broad light sources and soft contact shadows reveal how modeled forms meet. · 宽大的光源和柔和的接触阴影交代模型相接的位置。 |
| 3 | [Photorealistic product still life · 写实产品静物](styles/product-still-life/STYLE.md) | Controlled studio reflections define a product’s finish, bevels and profile. · 经过控制的棚拍反射凸显产品的表面质感、倒角和轮廓。 |
| 4 | [Clay stop-motion look · 黏土定格质感](styles/claymation/STYLE.md) | Hand-shaped surfaces, visible joints and compressed contact points suggest clay puppets. · 手捏表面、可见接缝和压扁的接触处呈现黏土偶质感。 |
| 5 | [Low-poly · 低多边形](styles/low-poly/STYLE.md) | A small number of faces define the silhouette, with light separating the facets. · 少量多边形面塑造轮廓，光线区分各个切面。 |
| 6 | [Isometric illustration · 等轴插画](styles/isometric/STYLE.md) | Three equally foreshortened axes keep parallel edges and a consistent scale at every depth. · 三个轴向等比例缩短，平行边保持平行，物体在各处保持同样的比例。 |
| 7 | [Miniature model rendering · 微缩模型渲染](styles/miniature-diorama/STYLE.md) | A physical base, small-scale props and selective focus make the scene read as a miniature. · 实体底座、比例一致的小道具和选择性对焦让场景像微缩模型。 |
| 8 | [Wireframe rendering · 线框渲染](styles/wireframe-rendering/STYLE.md) | Visible mesh lines trace surface curvature and changes in cross section. · 可见网格线勾勒表面曲率和截面的变化。 |
| 9 | [Modular game environment rendering · 模块化游戏场景渲染](styles/modular-game-environment/STYLE.md) | Reusable 3D pieces form a navigable space, with landmarks, lighting and changes in height guiding the route. · 可复用的 3D 模块组成可穿行的空间，地标、光照和高差引导路线。 |

</details>

<details>
<summary>Scientific illustration and visual explanation · 科学绘图与视觉说明 (12)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Engineering blueprint · 工程蓝图](styles/blueprint/STYLE.md) | Aligned orthographic views and dimension lines specify the same object from several directions. · 对齐的正投影视图和尺寸标注从多个方向说明同一物体。 |
| 2 | [Cutaway diagram · 剖视图解](styles/cutaway-diagram/STYLE.md) | A selected section exposes internal passages and contacts within an assembled object. · 通过局部剖切显露装配体内部的通道和接触关系。 |
| 3 | [Scientific results figures · 科研结果图](styles/scientific-results-figures/STYLE.md) | Observations, effect estimates and uncertainty appear on comparable scales, with the unit of analysis clear. · 在可比较的尺度上展示观测值、效应估计和不确定性，并明确分析单位。 |
| 4 | [Financial and business charts · 财务与经营分析图](styles/financial-business-charts/STYLE.md) | Consistent measures and baselines make actuals, budgets, forecasts or drivers of change comparable. · 用统一的口径和基准比较实际值、预算、预测或变化来源。 |
| 5 | [Shaded relief map · 地形晕渲地图](styles/shaded-relief-map/STYLE.md) | Illumination of an elevation surface makes ridges, valleys and watersheds legible. · 用地形高程的光影表现山脊、河谷和流域。 |
| 6 | [Transit map · 交通线路图](styles/transit-map/STYLE.md) | Simplified routes and distinct transfer marks make it easy to follow a service between stations. · 简化的线路和醒目的换乘符号让人容易顺着站点读路线。 |
| 7 | [Exploded assembly drawing · 爆炸装配图](styles/exploded-assembly/STYLE.md) | Parts are spaced along their assembly axes so their positions and joins remain clear. · 零件沿装配轴分开摆放，保持安装位置和连接关系清晰。 |
| 8 | [Mechanism and principle diagrams · 机制与原理示意图](styles/mechanism-principle-diagrams/STYLE.md) | Arrows, contacts and signal paths show how an input produces a response. · 箭头、接触点和信号路径说明输入如何引起响应。 |
| 9 | [ISOTYPE pictorial statistics · ISOTYPE 图像统计](styles/isotype/STYLE.md) | Repeated pictograms each stand for the same quantity, as defined in a unit legend. · 重复的图标各代表同样数量，单个图标的单位由图例标明。 |
| 10 | [Narrative data graphic · 数据叙事图](styles/data-story/STYLE.md) | A sequence of annotated comparisons leads the reader from the data to a finding. · 一连串带标注的数据对比引导读者看出结论。 |
| 11 | [Step-by-step diagram · 分步操作图解](styles/step-by-step-diagram/STYLE.md) | Successive panels show what to do and what each step should look like when completed. · 连续分图说明每步怎么做，以及操作后应出现的状态。 |
| 12 | [Data dashboard design · 数据仪表盘](styles/data-dashboard/STYLE.md) | Current values, baselines and trends are arranged for quick scanning and comparison. · 将当前值、基准与趋势并列组织，便于快速浏览和比较。 |

</details>

<details>
<summary>Pixel constraints and procedural graphics · 像素约束与程序图形 (10)</summary>

| # | Style card · 风格卡 | Style traits · 风格特点 |
| ---: | --- | --- |
| 1 | [Pixel art · 像素画](styles/pixel-art/STYLE.md) | Deliberate color clusters on a fixed pixel grid build the silhouette and details. · 在固定像素网格上用成组色块构成轮廓和细节。 |
| 2 | [1-bit dithering · 1-bit 抖动](styles/one-bit-dither/STYLE.md) | Two pixel values produce intermediate tones through patterned changes in density. · 只用两种像素值，通过不同疏密的图案表现中间调。 |
| 3 | [ASCII art · ASCII 字符画](styles/ascii-art/STYLE.md) | Monospaced characters create shading and direction through their shapes and ink density. · 等宽字符凭借字形和墨量差异表现明暗与方向。 |
| 4 | [Particle systems and flocking graphics · 粒子系统与群集图形](styles/particle-flocking/STYLE.md) | Many small particles align, gather and split into larger moving forms. · 许多小粒子对齐、聚拢或分流，形成更大的运动轮廓。 |
| 5 | [Generative flow-field art · 流场生成艺术](styles/flow-field/STYLE.md) | Curved lines follow a direction field, forming coherent streams, eddies and gaps. · 曲线沿方向场行进，形成连续的流线、涡旋和间隙。 |
| 6 | [Fractal graphics · 分形图形](styles/fractal-art/STYLE.md) | Forms generated by the same rule recur at different scales. · 用同一条生成规则，让相关形状在不同尺度反复出现。 |
| 7 | [Impossible geometry · 不可能几何](styles/impossible-geometry/STYLE.md) | Locally plausible joins create a structure that cannot exist as a whole. · 各处接合看起来合理，连成整体后却构成无法存在的空间。 |
| 8 | [Procedural tessellation · 程序化镶嵌](styles/voronoi/STYLE.md) | Matched outlines, substitution tiles or Voronoi cells cover the plane without gaps. · 通过轮廓相吻的图块、替换式拼砖或 Voronoi 单元铺满平面。 |
| 9 | [Reaction–diffusion patterns · 反应扩散纹样](styles/reaction-diffusion/STYLE.md) | Coupled diffusion processes generate spots, branching bands or maze-like patterns. · 耦合的扩散过程生成斑点、分叉条带或迷宫状纹样。 |
| 10 | [String art · 绕线画](styles/string-art/STYLE.md) | Straight threads between pins build curved envelopes and shaded areas through overlap. · 钉点间的直线绕线相互叠加，形成曲线包络和明暗层次。 |

</details>

[All style cards · 全部画风](references/style-library.md)

## Tools and techniques · 工具与技法

**61 tools and techniques.** Your agent can combine tools to suit the artwork and the files you need.  
**61 项工具与技法。** Agent 可以按画面需求和交付格式搭配使用。

<details>
<summary>Scene construction, cameras and lighting · 建模、机位与光照 (8)</summary>

| Tool · 工具 | What it does · 用途 |
| --- | --- |
| [Three.js](catalog/references/threejs.md) | Build browser-based 3D scenes in JavaScript and compare camera angles. · 用 JavaScript 搭建浏览器 3D 场景并比较机位。 |
| [Babylon.js](catalog/references/babylonjs.md) | Build interactive 3D scenes with physically based materials and export supported assets as GLB. · 搭建使用物理材质的交互式 3D 场景，将支持的素材导出为 GLB。 |
| [Blender Python](catalog/references/blender.md) | Script geometry, cameras, materials and lights for offline rendering. · 用 Python 设置几何体、相机、材质和灯光，离线渲染。 |
| [Mitsuba](catalog/references/mitsuba.md) | Render light transport through glass and scattering media. · 渲染光线在玻璃和散射介质中的传播。 |
| [POV-Ray](catalog/references/pov-ray.md) | Ray-trace scenes defined by analytic geometry and Boolean solids. · 用光线追踪渲染由解析几何和布尔实体构成的场景。 |
| [OpenSCAD](catalog/references/openscad.md) | Define dimensioned solids in code and export geometry for sections or projections. · 用代码定义尺寸明确的实体，导出剖切或投影所需的几何。 |
| [FreeCAD](catalog/references/freecad.md) | Build parametric parts and assemblies from dimensioned sketches. · 用带尺寸的草图建立参数化零件和装配体。 |
| [Zdog](catalog/references/zdog.md) | Build rounded pseudo-3D shapes from thick paths and rotating groups. · 用粗路径和可旋转的组构造圆润的伪 3D 图形。 |

</details>

<details>
<summary>Marks, textures and procedural graphics · 笔触、纹理与程序图形 (15)</summary>

| Tool · 工具 | What it does · 用途 |
| --- | --- |
| [p5.js](catalog/references/p5js.md) | Generate patterns and animations from JavaScript sketches. · 用 JavaScript 生成图案和动画。 |
| [p5.brush](catalog/references/p5-brush.md) | Draw watercolor washes, hatching and pencil-like marks with WebGL2 brushes. · 用 WebGL2 笔刷绘制水彩晕染、排线和铅笔笔触。 |
| [Rough.js](catalog/references/roughjs.md) | Give shapes sketchy outlines and hatching. · 为图形生成手绘轮廓和排线。 |
| [Canvas 2D](catalog/references/canvas2d.md) | Draw strokes and pixel art directly on a browser canvas. · 在浏览器画布上直接绘制笔触和像素画。 |
| [canvas-sketch](catalog/references/canvas-sketch.md) | Control print dimensions, random seeds and frame timing for JavaScript sketches. · 管理 JavaScript 绘图的印刷尺寸、随机种子和帧时间。 |
| [Pillow](catalog/references/pillow.md) | Draw pixel clusters, paint masks and build raster artwork in Python. · 用 Python 绘制像素簇和遮罩，生成位图作品。 |
| [NumPy](catalog/references/numpy.md) | Compute paper grain, pigment fields and masks as arrays. · 用数组计算纸张颗粒、颜料分布和遮罩。 |
| [Processing](catalog/references/processing.md) | Generate stills or frame sequences in Java mode. · 用 Java 模式生成静帧或帧序列。 |
| [openFrameworks](catalog/references/openframeworks.md) | Draw polylines, meshes and GPU graphics in C++. · 用 C++ 绘制折线、网格和 GPU 图形。 |
| [Cinder](catalog/references/cinder.md) | Build C++ graphics with reusable OpenGL geometry and shaders. · 用可复用的 OpenGL 几何和着色器实现 C++ 绘图。 |
| [nannou](catalog/references/nannou.md) | Turn simulation states into geometry and capture frames in Rust. · 用 Rust 将模拟状态转成几何图形并捕获画面。 |
| [GLSL/WebGL](catalog/references/glsl-webgl.md) | Generate textures, distance fields and materials with vertex and fragment shaders. · 用顶点和片元着色器生成纹理、距离场和材质。 |
| [WGSL/WebGPU](catalog/references/wgsl-webgpu.md) | Run GPU field calculations and generate graphics in multiple passes. · 在 GPU 上计算场数据，并通过多趟渲染生成图形。 |
| [regl](catalog/references/regl.md) | Use reusable JavaScript draw commands for repeated WebGL drawing and texture updates. · 用可复用的 JavaScript 绘制命令执行 WebGL 重复绘图和纹理更新。 |
| [SkSL](catalog/references/sksl.md) | Add custom material and pixel effects inside Skia. · 在 Skia 中实现自定义材质和像素效果。 |

</details>

<details>
<summary>Paths, layers and editable artwork · 路径、图层与可编辑图稿 (14)</summary>

| Tool · 工具 | What it does · 用途 |
| --- | --- |
| [SVG](catalog/references/svg.md) | Keep vector paths, groups and live text editable. · 保留可编辑的矢量路径、分组和文字。 |
| [SVG.js](catalog/references/svgjs.md) | Create and adjust individual SVG elements in JavaScript. · 用 JavaScript 逐个创建和调整 SVG 元素。 |
| [svgwrite](catalog/references/svgwrite.md) | Write SVG paths, reusable symbols and text from Python data. · 从 Python 数据生成 SVG 路径、可复用符号和文字。 |
| [drawsvg](catalog/references/drawsvg.md) | Build vector curves, clipping regions and reusable definitions in Python. · 用 Python 构造矢量曲线、裁切区域和可复用定义。 |
| [Paper.js](catalog/references/paperjs.md) | Edit Bézier handles and combine shapes with Boolean path operations. · 编辑贝塞尔手柄，通过路径布尔运算组合形状。 |
| [Fabric.js](catalog/references/fabricjs.md) | Create draggable canvas objects and save the editable scene as JSON. · 创建可拖动的画布对象，将可编辑场景存为 JSON。 |
| [Konva](catalog/references/konva.md) | Organize shapes into canvas layers and add selection and resize handles. · 将图形组织成画布图层，添加选取和缩放手柄。 |
| [Two.js](catalog/references/twojs.md) | Manage 2D shapes and groups in one scene tree for SVG, Canvas or WebGL. · 用同一套 2D 场景树管理图形和分组，可用 SVG、Canvas 或 WebGL 渲染。 |
| [PixiJS](catalog/references/pixijs.md) | Organize 2D sprites into containers and reuse textures from atlases. · 将 2D 精灵组织到容器中，从纹理图集复用素材。 |
| [Luxor.jl](catalog/references/luxor.md) | Construct precise 2D paths and transforms in Julia. · 用 Julia 构造精确的二维路径和坐标变换。 |
| [Illustrator](catalog/references/illustrator.md) | Create editable paths, text frames and artboards in native AI files. · 在 AI 源文件中保留可编辑的路径、文本框和画板。 |
| [Inkscape](catalog/references/inkscape.md) | Refine SVG curves, individual objects and text. · 编辑 SVG 曲线、独立对象和文字。 |
| [Aseprite](catalog/references/aseprite.md) | Edit sprite artwork with a fixed palette, layers and individual animation frames. · 用固定色板、图层和独立帧编辑像素精灵。 |
| [Krita](catalog/references/krita.md) | Keep digital paintings editable as layered raster documents. · 将数字绘画保留为可编辑的分层位图文档。 |

</details>

<details>
<summary>Typography, charts and diagrams · 排版、图表与图解 (19)</summary>

| Tool · 工具 | What it does · 用途 |
| --- | --- |
| [HTML/CSS](catalog/references/html-css.md) | Lay out posters and pages with live text and layered image assets. · 用可编辑的文字和图像素材排版海报与页面。 |
| [Typst](catalog/references/typst.md) | Typeset equations, figures and captions across multiple pages. · 编排跨页的公式、插图和图注。 |
| [TikZ/PGF](catalog/references/tikz.md) | Draw anchored vector diagrams inside TeX documents. · 在 TeX 文档中用节点和锚点绘制矢量图。 |
| [Asymptote](catalog/references/asymptote.md) | Draw mathematical curves, geometric diagrams and formula labels from exact coordinates. · 用精确坐标绘制数学曲线、几何图和公式标注。 |
| [Matplotlib](catalog/references/matplotlib.md) | Create static scientific figures with controlled axes and annotations in Python. · 用 Python 绘制可精确控制坐标轴和标注的科研图。 |
| [Seaborn](catalog/references/seaborn.md) | Show distributions and compare groups with statistical plots and facets. · 用统计图和分面展示分布、比较不同组。 |
| [R](catalog/references/r.md) | Compute statistics and draw figures with base R graphics. · 用 R 进行统计计算并通过基础绘图功能出图。 |
| [ggplot2](catalog/references/ggplot2.md) | Compose R charts with layered marks, scales and facets. · 在 R 中用图层、标度和分面构建图表。 |
| [Gnuplot](catalog/references/gnuplot.md) | Plot functions and measurements with scripted axes and ranges. · 用脚本设定坐标轴和范围，绘制函数与测量数据。 |
| [D3](catalog/references/d3.md) | Bind data to marks for custom browser graphics and annotations. · 将数据绑定到图形元素，定制浏览器图表和标注。 |
| [ECharts](catalog/references/echarts.md) | Build browser charts and dashboards with coordinated legends and timelines. · 搭建带联动图例和时间轴的浏览器图表与仪表盘。 |
| [Plotly](catalog/references/plotly.md) | Create interactive plots with zoom, hover values and multiple panels. · 制作支持缩放、悬停读数和多面板的交互图表。 |
| [Bokeh](catalog/references/bokeh.md) | Link selections across browser charts that share a data source. · 让共享数据源的浏览器图表联动选中项。 |
| [Observable Plot](catalog/references/observable-plot.md) | Compose explanatory charts from marks, facets and annotation layers. · 用图形元素、分面和标注层制作解释型图表。 |
| [Vega](catalog/references/vega.md) | Specify chart data flow, marks, scales and interactions. · 声明图表的数据流、图形元素、标度和交互。 |
| [Vega-Lite](catalog/references/vega-lite.md) | Describe chart layers, comparisons and facets with a concise specification. · 用简洁的声明描述图表叠层、指标比较和分面。 |
| [Mermaid](catalog/references/mermaid.md) | Describe flows, sequences and state transitions in text. · 用文本描述流程、时序和状态转换。 |
| [Graphviz](catalog/references/graphviz.md) | Automatically lay out graphs from nodes, edges and constraints. · 根据节点、连接和约束自动排布关系图。 |
| [D2](catalog/references/d2.md) | Describe architecture diagrams with named containers and connections. · 用命名容器和连接关系描述架构图。 |

</details>

<details>
<summary>Compositing, rasterization and export · 合成、栅格化与导出 (5)</summary>

| Tool · 工具 | What it does · 用途 |
| --- | --- |
| [resvg](catalog/references/resvg.md) | Render authored SVG to PNG at the target dimensions. · 把 SVG 渲染为指定尺寸的 PNG。 |
| [ImageMagick](catalog/references/imagemagick.md) | Crop, join and process raster images and alpha channels from the command line. · 通过命令行裁切、拼接位图并处理透明通道。 |
| [Cairo](catalog/references/cairo.md) | Reuse paths, clips and compositing commands across PNG, SVG and PDF. · 复用路径、裁切和合成指令，输出 PNG、SVG 或 PDF。 |
| [Skia](catalog/references/skia.md) | Composite paths and image layers with filters, or record commands for replay. · 通过滤镜合成路径和图像图层，也可记录绘制指令以供回放。 |
| [GIMP](catalog/references/gimp.md) | Composite selected regions with editable raster layers and masks. · 使用可编辑的位图图层和遮罩合成选定区域。 |

</details>

[Tool and technique selection · 工具与技法选用](references/tool-selection.md)

## Typography · 字体

**31 font resources, 25 families, eight languages.** The catalog lists language coverage, text roles, style tags and suggested pairings.  
**31 个字体资源、25 个字体家族，覆盖 8 种语言。** 每款字体都登记语言、用途、风格标签和搭配建议。

<p align="center">
  <a href="assets/font-specimens.png"><img src="assets/font-specimens.png" width="1120" alt="Three typefaces for each of eight languages: Simplified Chinese, Japanese, Korean, Arabic, English, French, Spanish and Russian · 八种语言各三款字体样张：简体中文、日语、韩语、阿拉伯语、英语、法语、西班牙语和俄语"></a>
</p>

[Font guide · 选字指南](fonts/README.md)

## Resources · 资源

| Path · 目录 | Contents · 内容 |
| --- | --- |
| [Documentation · 文档索引](docs/README.md) | Installation, Showcase walkthroughs, workbench guide and technical contracts · 安装、作品复跑、工作台使用指南和技术契约 |
| [Skill entry · Skill 入口](SKILL.md) | Drawing workflow and method references · 绘制流程和方法参考 |
| [Drawing workflow · 绘制流程](references/workflow.md) | From brief and composition studies to independent review and final revision · 从理解题目、设计草稿到独立评审和正稿修订 |
| [Showcase index · 作品索引](examples/README.md) | 2K images, prompts, editable source and rerun instructions · 2K 展示图、题目、可编辑源码和复跑说明 |
| [Execution examples · 运行示例](docs/execution-examples.md) | Commands to rerun Showcase artwork and open a finished image in the workbench · 从源码复跑作品并在工作台打开成图的命令 |
| [Workbench guide · 工作台使用指南](docs/workbench-guide.md) | Layer and parameter editing, notes, version comparison and export · 图层和参数编辑、批注、版本对比与导出 |
| [Style library · 风格库](references/style-library.md) | Style cards and technique notes · 风格卡及对应技法 |
| [Tool reference · 工具参考](catalog/references/) | Drawing tools and technology guides · 绘图工具和实现说明 |
| [Font guide · 字体指南](fonts/README.md) | Font catalog and workbench fonts · 字体目录和工作台字体 |
| [Runtime commands · 运行命令](runtime/README.md) | Local runner, dependency setup and export tools · 本地运行、依赖准备和导出工具 |

[Apache License 2.0](LICENSE) · [Third-party notices · 第三方资源说明](THIRD_PARTY_NOTICES.md)
