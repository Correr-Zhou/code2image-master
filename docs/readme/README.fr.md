<h1 align="center">🖼️ Code2Image Master</h1>

<p align="center">
  <strong>Une boîte à outils puissante, livrée sous forme de Skill, qui permet aux agents de codage de transformer vos idées en œuvres éditables.</strong>
</p>

<p align="center">
  <a href="#points-forts">Points forts</a> ·
  <a href="#communauté">Communauté</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#démarrage-rapide">Démarrage rapide</a> ·
  <a href="#atelier">Atelier</a> ·
  <a href="#galerie">Galerie</a> ·
  <a href="#styles">Styles</a> ·
  <a href="#outils-et-techniques">Outils et techniques</a> ·
  <a href="#typographie">Typographie</a> ·
  <a href="../../docs/README.md">Docs</a>
</p>

<p align="center">
  <a href="../../README.md"><kbd>English</kbd></a>
  <a href="README.zh-CN.md"><kbd>简体中文</kbd></a>
  <a href="README.zh-Hant.md"><kbd>繁體中文</kbd></a>
  <a href="README.ja.md"><kbd>日本語</kbd></a>
  <a href="README.ko.md"><kbd>한국어</kbd></a>
  <kbd><strong>Français</strong></kbd>
  <a href="README.es.md"><kbd>Español</kbd></a>
  <a href="README.ru.md"><kbd>Русский</kbd></a>
  <a href="README.ar.md"><kbd>العربية</kbd></a>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## Points forts

- **Prend en charge 101 styles, 61 outils et techniques et 31 polices réparties sur 8 langues.** Beaux-arts, design graphique, visualisation scientifique et scènes 3D dans une seule boîte à outils.
- **D’abord l’esquisse, puis l’affinage par cycles.** Des agents relecteurs indépendants pointent les défauts de l’image rendue, et l’agent dessinateur corrige, refait le rendu et soumet à nouveau.
- **Façonnez l’image par le calcul.** Testez les angles de caméra en 3D, résolvez les poses par cinématique inverse et calculez l’occultation, l’éclairage, les appuis, les déformations, la réfraction et la forme des liquides.
- **Retouchez l’œuvre dans votre navigateur.** Modifiez le texte, déplacez les calques, réglez les paramètres et épinglez des notes directement sur la toile.



## Communauté

Réalisé avec Code2Image Master par la communauté :

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="../../assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="Une photographie de cosmos et de marguerites débordant d’un mur blanc, redessinée en dessous au pastel gras avec la phrase manuscrite Bloom where you are planted"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">La présentation d’Easya sur X</a>: des photographies redessinées en cartes postales au pastel gras, chacune accompagnée d’une phrase manuscrite et d’un sceau rouge. Le billet compte <b>45K+</b> vues et <b>1K+</b> mentions J’aime.
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="../../assets/community/sharedinventions-style-gallery.jpg" width="135" alt="La page Galerie de styles Code2Image, montrant une grille d’images d’exemple pour les styles de la famille Marks, lines and grain"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">Galerie de styles Code2Image</a>: Shared Inventions présente toute la bibliothèque de styles sur une seule page, avec une image d’exemple pour chacun des 101 styles, reliée à la fiche de style dont elle est issue.
</td>
</tr>
</table>

Vous avez dessiné quelque chose avec ? Ouvrez une pull request et ajoutez-le ici !

## Installation

### Installation avec les agents

Collez ceci dans Codex ou Claude Code. Une fois l’installation vérifiée, passez directement au [Démarrage rapide](#démarrage-rapide).

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>Installation avec NPX Skills</strong></summary>

La méthode à privilégier pour installer Code2Image Master vous-même. Il vous faut Node.js 22 ou une version ultérieure et npm.

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

The Skill lands in `.agents/skills/code2image-master`. Install its runtime dependencies from there.

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>Installation manuelle</strong></summary>

Exécutez ces commandes pour télécharger le dépôt et installer ses dépendances. Il vous faut Git, Node.js 22 ou une version ultérieure et npm.

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

Depuis la racine du dépôt, enregistrez le Skill avec la commande propre à votre hôte.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

Vérifiez l’installation en consultant le style graphite.

```sh
node scripts/c2i.mjs styles show graphite
```

[Guide d’installation](../../docs/installation.md)

</details>

## Démarrage rapide

### Créer une image

Donnez à votre agent de codage sa première scène à peindre en collant le prompt ci-dessous.

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### Relancer un exemple de la Vitrine

Chaque exemple de la Vitrine est livré avec ses sources et ses propres instructions de relance. Pour relancer [Mains empruntées](../../examples/borrowed-hands/README.md), exécutez ces commandes depuis la racine du dépôt.

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[Tous les cas de la Vitrine](../../examples/README.md)

## Atelier

Demandez à votre agent d’ouvrir une œuvre terminée dans l’Atelier. Dans le navigateur, sélectionnez le texte éditable dans Layers, laissez des notes ponctuelles ou rectangulaires et ajustez les paramètres de dessin enregistrés. Cliquez sur Update pour régénérer l’aperçu. Vous pouvez comparer les versions terminées et exporter la dernière en PNG ou en archive de sources.

<p align="center">
  <a href="../../assets/workbench-scientific-results.png"><img src="../../assets/workbench-scientific-results.png" width="1120" alt="L’Atelier de Code2Image Master en anglais, avec le titre d’une figure de résultats scientifiques sélectionné et ses propriétés de texte ouvertes dans Layers"></a>
</p>

[Ouvrir un exemple de la Vitrine](../../docs/execution-examples.md#how-much-evidence-fits--%E5%A4%9A%E5%B0%91%E8%AF%81%E6%8D%AE%E6%89%8D%E5%A4%9F) · [Guide de l’Atelier](../../docs/workbench-guide.md)

## Galerie

**101 œuvres originales réparties en dix familles de styles.** Cliquez sur une image pour le JPEG 2K, ou sur son titre pour le brief d’origine, les sources éditables et les commandes de relance.

[Index de la Vitrine](../../examples/README.md) · [Bibliothèque de styles](../../references/style-library.md)

### Traits, lignes et grain

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/borrowed-hands/showcase.jpg"><img src="../../assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="Deux restaurateurs de musée se passant un os sous un squelette de baleine suspendu"></a><br><sub><b>Croquis au graphite</b><br><a href="../../examples/borrowed-hands/README.md">Mains empruntées</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/after-the-curtain/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="Un machiniste ramassant une fleur dans un théâtre vide"></a><br><sub><b>Fusain</b><br><a href="../../examples/after-the-curtain/README.md">Quand le rideau se tut</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-blue-the-sea-sent/showcase.jpg"><img src="../../assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="Un éclat de verre de mer cobalt entre deux rochers d’une cuvette de marée"></a><br><sub><b>Crayon de couleur</b><br><a href="../../examples/a-blue-the-sea-sent/README.md">Un bleu envoyé par la mer</a></sub></td>
    <td align="center"><a href="../../examples/spring-beneath-the-bridge/showcase.jpg"><img src="../../assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="Des hirondelles sous un pont ferroviaire riveté"></a><br><sub><b>Dessin à la plume</b><br><a href="../../examples/spring-beneath-the-bridge/README.md">Le printemps sous le pont</a></sub></td>
    <td align="center"><a href="../../examples/the-wind-through-the-coats/showcase.jpg"><img src="../../assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="Deux agents de la voirie se passant une veste orange dans le vent"></a><br><sub><b>Marqueur</b><br><a href="../../examples/the-wind-through-the-coats/README.md">Le vent dans les vestes</a></sub></td>
    <td align="center"><a href="../../examples/night-beneath-the-surface/showcase.jpg"><img src="../../assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="Un papillon de nuit s’envolant d’une pierre couverte de lichen"></a><br><sub><b>Pointillé</b><br><a href="../../examples/night-beneath-the-surface/README.md">La nuit sous la surface</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="Une serre vide vue depuis la porte. La neige couvre le toit à deux pentes autour d’un carreau manquant en haut à gauche. Une diagonale d’or pâle traverse trois pots en terre cuite et deux jeunes pousses vertes posés sur un établi, avec des congères gris-bleu au-delà du vitrage."></a><br><sub><b>Crayon de cire</b><br><a href="../../examples/the-greenhouse-after-the-snow/README.md">La serre après la neige</a></sub></td>
    <td align="center"><a href="../../examples/a-constellation-in-cold-storage/showcase.jpg"><img src="../../assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="Une lampe torche éclairant des tubéreuses blanches dans une chambre froide obscure"></a><br><sub><b>Dessin à la craie</b><br><a href="../../examples/a-constellation-in-cold-storage/README.md">Une constellation en chambre froide</a></sub></td>
    <td align="center"><a href="../../examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="../../assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="Une coquille de nautile en coupe adossée à un rouleau, des algues séchées se répandant sur le papier"></a><br><sub><b>Pointe d’argent</b><br><a href="../../examples/tides-in-a-trace-of-salt/README.md">Des marées dans une trace de sel</a></sub></td>
    <td align="center"><a href="../../examples/a-belated-embrace/showcase.jpg"><img src="../../assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="Deux personnes s’enlaçant près d’une valise et des portillons d’une gare, tracées d’une seule ligne continue"></a><br><sub><b>Ligne continue</b><br><a href="../../examples/a-belated-embrace/README.md">Une étreinte tardive</a></sub></td>
  </tr>
</table>

### Pigment, couches et modelé

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="Une aigrette blanche s’envolant de rizières en terrasses inondées dans la brume du matin"></a><br><sub><b>Aquarelle</b><br><a href="../../examples/the-rice-fields-hold-the-sky/README.md">Les rizières retiennent le ciel</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/before-the-whiteout/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="À droite, des épicéas sombres se dressent sur un étroit îlot rocheux et se reflètent dans une eau grise et immobile. À gauche, une crête à peine visible transparaît sous la neige oblique, au-dessus d’une mince bande de lumière bleu pâle."></a><br><sub><b>Gouache</b><br><a href="../../examples/before-the-whiteout/README.md">Avant le voile blanc</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-pool-in-winter/showcase.jpg"><img src="../../assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="Deux agents d’entretien rassemblent une ligne d’eau rouge dans une piscine vide"></a><br><sub><b>Peinture acrylique</b><br><a href="../../examples/the-pool-in-winter/README.md">La piscine en hiver</a></sub></td>
    <td align="center"><a href="../../examples/a-bell-full-of-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="Une cloche de bronze patinée retenant l’eau de pluie dans son berceau de bois à l’aube"></a><br><sub><b>Peinture à l’huile / empâtement</b><br><a href="../../examples/a-bell-full-of-rain/README.md">Une cloche pleine de pluie</a></sub></td>
    <td align="center"><a href="../../examples/the-windfall/showcase.jpg"><img src="../../assets/showcase-thumbs/the-windfall.jpg" width="176" alt="Des oranges sanguines roulant hors d’une cagette éventrée sur une pente pavée"></a><br><sub><b>Pastel à l’huile</b><br><a href="../../examples/the-windfall/README.md">L’aubaine</a></sub></td>
    <td align="center"><a href="../../examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="Un renard s’arrêtant là où l’oyat rejoint le dernier sable tiède, au crépuscule"></a><br><sub><b>Pastel tendre</b><br><a href="../../examples/where-the-dunes-keep-the-day/README.md">Là où les dunes gardent le jour</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-shadow-of-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="Un gardien balaie des fleurs mouillées au pied d’un escalier de pierre et de son ombre"></a><br><sub><b>Plume et lavis</b><br><a href="../../examples/the-shadow-of-the-stair/README.md">L’ombre de l’escalier</a></sub></td>
    <td align="center"><a href="../../examples/the-falcons-hood/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="Un apprenti répare un chaperon de cuir tandis qu’un faucon l’observe depuis son perchoir"></a><br><sub><b>Tempera à l’œuf</b><br><a href="../../examples/the-falcons-hood/README.md">Le chaperon du faucon</a></sub></td>
    <td align="center"><a href="../../examples/the-orchard-on-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="Un ouvrier vêtu de terre cuite retient d’une main une branche chargée de fruits et descend un coing de l’autre. Un ouvrier en bleu, assis plus bas, le reçoit au-dessus d’un panier d’osier. Des rangs de verger et des villages parcourent les collines lointaines."></a><br><sub><b>Fresque</b><br><a href="../../examples/the-orchard-on-the-stair/README.md">Le verger sur les marches</a></sub></td>
    <td align="center"><a href="../../examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="Un cheval de manège laqué sous une rangée d’ampoules se perdant dans l’obscurité"></a><br><sub><b>Illustration à l’aérographe</b><br><a href="../../examples/the-last-turn-of-the-carousel/README.md">Le dernier tour de manège</a></sub></td>
  </tr>
</table>

### Séparations, plaques et impressions

<table>
  <tr>
    <td align="center"><a href="../../examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="../../assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="Trois pistards dans un virage relevé couvert, imprimés en trame monochrome"></a><br><sub><b>Impression en similigravure</b><br><a href="../../examples/the-velodrome-holds-its-breath/README.md">Le vélodrome retient son souffle</a></sub></td>
    <td align="center"><a href="../../examples/the-winter-conservatory/showcase.jpg"><img src="../../assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="Un palmier s’étend au-dessus de l’allée d’un jardin d’hiver de fer et de verre"></a><br><sub><b>Eau-forte</b><br><a href="../../examples/the-winter-conservatory/README.md">Le jardin d’hiver</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-in-negative/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="Une branche de ginkgo brisée aux feuilles translucides superposées, en bleu et blanc du papier"></a><br><sub><b>Cyanotype</b><br><a href="../../examples/the-garden-in-negative/README.md">Le jardin en négatif</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-sail-comes-down/showcase.jpg"><img src="../../assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="Deux marins affalent une voile gonflée par le vent sur un bateau de pêche amarré"></a><br><sub><b>Gravure sur bois</b><br><a href="../../examples/the-sail-comes-down/README.md">On affale la voile</a></sub></td>
    <td align="center"><a href="../../examples/night-garden/showcase.jpg"><img src="../../assets/showcase-thumbs/night-garden.jpg" width="240" alt="Affiche Jardin de nuit en indigo et vermillon, avec un papillon de nuit butinant une fleur"></a><br><sub><b>Riso</b><br><a href="../../examples/night-garden/README.md">Jardin de nuit</a></sub></td>
    <td align="center"><a href="../../examples/the-umbrella-crossing/showcase.jpg"><img src="../../assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="Des parapluies rouges et jaunes parmi les piétons sur un passage détrempé"></a><br><sub><b>Sérigraphie</b><br><a href="../../examples/the-umbrella-crossing/README.md">La traversée des parapluies</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-field-before-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="Trois chevaux se tournent vers une ouverture dans un mur de pierres sèches avant la neige"></a><br><sub><b>Lithographie</b><br><a href="../../examples/the-field-before-snow/README.md">Le champ avant la neige</a></sub></td>
    <td align="center"><a href="../../examples/the-watchmakers-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="Une montre de gousset ouverte, un rouage détaché et un tissu noir dans une lumière sourde"></a><br><sub><b>Manière noire sur cuivre</b><br><a href="../../examples/the-watchmakers-midnight/README.md">Le minuit de l’horloger</a></sub></td>
    <td align="center"><a href="../../examples/the-tide-erases-the-path/showcase.jpg"><img src="../../assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="Une trace de pas s’effaçant sous le front de la marée montante"></a><br><sub><b>Monotype</b><br><a href="../../examples/the-tide-erases-the-path/README.md">La marée efface le chemin</a></sub></td>
  </tr>
</table>

### Pliages, assemblages et surfaces artisanales

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-hares-between-the-rows/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="Deux lièvres sombres en papier découpé, l’un tapi, l’autre bondissant entre de pâles sillons d’hiver"></a><br><sub><b>Papier découpé</b><br><a href="../../examples/the-hares-between-the-rows/README.md">Les lièvres entre les sillons</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lost-mitten/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="Un enfant tend la main vers une moufle vive dans une laverie sous la pluie"></a><br><sub><b>Collage de papier</b><br><a href="../../examples/the-lost-mitten/README.md">La moufle perdue</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-gorge-opens/showcase.jpg"><img src="../../assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="Une passerelle de papier rouge franchissant une rivière entre des berges de papier plié"></a><br><sub><b>Sculpture de papier</b><br><a href="../../examples/the-gorge-opens/README.md">La gorge s’ouvre</a></sub></td>
    <td align="center"><a href="../../examples/the-kingfishers-wake/showcase.jpg"><img src="../../assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="Un martin-pêcheur brodé bleu et orange s’élève des rides de l’eau, un poisson argenté au bec"></a><br><sub><b>Broderie</b><br><a href="../../examples/the-kingfishers-wake/README.md">Le sillage du martin-pêcheur</a></sub></td>
    <td align="center"><a href="../../examples/where-the-current-splits/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="Mosaïque pleine page de deux poissons courbes à la queue fourchue s’écartant autour d’une pierre gris et prune, entourés de longues assises de tesselles vertes et bleues."></a><br><sub><b>Mosaïque</b><br><a href="../../examples/where-the-current-splits/README.md">Là où le courant se partage</a></sub></td>
    <td align="center"><a href="../../examples/a-window-for-returning/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="Une marine en vitrail à contre-jour occupe tout le cadre. Un voilier à coque rouge, à gauche du centre, file vers la droite entre de grandes vagues turquoise, en direction d’un petit phare cerné de verres ambre et violets."></a><br><sub><b>Vitrail</b><br><a href="../../examples/a-window-for-returning/README.md">Une fenêtre pour revenir</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-flock-through-the-pass/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="Une tapisserie murale de moutons se répandant par une trouée entre des cyprès"></a><br><sub><b>Tapisserie à trame couvrante</b><br><a href="../../examples/the-flock-through-the-pass/README.md">Le troupeau par la trouée</a></sub></td>
    <td align="center"><a href="../../examples/the-first-blossom/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="Relief céladon à fond perdu. Une branche épaisse et nervurée entre par le bas à gauche et s’achève sur une cassure. Une pousse plus fine s’incurve sous la cassure, dépasse de petits bourgeons et mène à une fleur pâle à cinq pétales en haut à droite."></a><br><sub><b>Relief céramique émaillé</b><br><a href="../../examples/the-first-blossom/README.md">La première fleur</a></sub></td>
    <td align="center"><a href="../../examples/the-house-above-the-ravine/showcase.jpg"><img src="../../assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="Une petite maison et un bouquet de sapins occupent le haut à gauche d’un paysage en marqueterie de bois. Des marches claires descendent vers un rebord surplombant une falaise sombre. Des bandes de bois rougeâtre et pâle, posées en biais, forment les pentes opposées et les crêtes lointaines."></a><br><sub><b>Marqueterie de bois</b><br><a href="../../examples/the-house-above-the-ravine/README.md">La maison au-dessus du ravin</a></sub></td>
    <td align="center"><a href="../../examples/magnolia-at-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="Sur un fond noir, une branche s’incurve depuis le bas à gauche, passe une petite fleur et s’ouvre en un large éventail de pétales de magnolia nacrés. Un cœur de fleur doré et trois pétales libres de plus en plus petits conduisent vers la droite."></a><br><sub><b>Incrustation de nacre sur laque</b><br><a href="../../examples/magnolia-at-midnight/README.md">Magnolia à minuit</a></sub></td>
  </tr>
</table>

### Traditions visuelles régionales

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-clouds-leave-a-passage/showcase.jpg"><img src="../../assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="Un paysage à l’encre avec un promeneur solitaire sur un pont étroit entre des montagnes noyées de brume"></a><br><sub><b>Peinture chinoise à l’encre</b><br><a href="../../examples/the-clouds-leave-a-passage/README.md">Les nuages laissent un passage</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="Une libellule rouge au-dessus d’une perle d’eau claire sur le bord replié d’une feuille de lotus bleu-vert"></a><br><sub><b>Peinture gongbi aux couleurs denses</b><br><a href="../../examples/the-lotus-leaf-lets-go/README.md">La feuille de lotus lâche prise</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/before-the-deer-crosses/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="Un cerf pâle et tacheté se tient de profil sur une étroite berge ocre à gauche. Son antérieur replié surplombe le courant vert qui monte. De petites formations rocheuses pointues interrompent le champ rouge usé."></a><br><sub><b>Peinture murale de Dunhuang</b><br><a href="../../examples/before-the-deer-crosses/README.md">Avant que le cerf ne traverse</a></sub></td>
    <td align="center"><a href="../../examples/the-first-ripe-berry/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="Peinture ukrainienne de Petrykivka en aplat sur ivoire chaud. Un oiseau bleu-vert se perche sur une branche montant du bas à gauche vers le haut à droite, sa longue queue effilée sous des fleurs roses. Son bec s’arrête juste avant une baie rouge suspendue à une tige courbe."></a><br><sub><b>Peinture décorative de Petrykivka</b><br><a href="../../examples/the-first-ripe-berry/README.md">La première baie mûre</a></sub></td>
    <td align="center"><a href="../../examples/the-vase-holds-the-spring/showcase.jpg"><img src="../../assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="Un paravent peint de pivoines roses, vermillon, bleu pâle et ocre rassemblées dans un vase de porcelaine bleu et blanc. Deux petits oiseaux se font face au-dessus d’un rocher bleu-vert, et des pétales détachés traversent les panneaux supérieurs."></a><br><sub><b>Minhwa coréen</b><br><a href="../../examples/the-vase-holds-the-spring/README.md">Le vase retient le printemps</a></sub></td>
    <td align="center"><a href="../../examples/the-falcon-crosses-the-court/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="Une miniature persane montrant un faucon passant au-dessus d’un bassin basculé, entre un fauconnier et une galerie"></a><br><sub><b>Miniature persane</b><br><a href="../../examples/the-falcon-crosses-the-court/README.md">Le faucon traverse la cour</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-river-remembers-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="Un grand poisson gond couvert de motifs se tournant vers un courant brun avec un banc de poissons plus petits"></a><br><sub><b>Peinture gond indienne</b><br><a href="../../examples/the-river-remembers-the-rain/README.md">La rivière se souvient de la pluie</a></sub></td>
    <td align="center"><a href="../../examples/when-the-balsas-bends/showcase.jpg"><img src="../../assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="Une rivière bleu-vert entre en bas à gauche, contourne des terrasses et des rochers fauves, puis s’éloigne entre des collines rousses et olive. De petits arbres ramifiés et des roseaux bordent les rives sur un papier ocre fibreux."></a><br><sub><b>Peinture mexicaine sur papier amate</b><br><a href="../../examples/when-the-balsas-bends/README.md">Quand le Balsas s’incurve</a></sub></td>
    <td align="center"><a href="../../examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="Deux feuillets de vélin en vis-à-vis aux bordures de lierre rouge et bleu. À gauche, une ville étoilée se dresse sous une rubrique latine. À droite, un lièvre prend appui de ses pattes sur une tige qui ploie et tire un O doré incliné hors d’une plage nue en forme de O dans une lettrine bleue."></a><br><sub><b>Enluminure de manuscrit médiéval occidental</b><br><a href="../../examples/the-hare-that-stole-the-moon/README.md">Le lièvre qui vola la lune</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-of-green-tara/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="Une peinture de style thangka tibétain représentant la Tara verte au-dessus d’un bassin de lotus et d’un jardin de montagne"></a><br><sub><b>Thangka tibétain</b><br><a href="../../examples/the-garden-of-green-tara/README.md">Le jardin de la Tara verte</a></sub></td>
  </tr>
</table>

### Composition graphique et mise en page

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/after-the-factory/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="Une affiche brutaliste d’usine en rouge et noir, avec de grandes lettres et une forme d’onde brutalement coupée"></a><br><sub><b>Affiche brutaliste</b><br><a href="../../examples/after-the-factory/README.md">Après l’usine</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/at-the-edge-of-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="Affiche Art déco de planétarium avec une façade à gradins sous une carte céleste en éventail"></a><br><sub><b>Art déco</b><br><a href="../../examples/at-the-edge-of-the-sky/README.md">Au bord du ciel</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/sound-in-space/showcase.jpg"><img src="../../assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="Affiche Bauhaus sur l’acoustique, avec des ondes rouges émises et de plus petites réflexions noires"></a><br><sub><b>Bauhaus</b><br><a href="../../examples/sound-in-space/README.md">Le son dans l’espace</a></sub></td>
    <td align="center"><a href="../../examples/read-the-city/showcase.jpg"><img src="../../assets/showcase-thumbs/read-the-city.jpg" width="176" alt="Une affiche de typographie suisse avec un grand titre noir et quatre bandes d’itinéraire rouges"></a><br><sub><b>Typographie suisse</b><br><a href="../../examples/read-the-city/README.md">Lire la ville</a></sub></td>
    <td align="center"><a href="../../examples/the-open-interval/showcase.jpg"><img src="../../assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="Une composition De Stijl en rouge, bleu, jaune, blanc et noir avec un intervalle blanc qui s’élargit"></a><br><sub><b>De Stijl</b><br><a href="../../examples/the-open-interval/README.md">L’intervalle ouvert</a></sub></td>
    <td align="center"><a href="../../examples/side-b/showcase.jpg"><img src="../../assets/showcase-thumbs/side-b.jpg" width="176" alt="Affiche Memphis avec un disque qui tourne, un fond violet, une étiquette de face B et un zigzag corail"></a><br><sub><b>Design Memphis</b><br><a href="../../examples/side-b/README.md">Face B</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-night-orchard/showcase.jpg"><img src="../../assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="Affiche botanique Art nouveau avec de longues branches de cactus et une fleur lumineuse à côté d’un lettrage ivoire"></a><br><sub><b>Art nouveau</b><br><a href="../../examples/the-night-orchard/README.md">Le verger nocturne</a></sub></td>
    <td align="center"><a href="../../examples/breath-between-bells/showcase.jpg"><img src="../../assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="Un lettrage outremer décroissant à partir de deux grandes capitales B séparées par un long intervalle"></a><br><sub><b>Affiche typographique</b><br><a href="../../examples/breath-between-bells/README.md">Un souffle entre deux cloches</a></sub></td>
    <td align="center"><a href="../../examples/room-for-a-pause/showcase.jpg"><img src="../../assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="Un symbole pause bleu minimaliste sur fond crème, avec un profil humain découpé en son centre"></a><br><sub><b>Design graphique minimaliste</b><br><a href="../../examples/room-for-a-pause/README.md">De la place pour une pause</a></sub></td>
    <td align="center"><a href="../../examples/the-still-point/showcase.jpg"><img src="../../assets/showcase-thumbs/the-still-point.jpg" width="176" alt="Une ouverture crème dans un champ ondulé de fines rayures bleues et orange"></a><br><sub><b>Op art</b><br><a href="../../examples/the-still-point/README.md">Le point immobile</a></sub></td>
  </tr>
</table>

### Jeu des personnages et illustration narrative

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-weight-of-the-bell/showcase.jpg"><img src="../../assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="Une scène de beffroi à l’encre, avec un sonneur arc-bouté sur la corde d’une cloche massive en volée"></a><br><sub><b>Encrage de bande dessinée</b><br><a href="../../examples/the-weight-of-the-bell/README.md">Le poids de la cloche</a></sub></td>
    <td align="center"><a href="../../examples/the-third-dancer/showcase.jpg"><img src="../../assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="Deux danseurs se donnent la main et projettent la silhouette d’un seul danseur plus grand sur le mur d’une salle de répétition"></a><br><sub><b>Illustration narrative en silhouettes</b><br><a href="../../examples/the-third-dancer/README.md">Le troisième danseur</a></sub></td>
    <td align="center"><a href="../../examples/an-island-for-two/showcase.jpg"><img src="../../assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="Une personne en ciré orange tend une pierre sèche à un petit chien hésitant"></a><br><sub><b>Illustration vectorielle plate</b><br><a href="../../examples/an-island-for-two/README.md">Une île pour deux</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/someone-left-the-light-running/showcase.jpg"><img src="../../assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="Intérieur de dépôt muet en noir et blanc. Un contrôleur en casquette se tient à gauche d’un tramway sombre aux fenêtres vides. La lampe d’inspection éclaire le bas du tablier avant, une roue et des empreintes de chaussures mouillées venant du bas à droite."></a><br><sub><b>Bande dessinée film noir</b><br><a href="../../examples/someone-left-the-light-running/README.md">Quelqu’un a laissé la lumière allumée</a></sub></td>
    <td align="center"><a href="../../examples/one-floor-too-high/showcase.jpg"><img src="../../assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="Un coursier avec un colis rouge devant la porte du haut aperçoit un habitant qui lui fait signe depuis l’étage inférieur"></a><br><sub><b>Bande dessinée ligne claire</b><br><a href="../../examples/one-floor-too-high/README.md">Un étage de trop</a></sub></td>
    <td align="center"><a href="../../examples/the-last-seat-on-the-branch/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="Une chouette ronde aux couleurs chaudes fait de la place sur une branche courbe à un petit oiseau bleu"></a><br><sub><b>Illustration géométrique d’album jeunesse</b><br><a href="../../examples/the-last-seat-on-the-branch/README.md">La dernière place sur la branche</a></sub></td>
    <td align="center"><a href="../../examples/the-city-on-mute/showcase.jpg"><img src="../../assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="Une clé rouge géante marquée d’un haut-parleur et d’une croix pèse sur une cloche dorée. Sous son appui gauche, une fissure sombre dans un toit s’ouvre en une brèche pâle et dentelée entre les deux moitiés d’un bâtiment bleu-vert."></a><br><sub><b>Illustration éditoriale métaphorique</b><br><a href="../../examples/the-city-on-mute/README.md">La ville en sourdine</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/public-consultation/showcase.jpg"><img src="../../assets/showcase-thumbs/public-consultation.jpg" width="176" alt="Un président de séance aux cheveux argentés sourit largement derrière une estrade de bois. Une enveloppe entre dans la fente de laiton, d’autres glissent dans une goulotte transparente, et une autre encore tombe dans une corbeille."></a><br><sub><b>Dessin de presse satirique</b><br><a href="../../examples/public-consultation/README.md">Consultation publique</a></sub></td>
    <td align="center"><a href="../../examples/the-dandelion-takes-off/showcase.jpg"><img src="../../assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="Un fantôme crème à l’ourlet lavande traînant agrippe une tige verte qui ploie au-dessus d’herbes couchées par le vent. Une aigrette de pissenlit s’élève vers le haut à droite et libère quelques graines pâles dans le ciel violet."></a><br><sub><b>Ombrage cel chibi</b><br><a href="../../examples/the-dandelion-takes-off/README.md">Le pissenlit s’envole</a></sub></td>
    <td align="center"><a href="../../examples/the-room-that-holds-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="Une vague bleue se lève dans un miroir au bout du couloir banal d’une pension de bord de mer"></a><br><sub><b>Illustration surréaliste</b><br><a href="../../examples/the-room-that-holds-the-tide/README.md">La chambre qui retient la marée</a></sub></td>
    <td align="center"><a href="../../examples/a-place-in-the-sun/showcase.jpg"><img src="../../assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="Trois cases muettes montrent un employé de café déplaçant une chaise au soleil pour un client qui revient"></a><br><sub><b>Bande dessinée muette</b><br><a href="../../examples/a-place-in-the-sun/README.md">Une place au soleil</a></sub></td>
  </tr>
</table>

### Modélisation spatiale et éclairage

<table>
  <tr>
    <td align="center"><a href="../../examples/a-window-in-a-pitcher/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="Un pichet transparent à demi rempli déforme la grille bleue de la fenêtre et concentre la lumière du soleil sur une surface de pierre"></a><br><sub><b>Rendu de la réfraction dans les matériaux transparents</b><br><a href="../../examples/a-window-in-a-pitcher/README.md">Une fenêtre dans un pichet</a></sub></td>
    <td align="center"><a href="../../examples/shelter-at-three-ten/showcase.jpg"><img src="../../assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="Un petit robot à roues s’abrite sous un auvent de boutique bleu, près d’un trottoir pluvieux et de la lumière chaude d’un lampadaire"></a><br><sub><b>Illustration 3D en lumière douce</b><br><a href="../../examples/shelter-at-three-ten/README.md">Abri à 03:10</a></sub></td>
    <td align="center"><a href="../../examples/the-after-hours-radio/showcase.jpg"><img src="../../assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="Un poste de radio de table en émail sombre, avec une grille de haut-parleur en métal perforé et un bouton d’accord argenté moleté"></a><br><sub><b>Nature morte produit photoréaliste</b><br><a href="../../examples/the-after-hours-radio/README.md">La radio des heures creuses</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-jar-wont-budge/showcase.jpg"><img src="../../assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="Une marionnette de raton laveur en pâte à modeler s’arc-boute des deux pattes contre un pot de confiture rouge sur un plan de travail de cuisine"></a><br><sub><b>Esthétique stop-motion en pâte à modeler</b><br><a href="../../examples/the-jar-wont-budge/README.md">Le bocal ne cède pas</a></sub></td>
    <td align="center"><a href="../../examples/the-glaciers-blue-door/showcase.jpg"><img src="../../assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="Un glacier bleu à facettes enjambant un torrent de fonte sous une grande arche naturelle"></a><br><sub><b>Low poly</b><br><a href="../../examples/the-glaciers-blue-door/README.md">La porte bleue du glacier</a></sub></td>
    <td align="center"><a href="../../examples/a-garden-on-three-levels/showcase.jpg"><img src="../../assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="Un jardin de toit isométrique sur trois niveaux, avec une citerne centrale, des marches, des canaux d’eau et des jardiniers"></a><br><sub><b>Illustration isométrique</b><br><a href="../../examples/a-garden-on-three-levels/README.md">Un jardin sur trois niveaux</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/last-stop-in-miniature/showcase.jpg"><img src="../../assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="Un tramway miniature éclairé près d’un abri vide, sur un socle de réseau ferroviaire bordé de bois, au crépuscule"></a><br><sub><b>Rendu de maquette miniature</b><br><a href="../../examples/last-stop-in-miniature/README.md">Terminus, en miniature</a></sub></td>
    <td align="center"><a href="../../examples/the-shape-of-a-note/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="Un violoncelle en fil de fer aux tables bombées cuivrées et aux éclisses bleues, avec le chevalet et les cordes mis en évidence"></a><br><sub><b>Rendu fil de fer</b><br><a href="../../examples/the-shape-of-a-note/README.md">La forme d’une note</a></sub></td>
    <td align="center"><a href="../../examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="../../assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="Deux câbles aériens croisent le soleil couchant en direction d’un auvent de cuivre nervuré. Une cabine verte suspendue fait face à une plateforme qui monte par un escalier vers une porte éclairée, des pylônes d’acier ajourés descendant dans les nuages."></a><br><sub><b>Rendu d’environnement de jeu modulaire</b><br><a href="../../examples/the-waystation-above-the-cloudline/README.md">La halte au-dessus des nuages</a></sub></td>
  </tr>
</table>

### Illustration scientifique et explication visuelle

<table>
  <tr>
    <td align="center"><a href="../../examples/the-lamp-that-folds-flat/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="Un plan d’ingénierie de deux panneaux de liseuse rabattables, avec des vues orthographiques alignées et trois positions cotées"></a><br><sub><b>Plan d’ingénierie</b><br><a href="../../examples/the-lamp-that-folds-flat/README.md">Folio de couchette</a></sub></td>
    <td align="center"><a href="../../examples/inside-the-last-lifeboat/showcase.jpg"><img src="../../assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="Un canot de sauvetage polaire orange cabré sur une houle bleue, en coupe pour révéler l’échelle d’embarquement, les sièges et le poste de barre"></a><br><sub><b>Vue en coupe</b><br><a href="../../examples/inside-the-last-lifeboat/README.md">Dans le dernier canot de sauvetage</a></sub></td>
    <td align="center"><a href="../../examples/how-much-evidence-fits/showcase.jpg"><img src="../../assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="Une courbe compare le classement par mots-clés et l’ajout d’un reclassement pour des budgets de 1, 2, 4 et 8 passages. À quatre passages, les nombres de réussites sont de 144 et 192 sur 240. Des barres appariées montrent des taux de réussite passant de 80 % à 85 % sur la recherche de faits, de 55 % à 80 % sur la paraphrase et de 45 % à 75 % sur les questions de comparaison. Un anneau répartit les 48 échecs après reclassement en 24 collisions de noms, 14 mauvaises éditions et 10 passages de référence absents du vivier de candidats."></a><br><sub><b>Figures de résultats scientifiques</b><br><a href="../../examples/how-much-evidence-fits/README.md">Combien de preuves tiennent ?</a></sub></td>
    <td align="center"><a href="../../examples/the-cold-ledger/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="Graphique financier corail intitulé Le grand livre du froid, avec une poire entière et une poire coupée au-dessus d’un graphique de six lignes. La perte budgétée de 80 k£ évolue de +90 k£ de ventes de fruits au comptant, +55 k£ de stockage sous contrat, −30 k£ d’électricité et +25 k£ de pertes évitées, pour atteindre un résultat d’exploitation réel de 60 k£. Une barre crème marque le premier passage à 10 k£ au-dessus de zéro. Trimestre d’hiver, chiffres illustratifs."></a><br><sub><b>Graphiques financiers et d’entreprise</b><br><a href="../../examples/the-cold-ledger/README.md">Le grand livre du froid</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-watershed-in-morning-light/showcase.jpg"><img src="../../assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="Carte du relief ombré de deux glaciers alpins, de la confluence de leurs eaux de fonte et d’une gorge en aval"></a><br><sub><b>Carte en relief ombré</b><br><a href="../../examples/a-watershed-in-morning-light/README.md">Le bassin versant du Serein</a></sub></td>
    <td align="center"><a href="../../examples/last-trains-through-the-bay/showcase.jpg"><img src="../../assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="Un plan ferroviaire de fin de nuit pour une baie imaginaire, avec quatre dessertes et une traversée commune à deux voies entre deux rives"></a><br><sub><b>Plan de réseau de transport</b><br><a href="../../examples/last-trains-through-the-bay/README.md">Le rail de nuit de Latchwater</a></sub></td>
    <td align="center"><a href="../../examples/the-lens-comes-apart/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="Lampe de signalisation portuaire en vue éclatée sur fond blanc. Une manivelle à poignée rouge s’approche du bâti turquoise par le bas à gauche. Une roue d’obturateur, une lentille de verre pâle et trois vis s’écartent vers la droite le long de guides pointillés."></a><br><sub><b>Vue éclatée d’assemblage</b><br><a href="../../examples/the-lens-comes-apart/README.md">La lentille se démonte</a></sub></td>
    <td align="center"><a href="../../examples/the-cistern-knows-when/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="Deux citernes en coupe sur un fond vert clair. À niveau bas, le flotteur de cuivre pend vers le bas, l’autre extrémité de son levier maintient un tampon sombre au-dessus d’une arrivée d’eau, et l’eau jaillit en arc. À niveau plein, le flotteur remonte, le levier pivote autour d’un axe fixe et le tampon obture l’arrivée."></a><br><sub><b>Schémas de mécanisme et de principe</b><br><a href="../../examples/the-cistern-knows-when/README.md">La citerne sait quand</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/who-gets-the-night-back/showcase.jpg"><img src="../../assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="Affiche de statistiques figuratives sur fond violet foncé. Chaque symbole représente dix lampadaires. Les lampes vert menthe projettent des faisceaux rayés vers le bas. Les lampes orange envoient des rayons vers le haut. Sur 120 lampadaires par quartier, North Hill en a converti 100, East Works 60 et Low Quay 80. Les chiffres sont illustratifs."></a><br><sub><b>Statistiques figuratives ISOTYPE</b><br><a href="../../examples/who-gets-the-night-back/README.md">À qui rend-on la nuit ?</a></sub></td>
    <td align="center"><a href="../../examples/the-hour-the-city-cooled/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="Un graphique annoté du refroidissement de deux sites urbains imaginaires, mettant en évidence les trois heures d’écart entre leurs premiers relevés sous 30 °C"></a><br><sub><b>Graphique de données narratif</b><br><a href="../../examples/the-hour-the-city-cooled/README.md">L’heure où la ville s’est rafraîchie</a></sub></td>
    <td align="center"><a href="../../examples/a-boat-from-one-sheet/showcase.jpg"><img src="../../assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="Des instructions pas à pas pour plier un bateau en papier, avec des repères de coins appariés et une coque terminée sur fond sombre"></a><br><sub><b>Schéma pas à pas</b><br><a href="../../examples/a-boat-from-one-sheet/README.md">Le bateau en papier</a></sub></td>
    <td align="center"><a href="../../examples/river-watch/showcase.jpg"><img src="../../assets/showcase-thumbs/river-watch.jpg" width="176" alt="Tableau de bord Veille fluviale comparant les hauteurs d’eau amont et aval, les fenêtres d’alerte et les relevés horaires"></a><br><sub><b>Design de tableau de bord de données</b><br><a href="../../examples/river-watch/README.md">Veille fluviale</a></sub></td>
  </tr>
</table>

### Contraintes de pixels et graphisme procédural

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="Un tramway de maintenance rouge rouille aux fenêtres ambrées, grue repliée, dans un faisceau de triage enneigé en pixel art"></a><br><sub><b>Pixel art</b><br><a href="../../examples/the-last-tram-beneath-the-snow/README.md">Avant la prise de poste</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/a-light-beyond-the-breakers/showcase.jpg"><img src="../../assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="Un phare et la mer tramés en deux couleurs, une vague déferlante interrompant un éventail de lumière"></a><br><sub><b>Tramage 1 bit</b><br><a href="../../examples/a-light-beyond-the-breakers/README.md">Une lumière au-delà des brisants</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/signal-through-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="ASCII art à chasse fixe d’un pylône radio s’élevant d’une silhouette urbaine nocturne à travers une pluie oblique"></a><br><sub><b>ASCII art</b><br><a href="../../examples/signal-through-the-rain/README.md">Signal à travers la pluie</a></sub></td>
    <td align="center"><a href="../../examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="Deux flots de petits oiseaux se séparent autour d’un beffroi au crépuscule et se rejoignent sur le ciel rose"></a><br><sub><b>Systèmes de particules et graphisme de nuées</b><br><a href="../../examples/the-flock-opens-around-the-tower/README.md">La volée s’ouvre autour de la tour</a></sub></td>
    <td align="center"><a href="../../examples/where-the-currents-almost-meet/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="De fines lignes de champ de flux cuivre et cyan s’incurvent autour d’une étroite poche centrale d’espace négatif sombre"></a><br><sub><b>Art génératif en champ de flux</b><br><a href="../../examples/where-the-currents-almost-meet/README.md">Étale de courant</a></sub></td>
    <td align="center"><a href="../../examples/the-coast-at-every-scale/showcase.jpg"><img src="../../assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="Une côte ocre fractale avec un large cap, une petite flèche recourbée, une cuvette de marée fermée et une mer sombre et calme"></a><br><sub><b>Graphisme fractal</b><br><a href="../../examples/the-coast-at-every-scale/README.md">La côte qui revient</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/every-landing-is-higher/showcase.jpg"><img src="../../assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="Un escalier de bibliothèque impossible dont quatre volées montantes ramènent à la même salle de lecture ambrée"></a><br><sub><b>Géométrie impossible</b><br><a href="../../examples/every-landing-is-higher/README.md">Après la fermeture</a></sub></td>
    <td align="center"><a href="../../examples/on-either-side-of-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="Un pavage imbriqué d’oiseaux de rivage et de poissons sur une transition diagonale entre le sable et l’eau"></a><br><sub><b>Pavage procédural</b><br><a href="../../examples/on-either-side-of-the-tide/README.md">La laisse de mer</a></sub></td>
    <td align="center"><a href="../../examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="Image originale en réaction–diffusion d’un salar en retrait, avec de rares îlots minéraux et une marge humide bleu-vert dense"></a><br><sub><b>Motifs de réaction–diffusion</b><br><a href="../../examples/after-the-salt-lake-withdrew/README.md">La dernière marge humide</a></sub></td>
    <td align="center"><a href="../../examples/the-bridge-under-moonlight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="Art du fil pâle, de clou à clou, représentant un pont de pierre au clair de lune, dont les fils réfléchis clairsemés enserrent un presque-cercle d’obscurité"></a><br><sub><b>Art du fil</b><br><a href="../../examples/the-bridge-under-moonlight/README.md">Le pont au clair de lune</a></sub></td>
  </tr>
</table>

## Styles

**101 fiches de style et guides de technique répartis en 10 familles.** Chaque style explique quelles caractéristiques visuelles installer, comment les dessiner et quoi vérifier dans l’image rendue. Les fiches de style peuvent être combinées.

<details>
<summary>Traits, lignes et grain (10)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Croquis au graphite](../../styles/graphite/STYLE.md) | Des valeurs de graphite douces et de fines hachures décrivent les inflexions progressives de la forme. |
| 2 | [Fusain](../../styles/charcoal/STYLE.md) | Des noirs poudreux forment de larges masses d’ombre, et des traits clairs sont enlevés dans le fusain. |
| 3 | [Crayon de couleur](../../styles/colored-pencil/STYLE.md) | Des traits de couleur superposés suivent la forme et laissent apparaître le grain du papier. |
| 4 | [Dessin à la plume](../../styles/pen-drawing/STYLE.md) | L’épaisseur variable du trait définit les contours, et des hachures directionnelles donnent du volume à la surface. |
| 5 | [Marqueur](../../styles/marker/STYLE.md) | De larges bandes tracées à la pointe biseautée décrivent les plans, avec des recouvrements plus sombres entre les passages. |
| 6 | [Pointillé](../../styles/stippling/STYLE.md) | Les ombres et les lumières naissent des variations d’espacement de chaque point. |
| 7 | [Crayon de cire](../../styles/crayon/STYLE.md) | Les traits cireux accrochent le grain saillant du papier, la couleur se densifiant là où la pression augmente. |
| 8 | [Dessin à la craie](../../styles/chalk-drawing/STYLE.md) | Le papier teinté fournit les demi-teintes, et la craie blanche détache les plans éclairés. |
| 9 | [Pointe d’argent](../../styles/silverpoint/STYLE.md) | De fines lignes d’argent sur un fond préparé construisent de délicates variations de valeur. |
| 10 | [Ligne continue](../../styles/continuous-line/STYLE.md) | Une seule ligne ininterrompue décrit le geste et revient sur elle-même pour marquer les recouvrements. |

</details>

<details>
<summary>Pigment, couches et modelé (10)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Aquarelle](../../styles/watercolor/STYLE.md) | Des lavis transparents, des réserves de blanc du papier et un mélange de bords nets et diffus. |
| 2 | [Gouache](../../styles/gouache/STYLE.md) | Une couleur mate et opaque regroupe lumière et ombre, avec des accents clairs peints par-dessus les passages plus sombres. |
| 3 | [Peinture acrylique](../../styles/acrylic/STYLE.md) | Des couches à séchage rapide permettent à la fois des glacis transparents et des reprises opaques et nettes. |
| 4 | [Peinture à l’huile / empâtement](../../styles/oil-impasto/STYLE.md) | Des touches chargées suivent la forme, et les crêtes de matière accrochent la lumière. |
| 5 | [Pastel à l’huile](../../styles/oil-pastel/STYLE.md) | Des couleurs grasses et épaisses se mêlent en traînant, avec des traits incisés grattés dans la surface. |
| 6 | [Pastel tendre](../../styles/soft-pastel/STYLE.md) | Des traits poudreux chauds et froids se juxtaposent et se fondent là où les formes tournent. |
| 7 | [Plume et lavis](../../styles/pen-wash/STYLE.md) | Les lignes d’encre fixent la structure, et des lavis translucides y répartissent la lumière et l’ombre. |
| 8 | [Tempera à l’œuf](../../styles/egg-tempera/STYLE.md) | De fines touches à séchage rapide construisent la forme par couches subtiles sur un fond clair. |
| 9 | [Fresque](../../styles/fresco/STYLE.md) | De larges formes se lisent à l’échelle du mur, les sections d’enduit peint se rejoignant le long des contours. |
| 10 | [Illustration à l’aérographe](../../styles/airbrush/STYLE.md) | La pulvérisation estompée crée des dégradés doux, des caches gardant certains bords nets. |

</details>

<details>
<summary>Séparations, plaques et impressions (9)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Impression en similigravure](../../styles/halftone/STYLE.md) | Les points sont disposés sur une trame régulière et varient de taille pour produire la lumière et l’ombre. |
| 2 | [Eau-forte](../../styles/etching/STYLE.md) | De fines lignes imprimées depuis les tailles mordues se croisent et s’épaississent pour former l’ombre. |
| 3 | [Cyanotype](../../styles/cyanotype/STYLE.md) | Des silhouettes pâles se détachent sur un fond bleu de Prusse, les bords s’adoucissant là où les objets se décollent du papier. |
| 4 | [Gravure sur bois](../../styles/woodcut/STYLE.md) | Des sillons blancs taillés découpent les aplats d’encre et suivent la forme. |
| 5 | [Riso](../../styles/riso/STYLE.md) | Des encres en ton direct distinctes se superposent pour créer des couleurs supplémentaires et conservent la texture de l’impression. |
| 6 | [Sérigraphie](../../styles/screenprint/STYLE.md) | Des aplats de tons directs se rencontrent sur des bords nets définis par le pochoir. |
| 7 | [Lithographie](../../styles/lithography/STYLE.md) | Des traits de crayon granuleux et des lavis de tusche fluides partagent la même surface imprimée. |
| 8 | [Manière noire sur cuivre](../../styles/mezzotint/STYLE.md) | Un fond noir velouté cède la place à une lumière lisse là où la plaque de cuivre est grattée et brunie. |
| 9 | [Monotype](../../styles/monotype/STYLE.md) | L’encre essuyée et poussée laisse de larges traces directionnelles en une seule impression. |

</details>

<details>
<summary>Pliages, assemblages et surfaces artisanales (10)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Papier découpé](../../styles/papercut/STYLE.md) | Les découpes et les ponts de papier intact forment une seule silhouette imbriquée. |
| 2 | [Collage de papier](../../styles/paper-collage/STYLE.md) | Des fragments de papier superposés montrent des bords coupés, déchirés et empilés qui contrastent. |
| 3 | [Sculpture de papier](../../styles/paper-sculpture/STYLE.md) | Les plis, les tranches apparentes et les ombres portées révèlent la profondeur du papier superposé. |
| 4 | [Broderie](../../styles/embroidery/STYLE.md) | Des rangées de points suivent la forme, et les fils superposés s’élèvent au-dessus de la surface. |
| 5 | [Mosaïque](../../styles/mosaic/STYLE.md) | Des rangées de tesselles épousent la forme, séparées par des joints visibles. |
| 6 | [Vitrail](../../styles/stained-glass/STYLE.md) | Les plombs tracent les contours entre les pièces de verre coloré translucide. |
| 7 | [Tapisserie à trame couvrante](../../styles/brocade-tapestry/STYLE.md) | Des fils supplémentaires répètent les motifs de brocart, et des trames distinctes forment les aplats de couleur de la tapisserie. |
| 8 | [Relief céramique émaillé](../../styles/ceramic-glaze-relief/STYLE.md) | L’émail s’accumule dans les creux et accroche la lumière sur les arêtes en relief. |
| 9 | [Marqueterie de bois](../../styles/wood-marquetry/STYLE.md) | Des pièces de placage affleurantes décrivent les plans par le contraste des sens du fil et des teintes. |
| 10 | [Incrustation de nacre sur laque](../../styles/mother-of-pearl-lacquer/STYLE.md) | Des incrustations de nacre irisée scintillent sur la laque polie et détachent petites formes et contours. |

</details>

<details>
<summary>Traditions visuelles régionales (10)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Peinture chinoise à l’encre](../../styles/chinese-ink/STYLE.md) | Les valeurs d’encre, le pinceau mouillé et sec et les réserves de papier installent la profondeur. |
| 2 | [Peinture gongbi aux couleurs denses](../../styles/gongbi/STYLE.md) | De fins contours définissent les formes et les recouvrements, la couleur riche se construisant en lavis superposés. |
| 3 | [Peinture murale de Dunhuang](../../styles/dunhuang-mural/STYLE.md) | Des compositions à l’échelle du mur et des couleurs minérales évoquent l’époque, l’usure et l’enduit à nu apparaissant dans les surfaces vieillies. |
| 4 | [Peinture décorative de Petrykivka](../../styles/petrykivka/STYLE.md) | Des gerbes ramifiées de fleurs, de feuilles et de baies se construisent par des traits modelés par la pression du pinceau. |
| 5 | [Minhwa coréen](../../styles/korean-minhwa/STYLE.md) | Des contours nets, des motifs emblématiques et des agencements ornementaux donnent aux sujets populaires leur rythme caractéristique. |
| 6 | [Miniature persane](../../styles/persian-miniature/STYLE.md) | Des cours basculées, une architecture étagée et de fins contours montrent plusieurs moments du récit à la fois. |
| 7 | [Peinture gond indienne](../../styles/gond-painting/STYLE.md) | Des rangées de points et de lignes remplissent les formes vivantes et guident le regard le long du corps. |
| 8 | [Peinture mexicaine sur papier amate](../../styles/amate-painting/STYLE.md) | Des figures fortement cernées, la couleur au pinceau et le papier d’écorce laissé nu façonnent les paysages et les récits du Guerrero. |
| 9 | [Enluminure de manuscrit médiéval occidental](../../styles/medieval-manuscript-illumination/STYLE.md) | Texte réglé, initiales ornées, feuille d’or et marges illustrées se partagent la page du manuscrit. |
| 10 | [Thangka tibétain](../../styles/tibetan-thangka/STYLE.md) | Les figures sacrées peintes sur toile respectent des proportions, des attributs et des emplacements établis. |

</details>

<details>
<summary>Composition graphique et mise en page (10)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Affiche brutaliste](../../styles/brutalist-poster/STYLE.md) | Un lettrage surdimensionné, des grilles apparentes et des recadrages abrupts donnent à l’affiche une hiérarchie visuelle brutale. |
| 2 | [Art déco](../../styles/art-deco/STYLE.md) | Des motifs en gradins et en rayons se répondent dans les silhouettes, les bordures et le lettrage. |
| 3 | [Bauhaus](../../styles/bauhaus/STYLE.md) | Caractères, formes géométriques et photographies se partagent la mise en page par des ruptures d’échelle et de position. |
| 4 | [Typographie suisse](../../styles/swiss-typography/STYLE.md) | Une mise en page asymétrique aligne l’information sur des colonnes et des lignes de base communes. |
| 5 | [De Stijl](../../styles/de-stijl/STYLE.md) | Des lignes horizontales et verticales encadrent des rectangles de couleur inégaux et des espaces libres. |
| 6 | [Design Memphis](../../styles/memphis-design/STYLE.md) | Des formes décentrées, des couleurs contrastées et des motifs ludiques donnent à la mise en page un rythme enjoué. |
| 7 | [Art nouveau](../../styles/art-nouveau/STYLE.md) | Des courbes organiques passent du sujet à la bordure et au lettrage. |
| 8 | [Affiche typographique](../../styles/typographic-poster/STYLE.md) | Le dessin des lettres, les retours à la ligne et les espacements font des mots l’image principale. |
| 9 | [Design graphique minimaliste](../../styles/minimalist-graphic-design/STYLE.md) | Un unique contraste visuel et des espaces généreux concentrent l’attention sur un seul message. |
| 10 | [Op art](../../styles/op-art/STYLE.md) | Des décalages locaux dans une trame répétée font paraître la surface plane bombée, en retrait ou en mouvement. |

</details>

<details>
<summary>Jeu des personnages et illustration narrative (11)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Encrage de bande dessinée](../../styles/comic-inking/STYLE.md) | Des lignes d’encre effilées, des noirs pleins et des blancs ménagés traduisent le poids et le mouvement. |
| 2 | [Illustration narrative en silhouettes](../../styles/silhouette-narrative/STYLE.md) | Des profils pleins, des points de contact et les vides entre les membres rendent l’action lisible. |
| 3 | [Illustration vectorielle plate](../../styles/flat-vector-illustration/STYLE.md) | Des aplats de couleur superposés et un espace négatif net décrivent les gestes et la profondeur. |
| 4 | [Bande dessinée film noir](../../styles/noir-comics/STYLE.md) | Des ombres monochromes profondes et une lumière sélective n’en révèlent que juste assez pour installer le suspense. |
| 5 | [Bande dessinée ligne claire](../../styles/ligne-claire/STYLE.md) | Des contours réguliers et des couleurs en aplat gardent personnages, accessoires et décors également lisibles. |
| 6 | [Illustration géométrique d’album jeunesse](../../styles/geometric-picture-book/STYLE.md) | Une petite famille de formes récurrentes garde les personnages reconnaissables d’une pose et d’une page à l’autre. |
| 7 | [Illustration éditoriale métaphorique](../../styles/editorial-metaphor/STYLE.md) | Une interaction inattendue entre des objets familiers rend visible un propos abstrait. |
| 8 | [Dessin de presse satirique](../../styles/caricature/STYLE.md) | L’exagération choisie d’un trait, d’une expression ou d’une pose rend le personnage et la satire lisibles. |
| 9 | [Ombrage cel chibi](../../styles/cel-shading/STYLE.md) | Des têtes surdimensionnées, des corps compacts et des aplats d’ombre nets donnent aux personnages un aspect chibi. |
| 10 | [Illustration surréaliste](../../styles/surreal-illustration/STYLE.md) | Un changement impossible d’échelle, d’identité ou d’espace est rendu crédible par une perspective et une lumière cohérentes. |
| 11 | [Bande dessinée muette](../../styles/wordless-sequential-art/STYLE.md) | Des accessoires récurrents et la direction des regards portent le récit visuellement d’une case à l’autre. |

</details>

<details>
<summary>Modélisation spatiale et éclairage (9)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Rendu de la réfraction dans les matériaux transparents](../../styles/transparent-refraction/STYLE.md) | Le décalage des détails de l’arrière-plan et les variations de teinte révèlent la forme et l’épaisseur d’un objet transparent. |
| 2 | [Illustration 3D en lumière douce](../../styles/soft-3d/STYLE.md) | De larges sources de lumière et des ombres de contact douces montrent comment les formes modelées se rejoignent. |
| 3 | [Nature morte produit photoréaliste](../../styles/product-still-life/STYLE.md) | Des reflets de studio maîtrisés définissent la finition, les chanfreins et le profil d’un produit. |
| 4 | [Esthétique stop-motion en pâte à modeler](../../styles/claymation/STYLE.md) | Des surfaces modelées à la main, des joints visibles et des points de contact écrasés évoquent des marionnettes en pâte à modeler. |
| 5 | [Low poly](../../styles/low-poly/STYLE.md) | Un faible nombre de faces définit la silhouette, la lumière séparant les facettes. |
| 6 | [Illustration isométrique](../../styles/isometric/STYLE.md) | Trois axes également raccourcis conservent des arêtes parallèles et une échelle constante à toute profondeur. |
| 7 | [Rendu de maquette miniature](../../styles/miniature-diorama/STYLE.md) | Un socle réel, des accessoires à petite échelle et une mise au point sélective font lire la scène comme une maquette. |
| 8 | [Rendu fil de fer](../../styles/wireframe-rendering/STYLE.md) | Les lignes du maillage, visibles, suivent la courbure de la surface et les variations de section. |
| 9 | [Rendu d’environnement de jeu modulaire](../../styles/modular-game-environment/STYLE.md) | Des éléments 3D réutilisables composent un espace parcourable, où repères, éclairage et variations de hauteur guident le cheminement. |

</details>

<details>
<summary>Illustration scientifique et explication visuelle (12)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Plan d’ingénierie](../../styles/blueprint/STYLE.md) | Des vues orthographiques alignées et des lignes de cote décrivent le même objet sous plusieurs directions. |
| 2 | [Vue en coupe](../../styles/cutaway-diagram/STYLE.md) | Une coupe choisie met au jour les passages internes et les contacts d’un objet assemblé. |
| 3 | [Figures de résultats scientifiques](../../styles/scientific-results-figures/STYLE.md) | Observations, estimations d’effet et incertitude figurent sur des échelles comparables, avec une unité d’analyse explicite. |
| 4 | [Graphiques financiers et d’entreprise](../../styles/financial-business-charts/STYLE.md) | Des mesures et des références homogènes rendent comparables le réalisé, le budget, les prévisions ou les facteurs d’évolution. |
| 5 | [Carte en relief ombré](../../styles/shaded-relief-map/STYLE.md) | L’éclairage d’une surface d’altitude rend lisibles les crêtes, les vallées et les bassins versants. |
| 6 | [Plan de réseau de transport](../../styles/transit-map/STYLE.md) | Des tracés simplifiés et des marques de correspondance distinctes facilitent le suivi d’une ligne de station en station. |
| 7 | [Vue éclatée d’assemblage](../../styles/exploded-assembly/STYLE.md) | Les pièces sont espacées le long de leurs axes de montage pour que leurs positions et leurs liaisons restent claires. |
| 8 | [Schémas de mécanisme et de principe](../../styles/mechanism-principle-diagrams/STYLE.md) | Flèches, contacts et chemins de signal montrent comment une entrée produit une réponse. |
| 9 | [Statistiques figuratives ISOTYPE](../../styles/isotype/STYLE.md) | Des pictogrammes répétés valent chacun la même quantité, définie par une légende d’unité. |
| 10 | [Graphique de données narratif](../../styles/data-story/STYLE.md) | Une suite de comparaisons annotées conduit le lecteur des données au constat. |
| 11 | [Schéma pas à pas](../../styles/step-by-step-diagram/STYLE.md) | Des vignettes successives montrent ce qu’il faut faire et l’aspect attendu de chaque étape une fois achevée. |
| 12 | [Design de tableau de bord de données](../../styles/data-dashboard/STYLE.md) | Valeurs courantes, références et tendances sont disposées pour une lecture et une comparaison rapides. |

</details>

<details>
<summary>Contraintes de pixels et graphisme procédural (10)</summary>

| # | Fiche de style | Traits visuels |
| ---: | --- | --- |
| 1 | [Pixel art](../../styles/pixel-art/STYLE.md) | Des groupes de couleurs placés à dessein sur une grille de pixels fixe construisent la silhouette et les détails. |
| 2 | [Tramage 1 bit](../../styles/one-bit-dither/STYLE.md) | Deux valeurs de pixel produisent des tons intermédiaires par des variations de densité en motifs. |
| 3 | [ASCII art](../../styles/ascii-art/STYLE.md) | Des caractères à chasse fixe créent l’ombrage et la direction par leur dessin et leur densité d’encre. |
| 4 | [Systèmes de particules et graphisme de nuées](../../styles/particle-flocking/STYLE.md) | De nombreuses petites particules s’alignent, se rassemblent et se divisent en grandes formes mouvantes. |
| 5 | [Art génératif en champ de flux](../../styles/flow-field/STYLE.md) | Des lignes courbes suivent un champ de directions et forment des courants, des tourbillons et des vides cohérents. |
| 6 | [Graphisme fractal](../../styles/fractal-art/STYLE.md) | Des formes engendrées par la même règle reviennent à différentes échelles. |
| 7 | [Géométrie impossible](../../styles/impossible-geometry/STYLE.md) | Des raccords localement plausibles créent une structure qui ne peut exister dans son ensemble. |
| 8 | [Pavage procédural](../../styles/voronoi/STYLE.md) | Des contours complémentaires, des tuiles de substitution ou des cellules de Voronoï couvrent le plan sans interstice. |
| 9 | [Motifs de réaction–diffusion](../../styles/reaction-diffusion/STYLE.md) | Des processus de diffusion couplés engendrent des taches, des bandes ramifiées ou des motifs labyrinthiques. |
| 10 | [Art du fil](../../styles/string-art/STYLE.md) | Des fils tendus entre des clous construisent des enveloppes courbes et des zones ombrées par superposition. |

</details>

[Toutes les fiches de style](../../references/style-library.md)

## Outils et techniques

**61 outils et techniques.** Votre agent peut combiner les outils selon l’œuvre et les fichiers dont vous avez besoin.

<details>
<summary>Construction de scène, caméras et éclairage (8)</summary>

| Outil | Ce qu’il fait |
| --- | --- |
| [Three.js](../../catalog/references/threejs.md) | Construire des scènes 3D dans le navigateur en JavaScript et comparer les angles de caméra. |
| [Babylon.js](../../catalog/references/babylonjs.md) | Construire des scènes 3D interactives avec des matériaux physiques et exporter les éléments pris en charge en GLB. |
| [Blender Python](../../catalog/references/blender.md) | Scripter la géométrie, les caméras, les matériaux et les lumières pour un rendu hors ligne. |
| [Mitsuba](../../catalog/references/mitsuba.md) | Calculer le transport de la lumière à travers le verre et les milieux diffusants. |
| [POV-Ray](../../catalog/references/pov-ray.md) | Rendre en lancer de rayons des scènes définies par géométrie analytique et solides booléens. |
| [OpenSCAD](../../catalog/references/openscad.md) | Définir des solides cotés par le code et exporter la géométrie pour des coupes ou des projections. |
| [FreeCAD](../../catalog/references/freecad.md) | Construire des pièces et des assemblages paramétriques à partir d’esquisses cotées. |
| [Zdog](../../catalog/references/zdog.md) | Construire des formes pseudo-3D arrondies à partir de tracés épais et de groupes en rotation. |

</details>

<details>
<summary>Traits, textures et graphisme procédural (15)</summary>

| Outil | Ce qu’il fait |
| --- | --- |
| [p5.js](../../catalog/references/p5js.md) | Générer des motifs et des animations à partir de croquis JavaScript. |
| [p5.brush](../../catalog/references/p5-brush.md) | Peindre des lavis d’aquarelle, des hachures et des traits de crayon avec des brosses WebGL2. |
| [Rough.js](../../catalog/references/roughjs.md) | Donner aux formes des contours croqués et des hachures. |
| [Canvas 2D](../../catalog/references/canvas2d.md) | Dessiner des traits et du pixel art directement sur un canvas de navigateur. |
| [canvas-sketch](../../catalog/references/canvas-sketch.md) | Maîtriser les dimensions d’impression, les graines aléatoires et le cadencement des images des croquis JavaScript. |
| [Pillow](../../catalog/references/pillow.md) | Dessiner des groupes de pixels, peindre des masques et composer des images matricielles en Python. |
| [NumPy](../../catalog/references/numpy.md) | Calculer le grain du papier, les champs de pigment et les masques sous forme de tableaux. |
| [Processing](../../catalog/references/processing.md) | Générer des images fixes ou des séquences d’images en mode Java. |
| [openFrameworks](../../catalog/references/openframeworks.md) | Dessiner des polylignes, des maillages et des graphismes GPU en C++. |
| [Cinder](../../catalog/references/cinder.md) | Construire des graphismes C++ avec une géométrie et des shaders OpenGL réutilisables. |
| [nannou](../../catalog/references/nannou.md) | Transformer des états de simulation en géométrie et capturer les images en Rust. |
| [GLSL/WebGL](../../catalog/references/glsl-webgl.md) | Générer des textures, des champs de distance et des matériaux avec des shaders de sommets et de fragments. |
| [WGSL/WebGPU](../../catalog/references/wgsl-webgpu.md) | Exécuter des calculs de champs sur GPU et générer des graphismes en plusieurs passes. |
| [regl](../../catalog/references/regl.md) | Utiliser des commandes de dessin JavaScript réutilisables pour répéter les tracés WebGL et mettre à jour les textures. |
| [SkSL](../../catalog/references/sksl.md) | Ajouter des effets de matériau et de pixel personnalisés dans Skia. |

</details>

<details>
<summary>Tracés, calques et œuvres éditables (14)</summary>

| Outil | Ce qu’il fait |
| --- | --- |
| [SVG](../../catalog/references/svg.md) | Garder les tracés vectoriels, les groupes et le texte vivant éditables. |
| [SVG.js](../../catalog/references/svgjs.md) | Créer et ajuster des éléments SVG un à un en JavaScript. |
| [svgwrite](../../catalog/references/svgwrite.md) | Écrire des tracés SVG, des symboles réutilisables et du texte à partir de données Python. |
| [drawsvg](../../catalog/references/drawsvg.md) | Construire des courbes vectorielles, des zones de rognage et des définitions réutilisables en Python. |
| [Paper.js](../../catalog/references/paperjs.md) | Modifier les poignées de Bézier et combiner les formes par opérations booléennes sur les tracés. |
| [Fabric.js](../../catalog/references/fabricjs.md) | Créer des objets déplaçables sur le canvas et enregistrer la scène éditable en JSON. |
| [Konva](../../catalog/references/konva.md) | Organiser les formes en calques sur le canvas et ajouter des poignées de sélection et de redimensionnement. |
| [Two.js](../../catalog/references/twojs.md) | Gérer les formes et les groupes 2D dans un seul arbre de scène pour SVG, Canvas ou WebGL. |
| [PixiJS](../../catalog/references/pixijs.md) | Organiser les sprites 2D en conteneurs et réutiliser les textures d’atlas. |
| [Luxor.jl](../../catalog/references/luxor.md) | Construire des tracés et des transformations 2D précis en Julia. |
| [Illustrator](../../catalog/references/illustrator.md) | Créer des tracés, des blocs de texte et des plans de travail éditables dans des fichiers AI natifs. |
| [Inkscape](../../catalog/references/inkscape.md) | Affiner les courbes SVG, les objets isolés et le texte. |
| [Aseprite](../../catalog/references/aseprite.md) | Retoucher des sprites avec une palette fixe, des calques et des images d’animation individuelles. |
| [Krita](../../catalog/references/krita.md) | Garder les peintures numériques éditables sous forme de documents matriciels en calques. |

</details>

<details>
<summary>Typographie, graphiques et diagrammes (19)</summary>

| Outil | Ce qu’il fait |
| --- | --- |
| [HTML/CSS](../../catalog/references/html-css.md) | Mettre en page des affiches et des pages avec du texte vivant et des images en calques. |
| [Typst](../../catalog/references/typst.md) | Composer des équations, des figures et des légendes sur plusieurs pages. |
| [TikZ/PGF](../../catalog/references/tikz.md) | Dessiner des diagrammes vectoriels ancrés dans des documents TeX. |
| [Asymptote](../../catalog/references/asymptote.md) | Tracer des courbes mathématiques, des figures géométriques et des étiquettes de formules à partir de coordonnées exactes. |
| [Matplotlib](../../catalog/references/matplotlib.md) | Créer des figures scientifiques statiques avec des axes et des annotations maîtrisés en Python. |
| [Seaborn](../../catalog/references/seaborn.md) | Montrer des distributions et comparer des groupes avec des graphiques statistiques et des facettes. |
| [R](../../catalog/references/r.md) | Calculer des statistiques et tracer des figures avec les graphiques de base de R. |
| [ggplot2](../../catalog/references/ggplot2.md) | Composer des graphiques R avec des marques, des échelles et des facettes en couches. |
| [Gnuplot](../../catalog/references/gnuplot.md) | Tracer des fonctions et des mesures avec des axes et des plages définis par script. |
| [D3](../../catalog/references/d3.md) | Lier les données à des marques pour des graphismes et des annotations sur mesure dans le navigateur. |
| [ECharts](../../catalog/references/echarts.md) | Construire des graphiques et des tableaux de bord dans le navigateur avec des légendes et des chronologies coordonnées. |
| [Plotly](../../catalog/references/plotly.md) | Créer des graphiques interactifs avec zoom, valeurs au survol et panneaux multiples. |
| [Bokeh](../../catalog/references/bokeh.md) | Relier les sélections entre des graphiques du navigateur qui partagent une même source de données. |
| [Observable Plot](../../catalog/references/observable-plot.md) | Composer des graphiques explicatifs à partir de marques, de facettes et de couches d’annotation. |
| [Vega](../../catalog/references/vega.md) | Spécifier le flux de données, les marques, les échelles et les interactions d’un graphique. |
| [Vega-Lite](../../catalog/references/vega-lite.md) | Décrire les couches, les comparaisons et les facettes d’un graphique par une spécification concise. |
| [Mermaid](../../catalog/references/mermaid.md) | Décrire des flux, des séquences et des transitions d’état en texte. |
| [Graphviz](../../catalog/references/graphviz.md) | Disposer automatiquement des graphes à partir de nœuds, d’arêtes et de contraintes. |
| [D2](../../catalog/references/d2.md) | Décrire des diagrammes d’architecture avec des conteneurs et des connexions nommés. |

</details>

<details>
<summary>Composition, rastérisation et export (5)</summary>

| Outil | Ce qu’il fait |
| --- | --- |
| [resvg](../../catalog/references/resvg.md) | Rendre un SVG rédigé à la main en PNG aux dimensions voulues. |
| [ImageMagick](../../catalog/references/imagemagick.md) | Recadrer, assembler et traiter des images matricielles et des couches alpha en ligne de commande. |
| [Cairo](../../catalog/references/cairo.md) | Réutiliser les tracés, les masques et les commandes de composition en PNG, SVG et PDF. |
| [Skia](../../catalog/references/skia.md) | Composer des tracés et des calques d’image avec des filtres, ou enregistrer les commandes pour les rejouer. |
| [GIMP](../../catalog/references/gimp.md) | Composer des zones sélectionnées avec des calques matriciels et des masques éditables. |

</details>

[Choix des outils et des techniques](../../references/tool-selection.md)

## Typographie

**31 ressources de polices, 25 familles, huit langues.** Le catalogue indique la couverture linguistique, les rôles de texte, les étiquettes de style et les associations suggérées.

<p align="center">
  <a href="../../assets/font-specimens.png"><img src="../../assets/font-specimens.png" width="1120" alt="Trois polices pour chacune des huit langues : chinois simplifié, japonais, coréen, arabe, anglais, français, espagnol et russe"></a>
</p>

[Guide des polices](../../fonts/README.md)

## Ressources

| Chemin | Contenu |
| --- | --- |
| [Documentation](../../docs/README.md) | Installation, visites guidées de la Vitrine, guide de l’Atelier et contrats techniques |
| [Point d’entrée du Skill](../../SKILL.md) | Flux de travail de dessin et références de méthode |
| [Flux de travail de dessin](../../references/workflow.md) | Du brief et des études de composition à la relecture indépendante et à la révision finale |
| [Index de la Vitrine](../../examples/README.md) | Images 2K, prompts, sources éditables et instructions de relance |
| [Exemples d’exécution](../../docs/execution-examples.md) | Commandes pour relancer les œuvres de la Vitrine et ouvrir une image terminée dans l’Atelier |
| [Guide de l’Atelier](../../docs/workbench-guide.md) | Édition des calques et des paramètres, notes, comparaison de versions et export |
| [Bibliothèque de styles](../../references/style-library.md) | Fiches de style et notes de technique |
| [Référence des outils](../../catalog/references/) | Outils de dessin et guides techniques |
| [Guide des polices](../../fonts/README.md) | Catalogue de polices et polices de l’Atelier |
| [Commandes d’exécution](../../runtime/README.md) | Exécuteur local, installation des dépendances et outils d’export |

[Licence Apache 2.0](../../LICENSE) · [Mentions relatives aux tiers](../../THIRD_PARTY_NOTICES.md)
