<h1 align="center">🖼️ Code2Image Master</h1>

<p align="center">
  <strong>A powerful toolkit packaged as a Skill that lets coding agents turn your ideas into editable artwork.</strong>
</p>

<p align="center">
  <a href="#highlights">Highlights</a> ·
  <a href="#community">Community</a> ·
  <a href="#install">Install</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#workbench">Workbench</a> ·
  <a href="#gallery">Gallery</a> ·
  <a href="#styles">Styles</a> ·
  <a href="#tools-and-techniques">Tools and techniques</a> ·
  <a href="#typography">Typography</a> ·
  <a href="docs/README.md">Docs</a>
</p>

<p align="center">
  <kbd><strong>English</strong></kbd>
  <a href="docs/readme/README.zh-CN.md"><kbd>简体中文</kbd></a>
  <a href="docs/readme/README.zh-Hant.md"><kbd>繁體中文</kbd></a>
  <a href="docs/readme/README.ja.md"><kbd>日本語</kbd></a>
  <a href="docs/readme/README.ko.md"><kbd>한국어</kbd></a>
  <a href="docs/readme/README.fr.md"><kbd>Français</kbd></a>
  <a href="docs/readme/README.es.md"><kbd>Español</kbd></a>
  <a href="docs/readme/README.ru.md"><kbd>Русский</kbd></a>
  <a href="docs/readme/README.ar.md"><kbd>العربية</kbd></a>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## Highlights

- **Supports 101 styles, 61 tools and techniques, and 31 fonts across 8 languages.** Fine art, graphic design, scientific visualization, and 3D scenes in one toolkit.
- **Draft first. Refine the final in rounds.** Independent reviewing agents pinpoint issues in the rendered artwork, and the drawing agent revises, rerenders, and resubmits.
- **Shape the picture with computation.** Test camera angles in 3D, solve poses with inverse kinematics, and calculate occlusion, lighting, support, deformation, refraction, and liquid shape.
- **Edit the artwork in your browser.** Edit text, move layers, tune parameters, and pin notes right on the canvas.



## Community

Made with Code2Image Master by the community:

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="A photograph of cosmos and daisies spilling over a white wall, redrawn below in oil pastel with the hand-lettered line Bloom where you are planted"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">Easya's introduction on X</a>: photographs redrawn as oil-pastel postcards, each hand-lettered with a line of its own and sealed with a red stamp. The post has <b>45K+</b> views and <b>1K+</b> likes.
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="assets/community/sharedinventions-style-gallery.jpg" width="135" alt="The Code2Image style gallery page, showing a grid of sample images for the Marks, lines and grain styles"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">Code2Image style gallery</a>: Shared Inventions lays the whole style library out on one page, with a sample image for each of the 101 styles linking to the style card it was drawn from.
</td>
</tr>
</table>

Drawn something with it? Open a pull request and add it here!

## Install

### Install with Agents

Paste this into Codex or Claude Code. Once it verifies the installation, go straight to [Quick start](#quick-start).

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>Install with NPX Skills</strong></summary>

The preferred way to install Code2Image Master yourself. You’ll need Node.js 22 or later and npm.

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

The Skill lands in `.agents/skills/code2image-master`. Install its runtime dependencies from there.

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>Manual install</strong></summary>

Run these commands to download the repository and install its dependencies. You’ll need Git, Node.js 22 or later, and npm.

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

From the repository root, register the Skill with the command for your host.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

Check the installation by looking up the graphite style.

```sh
node scripts/c2i.mjs styles show graphite
```

[Setup guide](docs/installation.md)

</details>

## Quick start

### Create an image

Give your coding agent its first scene to paint by pasting the prompt below.

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### Rerun a showcase

Each Showcase includes the source and its own rerun instructions. To rerun [Borrowed Hands](examples/borrowed-hands/README.md), run these commands from the repository root.

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[All Showcase cases](examples/README.md)

## Workbench

Ask your agent to open a finished artwork in the workbench. In the browser, select editable text in Layers, leave point or rectangle notes, and adjust registered drawing parameters. Click Update to regenerate the preview. You can compare completed versions and export the latest one as a PNG or a source bundle.

<p align="center">
  <a href="assets/workbench-scientific-results.png"><img src="assets/workbench-scientific-results.png" width="1120" alt="English Code2Image Master workbench with the headline of a scientific results figure selected and its text properties open in Layers"></a>
</p>

[Open a Showcase example](docs/execution-examples.md#how-much-evidence-fits--%E5%A4%9A%E5%B0%91%E8%AF%81%E6%8D%AE%E6%89%8D%E5%A4%9F) · [Workbench guide](docs/workbench-guide.md)

## Gallery

**101 original artworks across ten style families.** Click any image for the 2K JPEG or its title for the original brief, editable source and rerun commands.

[Showcase index](examples/README.md) · [Style library](references/style-library.md)

### Marks, lines and grain

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/borrowed-hands/showcase.jpg"><img src="assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="Two museum restorers passing a bone beneath a suspended whale skeleton"></a><br><sub><b>Graphite sketch</b><br><a href="examples/borrowed-hands/README.md">Borrowed Hands</a></sub></td>
    <td align="center" colspan="2"><a href="examples/after-the-curtain/showcase.jpg"><img src="assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="A stagehand picking up a flower in an empty theatre"></a><br><sub><b>Charcoal</b><br><a href="examples/after-the-curtain/README.md">When the Curtain Fell Quiet</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/a-blue-the-sea-sent/showcase.jpg"><img src="assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="Cobalt sea glass between two tide-pool rocks"></a><br><sub><b>Colored pencil</b><br><a href="examples/a-blue-the-sea-sent/README.md">A Blue the Sea Sent</a></sub></td>
    <td align="center"><a href="examples/spring-beneath-the-bridge/showcase.jpg"><img src="assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="Swallows beneath a riveted railway bridge"></a><br><sub><b>Pen drawing</b><br><a href="examples/spring-beneath-the-bridge/README.md">Spring Beneath the Bridge</a></sub></td>
    <td align="center"><a href="examples/the-wind-through-the-coats/showcase.jpg"><img src="assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="Two road workers passing an orange jacket in the wind"></a><br><sub><b>Marker</b><br><a href="examples/the-wind-through-the-coats/README.md">The Wind Through the Coats</a></sub></td>
    <td align="center"><a href="examples/night-beneath-the-surface/showcase.jpg"><img src="assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="A moth lifting away from a lichen-covered stone"></a><br><sub><b>Stippling</b><br><a href="examples/night-beneath-the-surface/README.md">Night Beneath the Surface</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="An empty greenhouse seen from the doorway. Snow lies across the pitched roof around a missing pane at upper left. A diagonal of pale gold crosses three terracotta pots and two green seedlings on a workbench, with blue-gray drifts beyond the glazing."></a><br><sub><b>Crayon</b><br><a href="examples/the-greenhouse-after-the-snow/README.md">The Greenhouse After the Snow</a></sub></td>
    <td align="center"><a href="examples/a-constellation-in-cold-storage/showcase.jpg"><img src="assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="A flashlight illuminating white tuberoses in a dark cold room"></a><br><sub><b>Chalk drawing</b><br><a href="examples/a-constellation-in-cold-storage/README.md">A Constellation in Cold Storage</a></sub></td>
    <td align="center"><a href="examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="A cutaway nautilus shell propped against a scroll with dried seaweed spilling onto the paper"></a><br><sub><b>Silverpoint</b><br><a href="examples/tides-in-a-trace-of-salt/README.md">Tides in a Trace of Salt</a></sub></td>
    <td align="center"><a href="examples/a-belated-embrace/showcase.jpg"><img src="assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="Two people embracing by a suitcase and station gates in a single continuous line"></a><br><sub><b>Continuous line</b><br><a href="examples/a-belated-embrace/README.md">A Belated Embrace</a></sub></td>
  </tr>
</table>

### Pigment, layers and modeling

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="A white egret lifting off from flooded rice terraces in morning mist"></a><br><sub><b>Watercolor</b><br><a href="examples/the-rice-fields-hold-the-sky/README.md">The Rice Fields Hold the Sky</a></sub></td>
    <td align="center" colspan="2"><a href="examples/before-the-whiteout/showcase.jpg"><img src="assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="On the right, dark spruces stand on a slender rocky island and reflect in still gray water. A faint ridge shows through the slanting snow on the left, above a narrow strip of pale blue light."></a><br><sub><b>Gouache</b><br><a href="examples/before-the-whiteout/README.md">Before the Whiteout</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-pool-in-winter/showcase.jpg"><img src="assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="Two caretakers gather a red lane divider in an empty swimming pool"></a><br><sub><b>Acrylic painting</b><br><a href="examples/the-pool-in-winter/README.md">The Pool in Winter</a></sub></td>
    <td align="center"><a href="examples/a-bell-full-of-rain/showcase.jpg"><img src="assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="A weathered bronze bell holding rainwater in a timber cradle at dawn"></a><br><sub><b>Oil painting / impasto</b><br><a href="examples/a-bell-full-of-rain/README.md">A Bell Full of Rain</a></sub></td>
    <td align="center"><a href="examples/the-windfall/showcase.jpg"><img src="assets/showcase-thumbs/the-windfall.jpg" width="176" alt="Blood oranges rolling out of a split crate onto a cobbled slope"></a><br><sub><b>Oil pastel</b><br><a href="examples/the-windfall/README.md">The Windfall</a></sub></td>
    <td align="center"><a href="examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="A fox pausing where dune grass meets the last warm sand at dusk"></a><br><sub><b>Soft pastel</b><br><a href="examples/where-the-dunes-keep-the-day/README.md">Where the Dunes Keep the Day</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-shadow-of-the-stair/showcase.jpg"><img src="assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="A caretaker sweeps wet blossoms below a stone stair and its shadow"></a><br><sub><b>Pen and wash</b><br><a href="examples/the-shadow-of-the-stair/README.md">The Shadow of the Stair</a></sub></td>
    <td align="center"><a href="examples/the-falcons-hood/showcase.jpg"><img src="assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="An apprentice mends a leather hood while a falcon watches from a perch"></a><br><sub><b>Egg tempera</b><br><a href="examples/the-falcons-hood/README.md">The Falcon’s Hood</a></sub></td>
    <td align="center"><a href="examples/the-orchard-on-the-stair/showcase.jpg"><img src="assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="A worker in terracotta steadies a fruiting branch with one hand and lowers a quince with the other. A blue-clad worker seated below receives it above a wicker basket. Orchard rows and villages cross the distant hills."></a><br><sub><b>Fresco</b><br><a href="examples/the-orchard-on-the-stair/README.md">The Orchard on the Stair</a></sub></td>
    <td align="center"><a href="examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="A glossy carousel horse beneath a row of lights fading into darkness"></a><br><sub><b>Airbrush illustration</b><br><a href="examples/the-last-turn-of-the-carousel/README.md">The Last Turn of the Carousel</a></sub></td>
  </tr>
</table>

### Separations, plates and impressions

<table>
  <tr>
    <td align="center"><a href="examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="Three track cyclists on a banked indoor bend printed in monochrome halftone"></a><br><sub><b>Halftone printing</b><br><a href="examples/the-velodrome-holds-its-breath/README.md">The Velodrome Holds Its Breath</a></sub></td>
    <td align="center"><a href="examples/the-winter-conservatory/showcase.jpg"><img src="assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="A palm reaches across the aisle of a winter iron-and-glass conservatory"></a><br><sub><b>Etching</b><br><a href="examples/the-winter-conservatory/README.md">The Winter Conservatory</a></sub></td>
    <td align="center"><a href="examples/the-garden-in-negative/showcase.jpg"><img src="assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="A broken ginkgo branch with layered translucent leaves in blue and paper white"></a><br><sub><b>Cyanotype</b><br><a href="examples/the-garden-in-negative/README.md">The Garden in Negative</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-sail-comes-down/showcase.jpg"><img src="assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="Two crew members lower a wind-filled sail on a moored fishing boat"></a><br><sub><b>Woodcut</b><br><a href="examples/the-sail-comes-down/README.md">The Sail Comes Down</a></sub></td>
    <td align="center"><a href="examples/night-garden/showcase.jpg"><img src="assets/showcase-thumbs/night-garden.jpg" width="240" alt="Night Garden poster in indigo and vermilion, with a moth feeding at a bloom"></a><br><sub><b>Riso</b><br><a href="examples/night-garden/README.md">Night Garden</a></sub></td>
    <td align="center"><a href="examples/the-umbrella-crossing/showcase.jpg"><img src="assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="Red and yellow umbrellas among pedestrians on a rain-soaked crossing"></a><br><sub><b>Screen printing</b><br><a href="examples/the-umbrella-crossing/README.md">The Umbrella Crossing</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-field-before-snow/showcase.jpg"><img src="assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="Three horses turn toward a dry-stone wall opening before snow"></a><br><sub><b>Lithography</b><br><a href="examples/the-field-before-snow/README.md">The Field Before Snow</a></sub></td>
    <td align="center"><a href="examples/the-watchmakers-midnight/showcase.jpg"><img src="assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="An open pocket watch, a loose gear and black cloth in subdued light"></a><br><sub><b>Copperplate mezzotint</b><br><a href="examples/the-watchmakers-midnight/README.md">The Watchmaker’s Midnight</a></sub></td>
    <td align="center"><a href="examples/the-tide-erases-the-path/showcase.jpg"><img src="assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="A trail of footprints fading under the leading edge of an incoming tide"></a><br><sub><b>Monotype</b><br><a href="examples/the-tide-erases-the-path/README.md">The Tide Erases the Path</a></sub></td>
  </tr>
</table>

### Folds, assemblage and craft surfaces

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-hares-between-the-rows/showcase.jpg"><img src="assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="Two dark paper-cut hares, one crouching and one leaping between pale winter furrows"></a><br><sub><b>Paper cutting</b><br><a href="examples/the-hares-between-the-rows/README.md">The Hares Between the Rows</a></sub></td>
    <td align="center" colspan="2"><a href="examples/the-lost-mitten/showcase.jpg"><img src="assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="A child reaches for a bright mitten in a rain-soaked laundromat"></a><br><sub><b>Paper collage</b><br><a href="examples/the-lost-mitten/README.md">The Lost Mitten</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-gorge-opens/showcase.jpg"><img src="assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="A red paper footbridge across a river between folded paper banks"></a><br><sub><b>Paper sculpture</b><br><a href="examples/the-gorge-opens/README.md">The Gorge Opens</a></sub></td>
    <td align="center"><a href="examples/the-kingfishers-wake/showcase.jpg"><img src="assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="A stitched blue-and-orange kingfisher rises from ripples with a silver fish in its beak"></a><br><sub><b>Embroidery</b><br><a href="examples/the-kingfishers-wake/README.md">The Kingfisher’s Wake</a></sub></td>
    <td align="center"><a href="examples/where-the-current-splits/showcase.jpg"><img src="assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="Edge-to-edge mosaic of two curved, fork-tailed fish parting around a gray and plum-colored stone, surrounded by long green and blue tile courses."></a><br><sub><b>Mosaic</b><br><a href="examples/where-the-current-splits/README.md">Where the Current Splits</a></sub></td>
    <td align="center"><a href="examples/a-window-for-returning/showcase.jpg"><img src="assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="A backlit stained-glass seascape fills the frame. A red-hulled sailboat left of center heads right between sweeping teal waves toward a small lighthouse encircled by amber and violet panes."></a><br><sub><b>Stained glass</b><br><a href="examples/a-window-for-returning/README.md">A Window for Returning</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-flock-through-the-pass/showcase.jpg"><img src="assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="A hanging tapestry of sheep spreading out from a gap between cypresses"></a><br><sub><b>Weft-faced tapestry</b><br><a href="examples/the-flock-through-the-pass/README.md">The Flock Through the Pass</a></sub></td>
    <td align="center"><a href="examples/the-first-blossom/showcase.jpg"><img src="assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="Full-bleed celadon relief. A thick ridged branch enters from the lower left and ends at a broken tip. A thinner shoot curves beneath the break, past small buds, to a pale five-petalled flower at the upper right."></a><br><sub><b>Glazed ceramic relief</b><br><a href="examples/the-first-blossom/README.md">The First Blossom</a></sub></td>
    <td align="center"><a href="examples/the-house-above-the-ravine/showcase.jpg"><img src="assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="A small house and a cluster of firs occupy the upper left of a wood-marquetry landscape. Light treads descend to a lip above a dark cliff. Angled strips of reddish and pale wood form the opposite slopes and distant ridges."></a><br><sub><b>Wood marquetry</b><br><a href="examples/the-house-above-the-ravine/README.md">The House Above the Ravine</a></sub></td>
    <td align="center"><a href="examples/magnolia-at-midnight/showcase.jpg"><img src="assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="On a black field, a branch curves in from the lower left past a small bloom to a large fan of pearly magnolia petals. A gold-toned flower center and three progressively smaller loose petals lead to the right."></a><br><sub><b>Mother-of-pearl inlay in lacquer</b><br><a href="examples/magnolia-at-midnight/README.md">Magnolia at Midnight</a></sub></td>
  </tr>
</table>

### Regional visual traditions

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-clouds-leave-a-passage/showcase.jpg"><img src="assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="An ink landscape with a lone walker on a narrow bridge between mist-filled mountains"></a><br><sub><b>Chinese ink painting</b><br><a href="examples/the-clouds-leave-a-passage/README.md">The Clouds Leave a Passage</a></sub></td>
    <td align="center" colspan="2"><a href="examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="A red dragonfly above a clear bead on the folded edge of a blue-green lotus leaf"></a><br><sub><b>Gongbi heavy-color painting</b><br><a href="examples/the-lotus-leaf-lets-go/README.md">The Lotus Leaf Lets Go</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/before-the-deer-crosses/showcase.jpg"><img src="assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="A pale, spotted deer stands in profile on a narrow ochre bank at left. Its bent foreleg hangs above the rising green current. Small pointed rock formations interrupt the worn red field."></a><br><sub><b>Dunhuang mural painting</b><br><a href="examples/before-the-deer-crosses/README.md">Before the Deer Crosses</a></sub></td>
    <td align="center"><a href="examples/the-first-ripe-berry/showcase.jpg"><img src="assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="Flat Ukrainian Petrykivka painting on warm ivory. A blue-green bird perches on a branch climbing from lower left to upper right, its long tapered tail below pink blossoms. Its beak stops just short of a red berry hanging from a curved stem."></a><br><sub><b>Petrykivka decorative painting</b><br><a href="examples/the-first-ripe-berry/README.md">The First Ripe Berry</a></sub></td>
    <td align="center"><a href="examples/the-vase-holds-the-spring/showcase.jpg"><img src="assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="A painted folding screen with pink, vermilion, pale blue and ochre peonies gathered in a blue-and-white porcelain vase. Two small birds face one another above a blue-green rock and detached petals cross the upper panels."></a><br><sub><b>Korean minhwa</b><br><a href="examples/the-vase-holds-the-spring/README.md">The Vase Holds the Spring</a></sub></td>
    <td align="center"><a href="examples/the-falcon-crosses-the-court/showcase.jpg"><img src="assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="A Persian miniature of a falcon crossing above a tilted pool between a keeper and a gallery"></a><br><sub><b>Persian miniature</b><br><a href="examples/the-falcon-crosses-the-court/README.md">The Falcon Crosses the Court</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-river-remembers-the-rain/showcase.jpg"><img src="assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="A large patterned Gond fish turning toward a brown current with a school of smaller fish"></a><br><sub><b>Indian Gond painting</b><br><a href="examples/the-river-remembers-the-rain/README.md">The River Remembers the Rain</a></sub></td>
    <td align="center"><a href="examples/when-the-balsas-bends/showcase.jpg"><img src="assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="A blue-green river enters at lower left, loops around tawny terraces and rocks, and recedes between russet and olive hills. Small branching trees and reeds line the banks on fibrous ochre paper."></a><br><sub><b>Mexican amate bark paper painting</b><br><a href="examples/when-the-balsas-bends/README.md">When the Balsas Bends</a></sub></td>
    <td align="center"><a href="examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="Two facing vellum leaves with red and blue ivy borders. A starry town stands beneath a Latin rubric on the left. On the right, a hare braces its paws on a bending stem and pulls a tilted gold O away from an O-shaped bare patch in a blue initial panel."></a><br><sub><b>Western medieval manuscript illumination</b><br><a href="examples/the-hare-that-stole-the-moon/README.md">The Hare That Stole the Moon</a></sub></td>
    <td align="center"><a href="examples/the-garden-of-green-tara/showcase.jpg"><img src="assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="A Tibetan thangka-style painting of Green Tara above a lotus pond and mountain garden"></a><br><sub><b>Tibetan thangka</b><br><a href="examples/the-garden-of-green-tara/README.md">The Garden of Green Tara</a></sub></td>
  </tr>
</table>

### Graphic composition and layout

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/after-the-factory/showcase.jpg"><img src="assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="A red and black brutalist factory poster with large letterforms and an abruptly cut waveform"></a><br><sub><b>Brutalist poster</b><br><a href="examples/after-the-factory/README.md">After the Factory</a></sub></td>
    <td align="center" colspan="2"><a href="examples/at-the-edge-of-the-sky/showcase.jpg"><img src="assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="Art Deco planetarium poster with a stepped facade beneath a fan-shaped celestial chart"></a><br><sub><b>Art Deco</b><br><a href="examples/at-the-edge-of-the-sky/README.md">At the Edge of the Sky</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/sound-in-space/showcase.jpg"><img src="assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="Bauhaus acoustics poster with red outgoing waves and smaller black reflections"></a><br><sub><b>Bauhaus</b><br><a href="examples/sound-in-space/README.md">Sound in Space</a></sub></td>
    <td align="center"><a href="examples/read-the-city/showcase.jpg"><img src="assets/showcase-thumbs/read-the-city.jpg" width="176" alt="A Swiss typography poster with a large black headline and four red route bands"></a><br><sub><b>Swiss typography</b><br><a href="examples/read-the-city/README.md">Read the City</a></sub></td>
    <td align="center"><a href="examples/the-open-interval/showcase.jpg"><img src="assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="A De Stijl composition of red, blue, yellow, white and black with a widening white interval"></a><br><sub><b>De Stijl</b><br><a href="examples/the-open-interval/README.md">The Open Interval</a></sub></td>
    <td align="center"><a href="examples/side-b/showcase.jpg"><img src="assets/showcase-thumbs/side-b.jpg" width="176" alt="Memphis poster with a turning record, violet ground, B-side label, and coral zigzag"></a><br><sub><b>Memphis design</b><br><a href="examples/side-b/README.md">Side B</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-night-orchard/showcase.jpg"><img src="assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="Art Nouveau botanical poster with sweeping cactus branches and a luminous flower beside ivory lettering"></a><br><sub><b>Art Nouveau</b><br><a href="examples/the-night-orchard/README.md">The Night Orchard</a></sub></td>
    <td align="center"><a href="examples/breath-between-bells/showcase.jpg"><img src="assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="Ultramarine lettering that diminishes from two large capital B shapes with a long interval between them"></a><br><sub><b>Typographic poster</b><br><a href="examples/breath-between-bells/README.md">Breath Between Bells</a></sub></td>
    <td align="center"><a href="examples/room-for-a-pause/showcase.jpg"><img src="assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="A minimal blue pause sign on cream, with a human profile cut out of the center"></a><br><sub><b>Minimalist graphic design</b><br><a href="examples/room-for-a-pause/README.md">Room for a Pause</a></sub></td>
    <td align="center"><a href="examples/the-still-point/showcase.jpg"><img src="assets/showcase-thumbs/the-still-point.jpg" width="176" alt="A cream opening in a wavy field of fine blue and orange stripes"></a><br><sub><b>Op art</b><br><a href="examples/the-still-point/README.md">The Still Point</a></sub></td>
  </tr>
</table>

### Character performance and narrative illustration

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-weight-of-the-bell/showcase.jpg"><img src="assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="An inked bell tower scene with a ringer braced against the rope of a massive swinging bell"></a><br><sub><b>Comic inking</b><br><a href="examples/the-weight-of-the-bell/README.md">The Weight of the Bell</a></sub></td>
    <td align="center"><a href="examples/the-third-dancer/showcase.jpg"><img src="assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="Two dancers join hands and cast the silhouette of a single larger dancer onto a rehearsal-room wall"></a><br><sub><b>Narrative silhouette illustration</b><br><a href="examples/the-third-dancer/README.md">The Third Dancer</a></sub></td>
    <td align="center"><a href="examples/an-island-for-two/showcase.jpg"><img src="assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="A person in an orange raincoat offers a dry stepping stone to a hesitant small dog"></a><br><sub><b>Flat vector illustration</b><br><a href="examples/an-island-for-two/README.md">An Island for Two</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/someone-left-the-light-running/showcase.jpg"><img src="assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="Wordless black-and-white depot interior. A peaked-cap inspector stands left of a dark streetcar with empty windows. The inspection lamp catches the lower front apron, one wheel and wet shoeprints approaching from the lower right."></a><br><sub><b>Film noir comics</b><br><a href="examples/someone-left-the-light-running/README.md">Someone Left the Light Running</a></sub></td>
    <td align="center"><a href="examples/one-floor-too-high/showcase.jpg"><img src="assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="A courier with a red parcel at the upper door notices a resident gesturing from downstairs"></a><br><sub><b>Ligne claire comics</b><br><a href="examples/one-floor-too-high/README.md">One Floor Too High</a></sub></td>
    <td align="center"><a href="examples/the-last-seat-on-the-branch/showcase.jpg"><img src="assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="A round warm-colored owl makes space on a curved branch for a little blue bird"></a><br><sub><b>Geometric picture-book illustration</b><br><a href="examples/the-last-seat-on-the-branch/README.md">The Last Seat on the Branch</a></sub></td>
    <td align="center"><a href="examples/the-city-on-mute/showcase.jpg"><img src="assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="A giant red key marked with a speaker and a cross presses down on a gold bell. Beneath its left support, a dark roof crack opens into a pale, jagged gap between the two halves of a blue-green building."></a><br><sub><b>Editorial metaphor illustration</b><br><a href="examples/the-city-on-mute/README.md">The City on Mute</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/public-consultation/showcase.jpg"><img src="assets/showcase-thumbs/public-consultation.jpg" width="176" alt="A silver-haired chair grins behind a wooden dais. An envelope enters the brass slot, others slide through a clear chute, and another drops into a wastebasket."></a><br><sub><b>Satirical cartoon</b><br><a href="examples/public-consultation/README.md">Public Consultation</a></sub></td>
    <td align="center"><a href="examples/the-dandelion-takes-off/showcase.jpg"><img src="assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="A cream-colored ghost with a trailing lavender hem grips a bowed green stem above wind-bent grass. A dandelion seed head rises to the upper right, shedding a few pale seeds into the violet sky."></a><br><sub><b>Chibi cel shading</b><br><a href="examples/the-dandelion-takes-off/README.md">The Dandelion Takes Off</a></sub></td>
    <td align="center"><a href="examples/the-room-that-holds-the-tide/showcase.jpg"><img src="assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="A rising blue wave appears inside a mirror at the end of an ordinary seaside guesthouse hallway"></a><br><sub><b>Surreal illustration</b><br><a href="examples/the-room-that-holds-the-tide/README.md">The Room That Holds the Tide</a></sub></td>
    <td align="center"><a href="examples/a-place-in-the-sun/showcase.jpg"><img src="assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="Three wordless panels show a café worker moving a chair into sunlight for a returning customer"></a><br><sub><b>Wordless sequential art</b><br><a href="examples/a-place-in-the-sun/README.md">A Place in the Sun</a></sub></td>
  </tr>
</table>

### Spatial modeling and lighting

<table>
  <tr>
    <td align="center"><a href="examples/a-window-in-a-pitcher/showcase.jpg"><img src="assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="A partly filled clear pitcher bends the blue window grille and focuses sunlight on a stone surface"></a><br><sub><b>Rendering refraction in transparent materials</b><br><a href="examples/a-window-in-a-pitcher/README.md">A Window in a Pitcher</a></sub></td>
    <td align="center"><a href="examples/shelter-at-three-ten/showcase.jpg"><img src="assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="A small wheeled robot shelters beneath a blue shop awning near rainy pavement and warm lamplight"></a><br><sub><b>Soft-lit 3D illustration</b><br><a href="examples/shelter-at-three-ten/README.md">Shelter at 03:10</a></sub></td>
    <td align="center"><a href="examples/the-after-hours-radio/showcase.jpg"><img src="assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="A dark enamel tabletop radio with a perforated metal speaker grille and knurled silver tuning dial"></a><br><sub><b>Photorealistic product still life</b><br><a href="examples/the-after-hours-radio/README.md">The After-Hours Radio</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/the-jar-wont-budge/showcase.jpg"><img src="assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="A clay raccoon puppet braces itself with both paws against a red jam jar on a kitchen workbench"></a><br><sub><b>Clay stop-motion look</b><br><a href="examples/the-jar-wont-budge/README.md">The Jar Won’t Budge</a></sub></td>
    <td align="center"><a href="examples/the-glaciers-blue-door/showcase.jpg"><img src="assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="A faceted blue glacier spanning a meltwater stream beneath a large natural arch"></a><br><sub><b>Low-poly</b><br><a href="examples/the-glaciers-blue-door/README.md">The Glacier’s Blue Door</a></sub></td>
    <td align="center"><a href="examples/a-garden-on-three-levels/showcase.jpg"><img src="assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="A three-level isometric rooftop garden with a central cistern, steps, water channels and gardeners"></a><br><sub><b>Isometric illustration</b><br><a href="examples/a-garden-on-three-levels/README.md">A Garden on Three Levels</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/last-stop-in-miniature/showcase.jpg"><img src="assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="A lit miniature tram beside an empty shelter on a wood-edged model railway base at dusk"></a><br><sub><b>Miniature model rendering</b><br><a href="examples/last-stop-in-miniature/README.md">Last Stop, in Miniature</a></sub></td>
    <td align="center"><a href="examples/the-shape-of-a-note/showcase.jpg"><img src="assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="A wireframe cello with copper-colored curved plates, blue ribs, and a highlighted bridge and strings"></a><br><sub><b>Wireframe rendering</b><br><a href="examples/the-shape-of-a-note/README.md">The Shape of a Note</a></sub></td>
    <td align="center"><a href="examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="Two overhead cables cross the setting sun toward a ribbed copper canopy. A suspended green car faces a deck that climbs by stairs to a lit gate, with open steel trestles descending into clouds."></a><br><sub><b>Modular game environment rendering</b><br><a href="examples/the-waystation-above-the-cloudline/README.md">The Waystation Above the Cloudline</a></sub></td>
  </tr>
</table>

### Scientific illustration and visual explanation

<table>
  <tr>
    <td align="center"><a href="examples/the-lamp-that-folds-flat/showcase.jpg"><img src="assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="An engineering blueprint for two folding reading-light panels with aligned orthographic views and three dimensioned positions"></a><br><sub><b>Engineering blueprint</b><br><a href="examples/the-lamp-that-folds-flat/README.md">Berth Folio</a></sub></td>
    <td align="center"><a href="examples/inside-the-last-lifeboat/showcase.jpg"><img src="assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="An orange polar lifeboat pitched upward on a blue swell, cut away to reveal the boarding stairs, seats and helm"></a><br><sub><b>Cutaway diagram</b><br><a href="examples/inside-the-last-lifeboat/README.md">Inside the Last Lifeboat</a></sub></td>
    <td align="center"><a href="examples/how-much-evidence-fits/showcase.jpg"><img src="assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="A curve compares keyword ranking with added reranking at budgets of 1, 2, 4 and 8 passages. At four passages the hit counts are 144 and 192 of 240. Paired bars show hit rates rising from 80% to 85% on fact lookup, 55% to 80% on paraphrase and 45% to 75% on comparison questions. A ring partitions the 48 reranked misses into 24 name collisions, 14 wrong editions and 10 gold passages outside the candidate pool."></a><br><sub><b>Scientific results figures</b><br><a href="examples/how-much-evidence-fits/README.md">How Much Evidence Fits?</a></sub></td>
    <td align="center"><a href="examples/the-cold-ledger/showcase.jpg"><img src="assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="Coral-coloured financial graphic titled The Cold Ledger, with a whole pear and cut pear above a six-row chart. The £80k budgeted loss moves by +£90k spot fruit sales, +£55k contract storage, −£30k electricity and +£25k reduced spoilage to £60k actual operating profit. A cream bar marks the first crossing to £10k above zero. Winter quarter, illustrative figures."></a><br><sub><b>Financial and business charts</b><br><a href="examples/the-cold-ledger/README.md">The Cold Ledger</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/a-watershed-in-morning-light/showcase.jpg"><img src="assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="Shaded terrain map of two alpine glaciers, their meltwater confluence and a downstream gorge"></a><br><sub><b>Shaded relief map</b><br><a href="examples/a-watershed-in-morning-light/README.md">The Serein Watershed</a></sub></td>
    <td align="center"><a href="examples/last-trains-through-the-bay/showcase.jpg"><img src="assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="A late-night rail map for a fictional bay with four rail services and a shared two-track crossing between two shores"></a><br><sub><b>Transit map</b><br><a href="examples/last-trains-through-the-bay/README.md">Latchwater Night Rail</a></sub></td>
    <td align="center"><a href="examples/the-lens-comes-apart/showcase.jpg"><img src="assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="Exploded harbor signal lamp on white. A red-handled crank approaches the teal frame from the lower left. A shutter wheel, pale glass lens and three screws separate to the right along dotted guides."></a><br><sub><b>Exploded assembly drawing</b><br><a href="examples/the-lens-comes-apart/README.md">The Lens Comes Apart</a></sub></td>
    <td align="center"><a href="examples/the-cistern-knows-when/showcase.jpg"><img src="assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="Two cutaway cisterns on a light green field. At low water the copper float hangs low, the opposite end of its lever holds a dark pad above an inlet, and water arcs out. At full level the float rises, the lever turns about a fixed pivot and the pad covers the inlet."></a><br><sub><b>Mechanism and principle diagrams</b><br><a href="examples/the-cistern-knows-when/README.md">The Cistern Knows When</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/who-gets-the-night-back/showcase.jpg"><img src="assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="Pictorial statistics poster on a dark violet ground. Each symbol represents ten streetlights. Mint lamps cast striped beams downward. Orange lamps send rays upward. Of 120 lights per neighborhood, North Hill has converted 100, East Works 60 and Low Quay 80. The figures are illustrative."></a><br><sub><b>ISOTYPE pictorial statistics</b><br><a href="examples/who-gets-the-night-back/README.md">Who Gets the Night Back?</a></sub></td>
    <td align="center"><a href="examples/the-hour-the-city-cooled/showcase.jpg"><img src="assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="An annotated cooling chart for two fictional city locations, highlighting the three-hour gap between their first readings below 30°C"></a><br><sub><b>Narrative data graphic</b><br><a href="examples/the-hour-the-city-cooled/README.md">The Hour the City Cooled</a></sub></td>
    <td align="center"><a href="examples/a-boat-from-one-sheet/showcase.jpg"><img src="assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="Step-by-step instructions for folding a paper boat, with paired corner marks and a finished hull on a dark field"></a><br><sub><b>Step-by-step diagram</b><br><a href="examples/a-boat-from-one-sheet/README.md">The Paper Boat</a></sub></td>
    <td align="center"><a href="examples/river-watch/showcase.jpg"><img src="assets/showcase-thumbs/river-watch.jpg" width="176" alt="River Watch dashboard comparing upstream and downstream stages, alert windows and hourly readings"></a><br><sub><b>Data dashboard design</b><br><a href="examples/river-watch/README.md">River Watch</a></sub></td>
  </tr>
</table>

### Pixel constraints and procedural graphics

<table>
  <tr>
    <td align="center" colspan="2"><a href="examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="A rust-red maintenance tram with amber windows and a folded crane in a snowy pixel-art switching yard"></a><br><sub><b>Pixel art</b><br><a href="examples/the-last-tram-beneath-the-snow/README.md">Before the First Shift</a></sub></td>
    <td align="center" colspan="2"><a href="examples/a-light-beyond-the-breakers/showcase.jpg"><img src="assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="Two-color dithered lighthouse and sea with a breaking wave interrupting a fan of light"></a><br><sub><b>1-bit dithering</b><br><a href="examples/a-light-beyond-the-breakers/README.md">A Light Beyond the Breakers</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/signal-through-the-rain/showcase.jpg"><img src="assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="Monospaced ASCII art of a radio mast rising from a night skyline through diagonal rain"></a><br><sub><b>ASCII art</b><br><a href="examples/signal-through-the-rain/README.md">Signal Through the Rain</a></sub></td>
    <td align="center"><a href="examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="Two streams of small birds split around a dusk clock tower and reunite against the pink sky"></a><br><sub><b>Particle systems and flocking graphics</b><br><a href="examples/the-flock-opens-around-the-tower/README.md">The Flock Opens Around the Tower</a></sub></td>
    <td align="center"><a href="examples/where-the-currents-almost-meet/showcase.jpg"><img src="assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="Fine copper and cyan flow-field lines curve past a narrow central pocket of dark negative space"></a><br><sub><b>Generative flow-field art</b><br><a href="examples/where-the-currents-almost-meet/README.md">Slack Reach</a></sub></td>
    <td align="center"><a href="examples/the-coast-at-every-scale/showcase.jpg"><img src="assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="Fractal ochre coast with a broad cape, small hooked spit, enclosed tide pool and quiet dark sea"></a><br><sub><b>Fractal graphics</b><br><a href="examples/the-coast-at-every-scale/README.md">Returning Coast</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="examples/every-landing-is-higher/showcase.jpg"><img src="assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="Impossible library staircase with four ascending flights returning to the same amber reading room"></a><br><sub><b>Impossible geometry</b><br><a href="examples/every-landing-is-higher/README.md">After Hours</a></sub></td>
    <td align="center"><a href="examples/on-either-side-of-the-tide/showcase.jpg"><img src="assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="An interlocking tessellation of shorebirds and fish across a diagonal sand-and-water transition"></a><br><sub><b>Procedural tessellation</b><br><a href="examples/on-either-side-of-the-tide/README.md">Tide Line</a></sub></td>
    <td align="center"><a href="examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="Original reaction–diffusion image of a retreating salt flat, with sparse mineral islands and a dense blue-green wet margin"></a><br><sub><b>Reaction–diffusion patterns</b><br><a href="examples/after-the-salt-lake-withdrew/README.md">The Last Wet Margin</a></sub></td>
    <td align="center"><a href="examples/the-bridge-under-moonlight/showcase.jpg"><img src="assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="Pale pin-to-pin string art of a moonlit masonry bridge, its sparse reflected threads enclosing a near-circle of darkness"></a><br><sub><b>String art</b><br><a href="examples/the-bridge-under-moonlight/README.md">The Bridge Under Moonlight</a></sub></td>
  </tr>
</table>

## Styles

**101 style cards and technique guides across 10 families.** Each style explains which visual features to establish, how to draw them and what to check in the rendered image. Style cards can be combined.

<details>
<summary>Marks, lines and grain (10)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Graphite sketch](styles/graphite/STYLE.md) | Soft graphite tones and fine hatching describe gradual turns in form. |
| 2 | [Charcoal](styles/charcoal/STYLE.md) | Powdery blacks form broad shadow masses, with bright marks lifted out of the charcoal. |
| 3 | [Colored pencil](styles/colored-pencil/STYLE.md) | Layered color strokes follow the form and leave the grain of the paper visible. |
| 4 | [Pen drawing](styles/pen-drawing/STYLE.md) | Varied line weight defines edges, and directional hatching gives the surface volume. |
| 5 | [Marker](styles/marker/STYLE.md) | Broad chisel-tip bands describe planes, with darker overlaps between passes. |
| 6 | [Stippling](styles/stippling/STYLE.md) | Shadows and highlights emerge from changes in the spacing of individual dots. |
| 7 | [Crayon](styles/crayon/STYLE.md) | Waxy strokes catch the raised grain of the paper, with denser color where pressure increases. |
| 8 | [Chalk drawing](styles/chalk-drawing/STYLE.md) | Toned paper supplies the midtones, and white chalk picks out the lit planes. |
| 9 | [Silverpoint](styles/silverpoint/STYLE.md) | Fine silver lines on a prepared ground build delicate changes in tone. |
| 10 | [Continuous line](styles/continuous-line/STYLE.md) | A single unbroken line describes the gesture and loops back to show overlaps. |

</details>

<details>
<summary>Pigment, layers and modeling (10)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Watercolor](styles/watercolor/STYLE.md) | Transparent washes, paper-white highlights and a mix of crisp and bleeding edges. |
| 2 | [Gouache](styles/gouache/STYLE.md) | Matte, opaque color groups light and shadow, with pale accents painted over darker passages. |
| 3 | [Acrylic painting](styles/acrylic/STYLE.md) | Quick-drying layers support both transparent glazes and crisp, opaque corrections. |
| 4 | [Oil painting / impasto](styles/oil-impasto/STYLE.md) | Loaded strokes follow the form, and raised ridges of paint catch the light. |
| 5 | [Oil pastel](styles/oil-pastel/STYLE.md) | Thick, oily colors drag into one another, with sharp marks scratched through the surface. |
| 6 | [Soft pastel](styles/soft-pastel/STYLE.md) | Powdery warm and cool strokes sit side by side and blend where forms turn. |
| 7 | [Pen and wash](styles/pen-wash/STYLE.md) | Ink lines fix the structure, and translucent washes carry light and shadow across it. |
| 8 | [Egg tempera](styles/egg-tempera/STYLE.md) | Fine, quick-drying strokes build subtle form in layers over a light ground. |
| 9 | [Fresco](styles/fresco/STYLE.md) | Broad shapes read at wall scale, with sections of painted plaster meeting along contours. |
| 10 | [Airbrush illustration](styles/airbrush/STYLE.md) | Feathered spray makes smooth gradients, with masks keeping selected edges sharp. |

</details>

<details>
<summary>Separations, plates and impressions (9)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Halftone printing](styles/halftone/STYLE.md) | Dots sit on a regular grid and vary in size to produce light and shadow. |
| 2 | [Etching](styles/etching/STYLE.md) | Fine lines printed from etched grooves cross and thicken into shadow. |
| 3 | [Cyanotype](styles/cyanotype/STYLE.md) | Pale silhouettes sit on a Prussian blue ground, with softer edges where objects lift off the paper. |
| 4 | [Woodcut](styles/woodcut/STYLE.md) | Carved white channels break up solid ink shapes and follow the form. |
| 5 | [Riso](styles/riso/STYLE.md) | Separate spot inks overlap to create extra colors and retain the texture of the print. |
| 6 | [Screen printing](styles/screenprint/STYLE.md) | Flat spot colors meet at clean, stencil-defined edges. |
| 7 | [Lithography](styles/lithography/STYLE.md) | Grainy crayon marks and fluid tusche washes share the same printed surface. |
| 8 | [Copperplate mezzotint](styles/mezzotint/STYLE.md) | A velvety black ground gives way to smooth light where the copper plate is scraped and burnished. |
| 9 | [Monotype](styles/monotype/STYLE.md) | Wiped and pushed ink leaves broad, directional marks in a single impression. |

</details>

<details>
<summary>Folds, assemblage and craft surfaces (10)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Paper cutting](styles/papercut/STYLE.md) | Cutouts and bridges of uncut paper form a single interlocking silhouette. |
| 2 | [Paper collage](styles/paper-collage/STYLE.md) | Overlapping paper fragments show contrasting cut, torn and layered edges. |
| 3 | [Paper sculpture](styles/paper-sculpture/STYLE.md) | Folds, exposed sheet edges and cast shadows reveal the depth of layered paper. |
| 4 | [Embroidery](styles/embroidery/STYLE.md) | Rows of stitches follow the form, and layered threads rise above the surface. |
| 5 | [Mosaic](styles/mosaic/STYLE.md) | Rows of tesserae turn with the form, with visible grout lines between them. |
| 6 | [Stained glass](styles/stained-glass/STYLE.md) | Lead cames trace the contours between pieces of colored, translucent glass. |
| 7 | [Weft-faced tapestry](styles/brocade-tapestry/STYLE.md) | Supplementary threads repeat brocade motifs, and separate wefts form tapestry’s blocks of color. |
| 8 | [Glazed ceramic relief](styles/ceramic-glaze-relief/STYLE.md) | Glaze pools in recessed grooves and catches light on raised edges. |
| 9 | [Wood marquetry](styles/wood-marquetry/STYLE.md) | Flush pieces of veneer use contrasting grain directions and tones to describe planes. |
| 10 | [Mother-of-pearl inlay in lacquer](styles/mother-of-pearl-lacquer/STYLE.md) | Iridescent shell inlays flash against polished lacquer, picking out small shapes and contours. |

</details>

<details>
<summary>Regional visual traditions (10)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Chinese ink painting](styles/chinese-ink/STYLE.md) | Ink values, wet and dry brushwork and reserved paper establish depth. |
| 2 | [Gongbi heavy-color painting](styles/gongbi/STYLE.md) | Fine contours define forms and overlaps, with rich color built up in layered washes. |
| 3 | [Dunhuang mural painting](styles/dunhuang-mural/STYLE.md) | Wall-scaled compositions and mineral colors reflect the period, with wear and exposed plaster visible in aged surfaces. |
| 4 | [Petrykivka decorative painting](styles/petrykivka/STYLE.md) | Branching sprays of flowers, leaves and berries are built from strokes shaped by brush pressure. |
| 5 | [Korean minhwa](styles/korean-minhwa/STYLE.md) | Clear outlines, emblematic motifs and patterned arrangements give folk subjects their distinctive rhythm. |
| 6 | [Persian miniature](styles/persian-miniature/STYLE.md) | Tilted courtyards, stacked architecture and fine contours show several parts of a story at once. |
| 7 | [Indian Gond painting](styles/gond-painting/STYLE.md) | Rows of dots and lines fill living forms, directing the eye along the body. |
| 8 | [Mexican amate bark paper painting](styles/amate-painting/STYLE.md) | Strongly contoured figures, brush color and exposed bark paper shape Guerrero landscapes and narratives. |
| 9 | [Western medieval manuscript illumination](styles/medieval-manuscript-illumination/STYLE.md) | Ruled text, decorated initials, gold leaf and illustrated margins share the manuscript page. |
| 10 | [Tibetan thangka](styles/tibetan-thangka/STYLE.md) | Sacred figures on cloth follow established proportions, attributes and placement. |

</details>

<details>
<summary>Graphic composition and layout (10)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Brutalist poster](styles/brutalist-poster/STYLE.md) | Oversized lettering, exposed grids and abrupt crops give the poster a blunt visual hierarchy. |
| 2 | [Art Deco](styles/art-deco/STYLE.md) | Stepped and radiating patterns echo across silhouettes, borders and lettering. |
| 3 | [Bauhaus](styles/bauhaus/STYLE.md) | Type, geometric shapes and photographs share the layout through shifts in scale and position. |
| 4 | [Swiss typography](styles/swiss-typography/STYLE.md) | An asymmetric layout uses shared columns and baselines to align the information. |
| 5 | [De Stijl](styles/de-stijl/STYLE.md) | Horizontal and vertical lines frame unequal color rectangles and open space. |
| 6 | [Memphis design](styles/memphis-design/STYLE.md) | Off-center shapes, contrasting colors and playful patterns give the layout an upbeat rhythm. |
| 7 | [Art Nouveau](styles/art-nouveau/STYLE.md) | Organic curves run from the subject into the border and lettering. |
| 8 | [Typographic poster](styles/typographic-poster/STYLE.md) | Letterforms, line breaks and spacing make the words the main image. |
| 9 | [Minimalist graphic design](styles/minimalist-graphic-design/STYLE.md) | A single visual contrast and generous spacing direct attention to one message. |
| 10 | [Op art](styles/op-art/STYLE.md) | Local shifts in a repeated grid make a flat surface appear to bulge, recede or move. |

</details>

<details>
<summary>Character performance and narrative illustration (11)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Comic inking](styles/comic-inking/STYLE.md) | Tapering ink lines, solid blacks and deliberate white gaps show weight and motion. |
| 2 | [Narrative silhouette illustration](styles/silhouette-narrative/STYLE.md) | Solid profiles, contact points and gaps between limbs make the action legible. |
| 3 | [Flat vector illustration](styles/flat-vector-illustration/STYLE.md) | Overlapping flat color shapes and clear negative space describe gestures and depth. |
| 4 | [Film noir comics](styles/noir-comics/STYLE.md) | Deep monochrome shadows and selective light reveal just enough to build suspense. |
| 5 | [Ligne claire comics](styles/ligne-claire/STYLE.md) | Even outlines and flat colors keep figures, props and surroundings equally legible. |
| 6 | [Geometric picture-book illustration](styles/geometric-picture-book/STYLE.md) | A small family of repeated shapes keeps characters recognizable across poses and pages. |
| 7 | [Editorial metaphor illustration](styles/editorial-metaphor/STYLE.md) | An unexpected interaction between familiar objects makes an abstract argument visible. |
| 8 | [Satirical cartoon](styles/caricature/STYLE.md) | Selective exaggeration of a feature, expression or pose makes the character and satire legible. |
| 9 | [Chibi cel shading](styles/cel-shading/STYLE.md) | Oversized heads, compact bodies and crisp blocks of shadow give characters a chibi look. |
| 10 | [Surreal illustration](styles/surreal-illustration/STYLE.md) | An impossible change in scale, identity or space is grounded by consistent perspective and light. |
| 11 | [Wordless sequential art](styles/wordless-sequential-art/STYLE.md) | Repeated props and eyelines carry the story visually from panel to panel. |

</details>

<details>
<summary>Spatial modeling and lighting (9)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Rendering refraction in transparent materials](styles/transparent-refraction/STYLE.md) | Shifted background details and changes in tint reveal a transparent object’s shape and thickness. |
| 2 | [Soft-lit 3D illustration](styles/soft-3d/STYLE.md) | Broad light sources and soft contact shadows reveal how modeled forms meet. |
| 3 | [Photorealistic product still life](styles/product-still-life/STYLE.md) | Controlled studio reflections define a product’s finish, bevels and profile. |
| 4 | [Clay stop-motion look](styles/claymation/STYLE.md) | Hand-shaped surfaces, visible joints and compressed contact points suggest clay puppets. |
| 5 | [Low-poly](styles/low-poly/STYLE.md) | A small number of faces define the silhouette, with light separating the facets. |
| 6 | [Isometric illustration](styles/isometric/STYLE.md) | Three equally foreshortened axes keep parallel edges and a consistent scale at every depth. |
| 7 | [Miniature model rendering](styles/miniature-diorama/STYLE.md) | A physical base, small-scale props and selective focus make the scene read as a miniature. |
| 8 | [Wireframe rendering](styles/wireframe-rendering/STYLE.md) | Visible mesh lines trace surface curvature and changes in cross section. |
| 9 | [Modular game environment rendering](styles/modular-game-environment/STYLE.md) | Reusable 3D pieces form a navigable space, with landmarks, lighting and changes in height guiding the route. |

</details>

<details>
<summary>Scientific illustration and visual explanation (12)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Engineering blueprint](styles/blueprint/STYLE.md) | Aligned orthographic views and dimension lines specify the same object from several directions. |
| 2 | [Cutaway diagram](styles/cutaway-diagram/STYLE.md) | A selected section exposes internal passages and contacts within an assembled object. |
| 3 | [Scientific results figures](styles/scientific-results-figures/STYLE.md) | Observations, effect estimates and uncertainty appear on comparable scales, with the unit of analysis clear. |
| 4 | [Financial and business charts](styles/financial-business-charts/STYLE.md) | Consistent measures and baselines make actuals, budgets, forecasts or drivers of change comparable. |
| 5 | [Shaded relief map](styles/shaded-relief-map/STYLE.md) | Illumination of an elevation surface makes ridges, valleys and watersheds legible. |
| 6 | [Transit map](styles/transit-map/STYLE.md) | Simplified routes and distinct transfer marks make it easy to follow a service between stations. |
| 7 | [Exploded assembly drawing](styles/exploded-assembly/STYLE.md) | Parts are spaced along their assembly axes so their positions and joins remain clear. |
| 8 | [Mechanism and principle diagrams](styles/mechanism-principle-diagrams/STYLE.md) | Arrows, contacts and signal paths show how an input produces a response. |
| 9 | [ISOTYPE pictorial statistics](styles/isotype/STYLE.md) | Repeated pictograms each stand for the same quantity, as defined in a unit legend. |
| 10 | [Narrative data graphic](styles/data-story/STYLE.md) | A sequence of annotated comparisons leads the reader from the data to a finding. |
| 11 | [Step-by-step diagram](styles/step-by-step-diagram/STYLE.md) | Successive panels show what to do and what each step should look like when completed. |
| 12 | [Data dashboard design](styles/data-dashboard/STYLE.md) | Current values, baselines and trends are arranged for quick scanning and comparison. |

</details>

<details>
<summary>Pixel constraints and procedural graphics (10)</summary>

| # | Style card | Style traits |
| ---: | --- | --- |
| 1 | [Pixel art](styles/pixel-art/STYLE.md) | Deliberate color clusters on a fixed pixel grid build the silhouette and details. |
| 2 | [1-bit dithering](styles/one-bit-dither/STYLE.md) | Two pixel values produce intermediate tones through patterned changes in density. |
| 3 | [ASCII art](styles/ascii-art/STYLE.md) | Monospaced characters create shading and direction through their shapes and ink density. |
| 4 | [Particle systems and flocking graphics](styles/particle-flocking/STYLE.md) | Many small particles align, gather and split into larger moving forms. |
| 5 | [Generative flow-field art](styles/flow-field/STYLE.md) | Curved lines follow a direction field, forming coherent streams, eddies and gaps. |
| 6 | [Fractal graphics](styles/fractal-art/STYLE.md) | Forms generated by the same rule recur at different scales. |
| 7 | [Impossible geometry](styles/impossible-geometry/STYLE.md) | Locally plausible joins create a structure that cannot exist as a whole. |
| 8 | [Procedural tessellation](styles/voronoi/STYLE.md) | Matched outlines, substitution tiles or Voronoi cells cover the plane without gaps. |
| 9 | [Reaction–diffusion patterns](styles/reaction-diffusion/STYLE.md) | Coupled diffusion processes generate spots, branching bands or maze-like patterns. |
| 10 | [String art](styles/string-art/STYLE.md) | Straight threads between pins build curved envelopes and shaded areas through overlap. |

</details>

[All style cards](references/style-library.md)

## Tools and techniques

**61 tools and techniques.** Your agent can combine tools to suit the artwork and the files you need.

<details>
<summary>Scene construction, cameras and lighting (8)</summary>

| Tool | What it does |
| --- | --- |
| [Three.js](catalog/references/threejs.md) | Build browser-based 3D scenes in JavaScript and compare camera angles. |
| [Babylon.js](catalog/references/babylonjs.md) | Build interactive 3D scenes with physically based materials and export supported assets as GLB. |
| [Blender Python](catalog/references/blender.md) | Script geometry, cameras, materials and lights for offline rendering. |
| [Mitsuba](catalog/references/mitsuba.md) | Render light transport through glass and scattering media. |
| [POV-Ray](catalog/references/pov-ray.md) | Ray-trace scenes defined by analytic geometry and Boolean solids. |
| [OpenSCAD](catalog/references/openscad.md) | Define dimensioned solids in code and export geometry for sections or projections. |
| [FreeCAD](catalog/references/freecad.md) | Build parametric parts and assemblies from dimensioned sketches. |
| [Zdog](catalog/references/zdog.md) | Build rounded pseudo-3D shapes from thick paths and rotating groups. |

</details>

<details>
<summary>Marks, textures and procedural graphics (15)</summary>

| Tool | What it does |
| --- | --- |
| [p5.js](catalog/references/p5js.md) | Generate patterns and animations from JavaScript sketches. |
| [p5.brush](catalog/references/p5-brush.md) | Draw watercolor washes, hatching and pencil-like marks with WebGL2 brushes. |
| [Rough.js](catalog/references/roughjs.md) | Give shapes sketchy outlines and hatching. |
| [Canvas 2D](catalog/references/canvas2d.md) | Draw strokes and pixel art directly on a browser canvas. |
| [canvas-sketch](catalog/references/canvas-sketch.md) | Control print dimensions, random seeds and frame timing for JavaScript sketches. |
| [Pillow](catalog/references/pillow.md) | Draw pixel clusters, paint masks and build raster artwork in Python. |
| [NumPy](catalog/references/numpy.md) | Compute paper grain, pigment fields and masks as arrays. |
| [Processing](catalog/references/processing.md) | Generate stills or frame sequences in Java mode. |
| [openFrameworks](catalog/references/openframeworks.md) | Draw polylines, meshes and GPU graphics in C++. |
| [Cinder](catalog/references/cinder.md) | Build C++ graphics with reusable OpenGL geometry and shaders. |
| [nannou](catalog/references/nannou.md) | Turn simulation states into geometry and capture frames in Rust. |
| [GLSL/WebGL](catalog/references/glsl-webgl.md) | Generate textures, distance fields and materials with vertex and fragment shaders. |
| [WGSL/WebGPU](catalog/references/wgsl-webgpu.md) | Run GPU field calculations and generate graphics in multiple passes. |
| [regl](catalog/references/regl.md) | Use reusable JavaScript draw commands for repeated WebGL drawing and texture updates. |
| [SkSL](catalog/references/sksl.md) | Add custom material and pixel effects inside Skia. |

</details>

<details>
<summary>Paths, layers and editable artwork (14)</summary>

| Tool | What it does |
| --- | --- |
| [SVG](catalog/references/svg.md) | Keep vector paths, groups and live text editable. |
| [SVG.js](catalog/references/svgjs.md) | Create and adjust individual SVG elements in JavaScript. |
| [svgwrite](catalog/references/svgwrite.md) | Write SVG paths, reusable symbols and text from Python data. |
| [drawsvg](catalog/references/drawsvg.md) | Build vector curves, clipping regions and reusable definitions in Python. |
| [Paper.js](catalog/references/paperjs.md) | Edit Bézier handles and combine shapes with Boolean path operations. |
| [Fabric.js](catalog/references/fabricjs.md) | Create draggable canvas objects and save the editable scene as JSON. |
| [Konva](catalog/references/konva.md) | Organize shapes into canvas layers and add selection and resize handles. |
| [Two.js](catalog/references/twojs.md) | Manage 2D shapes and groups in one scene tree for SVG, Canvas or WebGL. |
| [PixiJS](catalog/references/pixijs.md) | Organize 2D sprites into containers and reuse textures from atlases. |
| [Luxor.jl](catalog/references/luxor.md) | Construct precise 2D paths and transforms in Julia. |
| [Illustrator](catalog/references/illustrator.md) | Create editable paths, text frames and artboards in native AI files. |
| [Inkscape](catalog/references/inkscape.md) | Refine SVG curves, individual objects and text. |
| [Aseprite](catalog/references/aseprite.md) | Edit sprite artwork with a fixed palette, layers and individual animation frames. |
| [Krita](catalog/references/krita.md) | Keep digital paintings editable as layered raster documents. |

</details>

<details>
<summary>Typography, charts and diagrams (19)</summary>

| Tool | What it does |
| --- | --- |
| [HTML/CSS](catalog/references/html-css.md) | Lay out posters and pages with live text and layered image assets. |
| [Typst](catalog/references/typst.md) | Typeset equations, figures and captions across multiple pages. |
| [TikZ/PGF](catalog/references/tikz.md) | Draw anchored vector diagrams inside TeX documents. |
| [Asymptote](catalog/references/asymptote.md) | Draw mathematical curves, geometric diagrams and formula labels from exact coordinates. |
| [Matplotlib](catalog/references/matplotlib.md) | Create static scientific figures with controlled axes and annotations in Python. |
| [Seaborn](catalog/references/seaborn.md) | Show distributions and compare groups with statistical plots and facets. |
| [R](catalog/references/r.md) | Compute statistics and draw figures with base R graphics. |
| [ggplot2](catalog/references/ggplot2.md) | Compose R charts with layered marks, scales and facets. |
| [Gnuplot](catalog/references/gnuplot.md) | Plot functions and measurements with scripted axes and ranges. |
| [D3](catalog/references/d3.md) | Bind data to marks for custom browser graphics and annotations. |
| [ECharts](catalog/references/echarts.md) | Build browser charts and dashboards with coordinated legends and timelines. |
| [Plotly](catalog/references/plotly.md) | Create interactive plots with zoom, hover values and multiple panels. |
| [Bokeh](catalog/references/bokeh.md) | Link selections across browser charts that share a data source. |
| [Observable Plot](catalog/references/observable-plot.md) | Compose explanatory charts from marks, facets and annotation layers. |
| [Vega](catalog/references/vega.md) | Specify chart data flow, marks, scales and interactions. |
| [Vega-Lite](catalog/references/vega-lite.md) | Describe chart layers, comparisons and facets with a concise specification. |
| [Mermaid](catalog/references/mermaid.md) | Describe flows, sequences and state transitions in text. |
| [Graphviz](catalog/references/graphviz.md) | Automatically lay out graphs from nodes, edges and constraints. |
| [D2](catalog/references/d2.md) | Describe architecture diagrams with named containers and connections. |

</details>

<details>
<summary>Compositing, rasterization and export (5)</summary>

| Tool | What it does |
| --- | --- |
| [resvg](catalog/references/resvg.md) | Render authored SVG to PNG at the target dimensions. |
| [ImageMagick](catalog/references/imagemagick.md) | Crop, join and process raster images and alpha channels from the command line. |
| [Cairo](catalog/references/cairo.md) | Reuse paths, clips and compositing commands across PNG, SVG and PDF. |
| [Skia](catalog/references/skia.md) | Composite paths and image layers with filters, or record commands for replay. |
| [GIMP](catalog/references/gimp.md) | Composite selected regions with editable raster layers and masks. |

</details>

[Tool and technique selection](references/tool-selection.md)

## Typography

**31 font resources, 25 families, eight languages.** The catalog lists language coverage, text roles, style tags and suggested pairings.

<p align="center">
  <a href="assets/font-specimens.png"><img src="assets/font-specimens.png" width="1120" alt="Three typefaces for each of eight languages: Simplified Chinese, Japanese, Korean, Arabic, English, French, Spanish and Russian"></a>
</p>

[Font guide](fonts/README.md)

## Resources

| Path | Contents |
| --- | --- |
| [Documentation](docs/README.md) | Installation, Showcase walkthroughs, workbench guide and technical contracts |
| [Skill entry](SKILL.md) | Drawing workflow and method references |
| [Drawing workflow](references/workflow.md) | From brief and composition studies to independent review and final revision |
| [Showcase index](examples/README.md) | 2K images, prompts, editable source and rerun instructions |
| [Execution examples](docs/execution-examples.md) | Commands to rerun Showcase artwork and open a finished image in the workbench |
| [Workbench guide](docs/workbench-guide.md) | Layer and parameter editing, notes, version comparison and export |
| [Style library](references/style-library.md) | Style cards and technique notes |
| [Tool reference](catalog/references/) | Drawing tools and technology guides |
| [Font guide](fonts/README.md) | Font catalog and workbench fonts |
| [Runtime commands](runtime/README.md) | Local runner, dependency setup and export tools |

[Apache License 2.0](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
