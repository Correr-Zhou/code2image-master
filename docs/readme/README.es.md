<h1 align="center">🖼️ Code2Image Master</h1>

<p align="center">
  <strong>Un potente conjunto de herramientas empaquetado como Skill que permite a los agentes de programación convertir tus ideas en obras editables.</strong>
</p>

<p align="center">
  <a href="#destacados">Destacados</a> ·
  <a href="#comunidad">Comunidad</a> ·
  <a href="#instalación">Instalación</a> ·
  <a href="#inicio-rápido">Inicio rápido</a> ·
  <a href="#banco-de-trabajo">Banco de trabajo</a> ·
  <a href="#galería">Galería</a> ·
  <a href="#estilos">Estilos</a> ·
  <a href="#herramientas-y-técnicas">Herramientas y técnicas</a> ·
  <a href="#tipografía">Tipografía</a> ·
  <a href="../../docs/README.md">Documentación</a>
</p>

<p align="center">
  <a href="../../README.md"><kbd>English</kbd></a>
  <a href="README.zh-CN.md"><kbd>简体中文</kbd></a>
  <a href="README.zh-Hant.md"><kbd>繁體中文</kbd></a>
  <a href="README.ja.md"><kbd>日本語</kbd></a>
  <a href="README.ko.md"><kbd>한국어</kbd></a>
  <a href="README.fr.md"><kbd>Français</kbd></a>
  <kbd><strong>Español</strong></kbd>
  <a href="README.ru.md"><kbd>Русский</kbd></a>
  <a href="README.ar.md"><kbd>العربية</kbd></a>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## Destacados

- **Admite 101 estilos, 61 herramientas y técnicas, y 31 fuentes en 8 idiomas.** Bellas artes, diseño gráfico, visualización científica y escenas 3D en un solo conjunto de herramientas.
- **Primero el boceto. Luego el acabado, ronda a ronda.** Agentes revisores independientes señalan los problemas de la obra renderizada, y el agente dibujante corrige, vuelve a renderizar y la presenta de nuevo.
- **Da forma a la imagen mediante el cálculo.** Prueba ángulos de cámara en 3D, resuelve poses con cinemática inversa y calcula oclusión, iluminación, apoyo, deformación, refracción y la forma de los líquidos.
- **Edita la obra en tu navegador.** Modifica textos, mueve capas, ajusta parámetros y fija notas directamente sobre el lienzo.



## Comunidad

Hecho con Code2Image Master por la comunidad:

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="../../assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="Una fotografía de cosmos y margaritas desbordando un muro blanco, redibujada debajo al pastel al óleo con la frase manuscrita Bloom where you are planted"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">La presentación de Easya en X</a>: fotografías redibujadas como postales al pastel al óleo, cada una con una frase manuscrita y un sello rojo. La publicación acumula <b>45K+</b> visualizaciones y <b>1K+</b> me gusta.
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="../../assets/community/sharedinventions-style-gallery.jpg" width="135" alt="La página Galería de estilos Code2Image, con una cuadrícula de imágenes de muestra de los estilos de la familia Marks, lines and grain"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">Galería de estilos Code2Image</a>: Shared Inventions despliega toda la biblioteca de estilos en una sola página, con una imagen de muestra para cada uno de los 101 estilos enlazada a la ficha de estilo de la que salió.
</td>
</tr>
</table>

¿Has dibujado algo con él? ¡Abre un pull request y añádelo aquí!

## Instalación

### Instalación con agentes

Pega esto en Codex o Claude Code. Cuando verifique la instalación, pasa directamente a [Inicio rápido](#inicio-rápido).

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>Instalación con NPX Skills</strong></summary>

La forma recomendada de instalar Code2Image Master por tu cuenta. Necesitarás Node.js 22 o posterior y npm.

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

The Skill lands in `.agents/skills/code2image-master`. Install its runtime dependencies from there.

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>Instalación manual</strong></summary>

Ejecuta estos comandos para descargar el repositorio e instalar sus dependencias. Necesitarás Git, Node.js 22 o posterior y npm.

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

Desde la raíz del repositorio, registra el Skill con el comando correspondiente a tu host.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

Comprueba la instalación consultando el estilo de grafito.

```sh
node scripts/c2i.mjs styles show graphite
```

[Guía de instalación](../../docs/installation.md)

</details>

## Inicio rápido

### Crear una imagen

Dale a tu agente de programación su primera escena para pintar pegando el prompt de abajo.

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### Reejecutar una obra de la Muestra

Cada obra de la Muestra incluye el código fuente y sus propias instrucciones de reejecución. Para reejecutar [Manos prestadas](../../examples/borrowed-hands/README.md), ejecuta estos comandos desde la raíz del repositorio.

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[Todos los casos de la Muestra](../../examples/README.md)

## Banco de trabajo

Pide a tu agente que abra una obra terminada en el banco de trabajo. En el navegador, selecciona el texto editable en Layers, deja notas de punto o de rectángulo y ajusta los parámetros de dibujo registrados. Haz clic en Update para regenerar la vista previa. Puedes comparar las versiones completadas y exportar la última como PNG o como paquete de código fuente.

<p align="center">
  <a href="../../assets/workbench-scientific-results.png"><img src="../../assets/workbench-scientific-results.png" width="1120" alt="Banco de trabajo de Code2Image Master en inglés, con el titular de una figura de resultados científicos seleccionado y sus propiedades de texto abiertas en Layers"></a>
</p>

[Abrir un ejemplo de la Muestra](../../docs/execution-examples.md#how-much-evidence-fits--%E5%A4%9A%E5%B0%91%E8%AF%81%E6%8D%AE%E6%89%8D%E5%A4%9F) · [Guía del banco de trabajo](../../docs/workbench-guide.md)

## Galería

**101 obras originales repartidas en diez familias de estilo.** Haz clic en cualquier imagen para ver el JPEG 2K, o en su título para ver el encargo original, el código fuente editable y los comandos de reejecución.

[Índice de la Muestra](../../examples/README.md) · [Biblioteca de estilos](../../references/style-library.md)

### Trazos, líneas y grano

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/borrowed-hands/showcase.jpg"><img src="../../assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="Dos restauradores de museo se pasan un hueso bajo el esqueleto suspendido de una ballena"></a><br><sub><b>Dibujo a grafito</b><br><a href="../../examples/borrowed-hands/README.md">Manos prestadas</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/after-the-curtain/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="Un tramoyista recoge una flor en un teatro vacío"></a><br><sub><b>Carboncillo</b><br><a href="../../examples/after-the-curtain/README.md">Cuando el telón calló</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-blue-the-sea-sent/showcase.jpg"><img src="../../assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="Vidrio marino de color cobalto entre dos rocas de una poza de marea"></a><br><sub><b>Lápiz de color</b><br><a href="../../examples/a-blue-the-sea-sent/README.md">Un azul que mandó el mar</a></sub></td>
    <td align="center"><a href="../../examples/spring-beneath-the-bridge/showcase.jpg"><img src="../../assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="Golondrinas bajo un puente ferroviario remachado"></a><br><sub><b>Dibujo a pluma</b><br><a href="../../examples/spring-beneath-the-bridge/README.md">Primavera bajo el puente</a></sub></td>
    <td align="center"><a href="../../examples/the-wind-through-the-coats/showcase.jpg"><img src="../../assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="Dos operarios de carretera se pasan una chaqueta naranja con viento"></a><br><sub><b>Marcador</b><br><a href="../../examples/the-wind-through-the-coats/README.md">El viento entre los abrigos</a></sub></td>
    <td align="center"><a href="../../examples/night-beneath-the-surface/showcase.jpg"><img src="../../assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="Una polilla alza el vuelo desde una piedra cubierta de liquen"></a><br><sub><b>Punteado</b><br><a href="../../examples/night-beneath-the-surface/README.md">La noche bajo la superficie</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="Un invernadero vacío visto desde la puerta. La nieve cubre el tejado a dos aguas alrededor de un cristal que falta en la parte superior izquierda. Una diagonal de oro pálido cruza tres macetas de terracota y dos plántulas verdes sobre un banco de trabajo, con ventisqueros de color gris azulado al otro lado del acristalamiento."></a><br><sub><b>Lápiz de cera</b><br><a href="../../examples/the-greenhouse-after-the-snow/README.md">El invernadero después de la nieve</a></sub></td>
    <td align="center"><a href="../../examples/a-constellation-in-cold-storage/showcase.jpg"><img src="../../assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="Una linterna ilumina nardos blancos en una cámara frigorífica a oscuras"></a><br><sub><b>Dibujo a tiza</b><br><a href="../../examples/a-constellation-in-cold-storage/README.md">Una constelación en la cámara frigorífica</a></sub></td>
    <td align="center"><a href="../../examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="../../assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="Una concha de nautilo seccionada apoyada en un pergamino, con algas secas desparramadas sobre el papel"></a><br><sub><b>Punta de plata</b><br><a href="../../examples/tides-in-a-trace-of-salt/README.md">Mareas en un rastro de sal</a></sub></td>
    <td align="center"><a href="../../examples/a-belated-embrace/showcase.jpg"><img src="../../assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="Dos personas se abrazan junto a una maleta y los tornos de una estación, trazadas con una sola línea continua"></a><br><sub><b>Línea continua</b><br><a href="../../examples/a-belated-embrace/README.md">Un abrazo tardío</a></sub></td>
  </tr>
</table>

### Pigmento, capas y modelado

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="Una garceta blanca alza el vuelo sobre terrazas de arroz inundadas entre la niebla de la mañana"></a><br><sub><b>Acuarela</b><br><a href="../../examples/the-rice-fields-hold-the-sky/README.md">Los arrozales sostienen el cielo</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/before-the-whiteout/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="A la derecha, unas píceas oscuras se alzan sobre una estrecha isla rocosa y se reflejan en el agua gris en calma. A la izquierda, una cresta tenue se adivina tras la nieve oblicua, por encima de una franja estrecha de luz azul pálido."></a><br><sub><b>Gouache</b><br><a href="../../examples/before-the-whiteout/README.md">Antes de la ventisca blanca</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-pool-in-winter/showcase.jpg"><img src="../../assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="Dos operarios recogen una corchera roja en una piscina vacía"></a><br><sub><b>Pintura acrílica</b><br><a href="../../examples/the-pool-in-winter/README.md">La piscina en invierno</a></sub></td>
    <td align="center"><a href="../../examples/a-bell-full-of-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="Una campana de bronce desgastada retiene agua de lluvia en su soporte de madera al amanecer"></a><br><sub><b>Pintura al óleo / empaste</b><br><a href="../../examples/a-bell-full-of-rain/README.md">Una campana llena de lluvia</a></sub></td>
    <td align="center"><a href="../../examples/the-windfall/showcase.jpg"><img src="../../assets/showcase-thumbs/the-windfall.jpg" width="176" alt="Naranjas sanguinas ruedan fuera de una caja reventada por una cuesta adoquinada"></a><br><sub><b>Pastel al óleo</b><br><a href="../../examples/the-windfall/README.md">El fruto caído</a></sub></td>
    <td align="center"><a href="../../examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="Un zorro se detiene donde la hierba de las dunas se encuentra con la última arena cálida del atardecer"></a><br><sub><b>Pastel blando</b><br><a href="../../examples/where-the-dunes-keep-the-day/README.md">Donde las dunas guardan el día</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-shadow-of-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="Un conserje barre flores mojadas bajo una escalera de piedra y su sombra"></a><br><sub><b>Pluma y aguada</b><br><a href="../../examples/the-shadow-of-the-stair/README.md">La sombra de la escalera</a></sub></td>
    <td align="center"><a href="../../examples/the-falcons-hood/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="Un aprendiz repara una capucha de cuero mientras un halcón observa desde su percha"></a><br><sub><b>Temple al huevo</b><br><a href="../../examples/the-falcons-hood/README.md">La capucha del halcón</a></sub></td>
    <td align="center"><a href="../../examples/the-orchard-on-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="Un trabajador vestido de terracota sujeta con una mano una rama cargada de fruta y baja un membrillo con la otra. Debajo, un trabajador vestido de azul y sentado lo recibe sobre un cesto de mimbre. Hileras de frutales y aldeas recorren las colinas del fondo."></a><br><sub><b>Fresco</b><br><a href="../../examples/the-orchard-on-the-stair/README.md">El huerto en la escalera</a></sub></td>
    <td align="center"><a href="../../examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="Un caballo de carrusel brillante bajo una hilera de luces que se pierde en la oscuridad"></a><br><sub><b>Ilustración con aerógrafo</b><br><a href="../../examples/the-last-turn-of-the-carousel/README.md">La última vuelta del carrusel</a></sub></td>
  </tr>
</table>

### Separaciones, planchas e impresiones

<table>
  <tr>
    <td align="center"><a href="../../examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="../../assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="Tres ciclistas de pista en una curva peraltada cubierta, impresos en semitono monocromo"></a><br><sub><b>Impresión en semitonos</b><br><a href="../../examples/the-velodrome-holds-its-breath/README.md">El velódromo contiene el aliento</a></sub></td>
    <td align="center"><a href="../../examples/the-winter-conservatory/showcase.jpg"><img src="../../assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="Una palmera se extiende sobre el pasillo de un jardín de invierno de hierro y cristal"></a><br><sub><b>Aguafuerte</b><br><a href="../../examples/the-winter-conservatory/README.md">El jardín de invierno</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-in-negative/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="Una rama de ginkgo partida, con hojas translúcidas superpuestas en azul y blanco papel"></a><br><sub><b>Cianotipia</b><br><a href="../../examples/the-garden-in-negative/README.md">El jardín en negativo</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-sail-comes-down/showcase.jpg"><img src="../../assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="Dos tripulantes arrían una vela hinchada por el viento en un barco pesquero amarrado"></a><br><sub><b>Xilografía</b><br><a href="../../examples/the-sail-comes-down/README.md">La vela desciende</a></sub></td>
    <td align="center"><a href="../../examples/night-garden/showcase.jpg"><img src="../../assets/showcase-thumbs/night-garden.jpg" width="240" alt="Cartel de Jardín nocturno en índigo y bermellón, con una polilla libando en una flor"></a><br><sub><b>Riso</b><br><a href="../../examples/night-garden/README.md">Jardín nocturno</a></sub></td>
    <td align="center"><a href="../../examples/the-umbrella-crossing/showcase.jpg"><img src="../../assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="Paraguas rojos y amarillos entre peatones en un paso de cebra empapado por la lluvia"></a><br><sub><b>Serigrafía</b><br><a href="../../examples/the-umbrella-crossing/README.md">El cruce de los paraguas</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-field-before-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="Tres caballos se giran hacia una abertura en un muro de piedra seca antes de la nieve"></a><br><sub><b>Litografía</b><br><a href="../../examples/the-field-before-snow/README.md">El prado antes de la nieve</a></sub></td>
    <td align="center"><a href="../../examples/the-watchmakers-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="Un reloj de bolsillo abierto, un engranaje suelto y un paño negro bajo una luz tenue"></a><br><sub><b>Mezzotinta sobre cobre</b><br><a href="../../examples/the-watchmakers-midnight/README.md">La medianoche del relojero</a></sub></td>
    <td align="center"><a href="../../examples/the-tide-erases-the-path/showcase.jpg"><img src="../../assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="Un rastro de huellas que se desvanece bajo el borde de la marea que sube"></a><br><sub><b>Monotipia</b><br><a href="../../examples/the-tide-erases-the-path/README.md">La marea borra el camino</a></sub></td>
  </tr>
</table>

### Pliegues, ensamblaje y superficies artesanales

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-hares-between-the-rows/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="Dos liebres oscuras recortadas en papel, una agazapada y otra saltando entre surcos invernales claros"></a><br><sub><b>Papel recortado</b><br><a href="../../examples/the-hares-between-the-rows/README.md">Las liebres entre los surcos</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lost-mitten/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="Un niño alcanza una manopla de color vivo en una lavandería empapada por la lluvia"></a><br><sub><b>Collage de papel</b><br><a href="../../examples/the-lost-mitten/README.md">La manopla perdida</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-gorge-opens/showcase.jpg"><img src="../../assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="Una pasarela de papel rojo cruza un río entre orillas de papel plegado"></a><br><sub><b>Escultura de papel</b><br><a href="../../examples/the-gorge-opens/README.md">El desfiladero se abre</a></sub></td>
    <td align="center"><a href="../../examples/the-kingfishers-wake/showcase.jpg"><img src="../../assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="Un martín pescador bordado en azul y naranja se alza sobre las ondas con un pez plateado en el pico"></a><br><sub><b>Bordado</b><br><a href="../../examples/the-kingfishers-wake/README.md">La estela del martín pescador</a></sub></td>
    <td align="center"><a href="../../examples/where-the-current-splits/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="Mosaico a sangre de dos peces curvados de cola bifurcada que se separan en torno a una piedra gris y color ciruela, rodeados de largas hiladas de teselas verdes y azules."></a><br><sub><b>Mosaico</b><br><a href="../../examples/where-the-current-splits/README.md">Donde la corriente se divide</a></sub></td>
    <td align="center"><a href="../../examples/a-window-for-returning/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="Una marina de vidriera a contraluz ocupa todo el encuadre. Un velero de casco rojo, a la izquierda del centro, avanza hacia la derecha entre amplias olas de color verde azulado, rumbo a un pequeño faro rodeado de vidrios ámbar y violeta."></a><br><sub><b>Vidriera</b><br><a href="../../examples/a-window-for-returning/README.md">Una ventana para volver</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-flock-through-the-pass/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="Un tapiz colgante de ovejas que se dispersan desde un hueco entre cipreses"></a><br><sub><b>Tapiz de trama vista</b><br><a href="../../examples/the-flock-through-the-pass/README.md">El rebaño por el paso</a></sub></td>
    <td align="center"><a href="../../examples/the-first-blossom/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="Relieve en celadón a sangre. Una rama gruesa y nervada entra por la parte inferior izquierda y termina en una punta rota. Un brote más fino se curva bajo la rotura, pasa junto a unos pequeños capullos y llega a una flor pálida de cinco pétalos en la parte superior derecha."></a><br><sub><b>Relieve cerámico esmaltado</b><br><a href="../../examples/the-first-blossom/README.md">La primera flor</a></sub></td>
    <td align="center"><a href="../../examples/the-house-above-the-ravine/showcase.jpg"><img src="../../assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="Una casita y un grupo de abetos ocupan la parte superior izquierda de un paisaje de marquetería. Unos peldaños claros descienden hasta el borde de un acantilado oscuro. Tiras inclinadas de madera rojiza y clara forman las laderas de enfrente y las crestas lejanas."></a><br><sub><b>Marquetería de madera</b><br><a href="../../examples/the-house-above-the-ravine/README.md">La casa sobre el barranco</a></sub></td>
    <td align="center"><a href="../../examples/magnolia-at-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="Sobre un fondo negro, una rama entra curvándose por la parte inferior izquierda, pasa junto a una flor pequeña y llega a un gran abanico de pétalos nacarados de magnolia. Un centro floral dorado y tres pétalos sueltos, cada vez más pequeños, conducen la mirada hacia la derecha."></a><br><sub><b>Incrustación de nácar en laca</b><br><a href="../../examples/magnolia-at-midnight/README.md">Magnolia a medianoche</a></sub></td>
  </tr>
</table>

### Tradiciones visuales regionales

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-clouds-leave-a-passage/showcase.jpg"><img src="../../assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="Un paisaje a la tinta con un caminante solitario sobre un puente estrecho entre montañas llenas de niebla"></a><br><sub><b>Pintura china a la tinta</b><br><a href="../../examples/the-clouds-leave-a-passage/README.md">Las nubes dejan un paso</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="Una libélula roja sobre una gota transparente en el borde plegado de una hoja de loto verde azulada"></a><br><sub><b>Pintura gongbi de color intenso</b><br><a href="../../examples/the-lotus-leaf-lets-go/README.md">La hoja de loto cede</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/before-the-deer-crosses/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="Un ciervo pálido y moteado aparece de perfil sobre una estrecha orilla ocre a la izquierda. Su pata delantera flexionada queda suspendida sobre la corriente verde que sube. Pequeñas formaciones rocosas puntiagudas interrumpen el campo rojo desgastado."></a><br><sub><b>Pintura mural de Dunhuang</b><br><a href="../../examples/before-the-deer-crosses/README.md">Antes de que el ciervo cruce</a></sub></td>
    <td align="center"><a href="../../examples/the-first-ripe-berry/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="Pintura plana ucraniana de Petrykivka sobre marfil cálido. Un pájaro verde azulado se posa en una rama que asciende de abajo a la izquierda hacia arriba a la derecha, con su larga cola afilada bajo unas flores rosas. Su pico se detiene justo antes de una baya roja que cuelga de un tallo curvado."></a><br><sub><b>Pintura decorativa de Petrykivka</b><br><a href="../../examples/the-first-ripe-berry/README.md">La primera baya madura</a></sub></td>
    <td align="center"><a href="../../examples/the-vase-holds-the-spring/showcase.jpg"><img src="../../assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="Un biombo pintado con peonías rosas, bermellón, azul pálido y ocre reunidas en un jarrón de porcelana azul y blanca. Dos pájaros pequeños se miran por encima de una roca verde azulada y unos pétalos sueltos cruzan los paneles superiores."></a><br><sub><b>Minhwa coreano</b><br><a href="../../examples/the-vase-holds-the-spring/README.md">El jarrón contiene la primavera</a></sub></td>
    <td align="center"><a href="../../examples/the-falcon-crosses-the-court/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="Una miniatura persa de un halcón que cruza por encima de un estanque inclinado entre su cuidador y una galería"></a><br><sub><b>Miniatura persa</b><br><a href="../../examples/the-falcon-crosses-the-court/README.md">El halcón cruza el patio</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-river-remembers-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="Un gran pez gond con patrones ornamentales se gira hacia una corriente marrón junto a un banco de peces más pequeños"></a><br><sub><b>Pintura gond de la India</b><br><a href="../../examples/the-river-remembers-the-rain/README.md">El río recuerda la lluvia</a></sub></td>
    <td align="center"><a href="../../examples/when-the-balsas-bends/showcase.jpg"><img src="../../assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="Un río verde azulado entra por la parte inferior izquierda, rodea terrazas y rocas leonadas y se aleja entre colinas pardas y oliva. Pequeños árboles ramificados y cañas bordean las orillas sobre un papel ocre y fibroso."></a><br><sub><b>Pintura mexicana sobre papel amate</b><br><a href="../../examples/when-the-balsas-bends/README.md">Cuando el Balsas se curva</a></sub></td>
    <td align="center"><a href="../../examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="Dos hojas de vitela enfrentadas con orlas de hiedra roja y azul. A la izquierda, una ciudad estrellada se alza bajo una rúbrica en latín. A la derecha, una liebre apoya las patas en un tallo que se dobla y arranca una O dorada inclinada del hueco con forma de O que deja en un panel de inicial azul."></a><br><sub><b>Iluminación de manuscritos medievales occidentales</b><br><a href="../../examples/the-hare-that-stole-the-moon/README.md">La liebre que robó la luna</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-of-green-tara/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="Una pintura de estilo thangka tibetano de la Tara Verde sobre un estanque de lotos y un jardín de montaña"></a><br><sub><b>Thangka tibetano</b><br><a href="../../examples/the-garden-of-green-tara/README.md">El jardín de la Tara Verde</a></sub></td>
  </tr>
</table>

### Composición gráfica y maquetación

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/after-the-factory/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="Un cartel brutalista de fábrica en rojo y negro con letras de gran tamaño y una forma de onda cortada de golpe"></a><br><sub><b>Cartel brutalista</b><br><a href="../../examples/after-the-factory/README.md">Después de la fábrica</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/at-the-edge-of-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="Cartel art déco de planetario con una fachada escalonada bajo una carta celeste en forma de abanico"></a><br><sub><b>Art déco</b><br><a href="../../examples/at-the-edge-of-the-sky/README.md">Al borde del cielo</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/sound-in-space/showcase.jpg"><img src="../../assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="Cartel Bauhaus sobre acústica con ondas rojas salientes y reflejos negros más pequeños"></a><br><sub><b>Bauhaus</b><br><a href="../../examples/sound-in-space/README.md">Sonido en el espacio</a></sub></td>
    <td align="center"><a href="../../examples/read-the-city/showcase.jpg"><img src="../../assets/showcase-thumbs/read-the-city.jpg" width="176" alt="Un cartel de tipografía suiza con un gran titular negro y cuatro bandas rojas de recorrido"></a><br><sub><b>Tipografía suiza</b><br><a href="../../examples/read-the-city/README.md">Lee la ciudad</a></sub></td>
    <td align="center"><a href="../../examples/the-open-interval/showcase.jpg"><img src="../../assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="Una composición De Stijl en rojo, azul, amarillo, blanco y negro con un intervalo blanco que se ensancha"></a><br><sub><b>De Stijl</b><br><a href="../../examples/the-open-interval/README.md">El intervalo abierto</a></sub></td>
    <td align="center"><a href="../../examples/side-b/showcase.jpg"><img src="../../assets/showcase-thumbs/side-b.jpg" width="176" alt="Cartel Memphis con un disco girando, fondo violeta, etiqueta de cara B y un zigzag coral"></a><br><sub><b>Diseño Memphis</b><br><a href="../../examples/side-b/README.md">Cara B</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-night-orchard/showcase.jpg"><img src="../../assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="Cartel botánico art nouveau con ramas de cactus de curvas amplias y una flor luminosa junto a una rotulación en marfil"></a><br><sub><b>Art nouveau</b><br><a href="../../examples/the-night-orchard/README.md">El huerto nocturno</a></sub></td>
    <td align="center"><a href="../../examples/breath-between-bells/showcase.jpg"><img src="../../assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="Rotulación en azul ultramar que decrece a partir de dos grandes letras B mayúsculas separadas por un largo intervalo"></a><br><sub><b>Cartel tipográfico</b><br><a href="../../examples/breath-between-bells/README.md">Aliento entre campanas</a></sub></td>
    <td align="center"><a href="../../examples/room-for-a-pause/showcase.jpg"><img src="../../assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="Un símbolo de pausa azul minimalista sobre crema, con un perfil humano recortado en el centro"></a><br><sub><b>Diseño gráfico minimalista</b><br><a href="../../examples/room-for-a-pause/README.md">Sitio para una pausa</a></sub></td>
    <td align="center"><a href="../../examples/the-still-point/showcase.jpg"><img src="../../assets/showcase-thumbs/the-still-point.jpg" width="176" alt="Una abertura color crema en un campo ondulado de finas franjas azules y naranjas"></a><br><sub><b>Op art</b><br><a href="../../examples/the-still-point/README.md">El punto inmóvil</a></sub></td>
  </tr>
</table>

### Interpretación de personajes e ilustración narrativa

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-weight-of-the-bell/showcase.jpg"><img src="../../assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="Una escena entintada de campanario con un campanero afianzado contra la cuerda de una enorme campana en movimiento"></a><br><sub><b>Entintado de cómic</b><br><a href="../../examples/the-weight-of-the-bell/README.md">El peso de la campana</a></sub></td>
    <td align="center"><a href="../../examples/the-third-dancer/showcase.jpg"><img src="../../assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="Dos bailarines se dan la mano y proyectan la silueta de un único bailarín más grande sobre la pared de una sala de ensayo"></a><br><sub><b>Ilustración narrativa en silueta</b><br><a href="../../examples/the-third-dancer/README.md">El tercer bailarín</a></sub></td>
    <td align="center"><a href="../../examples/an-island-for-two/showcase.jpg"><img src="../../assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="Una persona con impermeable naranja ofrece una piedra seca donde pisar a un perro pequeño que duda"></a><br><sub><b>Ilustración vectorial plana</b><br><a href="../../examples/an-island-for-two/README.md">Una isla para dos</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/someone-left-the-light-running/showcase.jpg"><img src="../../assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="Interior de cochera en blanco y negro, sin palabras. Un inspector con gorra de plato está de pie a la izquierda de un tranvía oscuro de ventanas vacías. La lámpara de inspección ilumina el faldón delantero inferior, una rueda y unas huellas de zapato mojadas que se acercan desde la parte inferior derecha."></a><br><sub><b>Cómic film noir</b><br><a href="../../examples/someone-left-the-light-running/README.md">Alguien dejó la luz encendida</a></sub></td>
    <td align="center"><a href="../../examples/one-floor-too-high/showcase.jpg"><img src="../../assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="Un repartidor con un paquete rojo ante la puerta de arriba se percata de un vecino que le hace señas desde abajo"></a><br><sub><b>Cómic de línea clara</b><br><a href="../../examples/one-floor-too-high/README.md">Un piso de más</a></sub></td>
    <td align="center"><a href="../../examples/the-last-seat-on-the-branch/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="Un búho redondo de colores cálidos hace sitio en una rama curvada a un pajarito azul"></a><br><sub><b>Ilustración geométrica para álbum ilustrado</b><br><a href="../../examples/the-last-seat-on-the-branch/README.md">El último sitio en la rama</a></sub></td>
    <td align="center"><a href="../../examples/the-city-on-mute/showcase.jpg"><img src="../../assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="Una tecla roja gigante marcada con un altavoz y una cruz presiona una campana dorada. Bajo su apoyo izquierdo, una grieta oscura en el tejado se abre en una brecha pálida y dentada entre las dos mitades de un edificio verde azulado."></a><br><sub><b>Ilustración editorial metafórica</b><br><a href="../../examples/the-city-on-mute/README.md">La ciudad en silencio</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/public-consultation/showcase.jpg"><img src="../../assets/showcase-thumbs/public-consultation.jpg" width="176" alt="Un presidente de pelo cano sonríe con suficiencia tras un estrado de madera. Un sobre entra por la ranura de latón, otros se deslizan por un conducto transparente y otro cae en una papelera."></a><br><sub><b>Viñeta satírica</b><br><a href="../../examples/public-consultation/README.md">Consulta pública</a></sub></td>
    <td align="center"><a href="../../examples/the-dandelion-takes-off/showcase.jpg"><img src="../../assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="Un fantasma color crema con el borde lavanda flotando tras de sí se agarra a un tallo verde curvado por encima de la hierba doblada por el viento. Una cabezuela de diente de león se eleva hacia la parte superior derecha y suelta unas cuantas semillas pálidas en el cielo violeta."></a><br><sub><b>Sombreado cel estilo chibi</b><br><a href="../../examples/the-dandelion-takes-off/README.md">El diente de león despega</a></sub></td>
    <td align="center"><a href="../../examples/the-room-that-holds-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="Una ola azul que crece aparece dentro de un espejo al fondo del pasillo de una pensión costera cualquiera"></a><br><sub><b>Ilustración surrealista</b><br><a href="../../examples/the-room-that-holds-the-tide/README.md">La habitación que guarda la marea</a></sub></td>
    <td align="center"><a href="../../examples/a-place-in-the-sun/showcase.jpg"><img src="../../assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="Tres viñetas sin palabras muestran a un camarero que mueve una silla hacia el sol para un cliente que vuelve"></a><br><sub><b>Narrativa gráfica sin palabras</b><br><a href="../../examples/a-place-in-the-sun/README.md">Un lugar al sol</a></sub></td>
  </tr>
</table>

### Modelado espacial e iluminación

<table>
  <tr>
    <td align="center"><a href="../../examples/a-window-in-a-pitcher/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="Una jarra transparente medio llena curva la reja azul de la ventana y concentra la luz del sol sobre una superficie de piedra"></a><br><sub><b>Renderizado de la refracción en materiales transparentes</b><br><a href="../../examples/a-window-in-a-pitcher/README.md">Una ventana en la jarra</a></sub></td>
    <td align="center"><a href="../../examples/shelter-at-three-ten/showcase.jpg"><img src="../../assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="Un pequeño robot con ruedas se resguarda bajo el toldo azul de una tienda, junto a una acera lluviosa y la luz cálida de una farola"></a><br><sub><b>Ilustración 3D con luz suave</b><br><a href="../../examples/shelter-at-three-ten/README.md">Refugio a las 03:10</a></sub></td>
    <td align="center"><a href="../../examples/the-after-hours-radio/showcase.jpg"><img src="../../assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="Una radio de sobremesa de esmalte oscuro con rejilla metálica perforada y dial de sintonía plateado moleteado"></a><br><sub><b>Bodegón de producto fotorrealista</b><br><a href="../../examples/the-after-hours-radio/README.md">La radio de madrugada</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-jar-wont-budge/showcase.jpg"><img src="../../assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="Una marioneta de plastilina con forma de mapache se apoya con ambas patas en un tarro de mermelada rojo sobre la encimera de una cocina"></a><br><sub><b>Estética de stop-motion en plastilina</b><br><a href="../../examples/the-jar-wont-budge/README.md">El tarro no cede</a></sub></td>
    <td align="center"><a href="../../examples/the-glaciers-blue-door/showcase.jpg"><img src="../../assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="Un glaciar azul facetado que salva un arroyo de deshielo bajo un gran arco natural"></a><br><sub><b>Low poly</b><br><a href="../../examples/the-glaciers-blue-door/README.md">La puerta azul del glaciar</a></sub></td>
    <td align="center"><a href="../../examples/a-garden-on-three-levels/showcase.jpg"><img src="../../assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="Un jardín isométrico de azotea en tres niveles con un aljibe central, escalones, canales de agua y jardineros"></a><br><sub><b>Ilustración isométrica</b><br><a href="../../examples/a-garden-on-three-levels/README.md">Un jardín en tres niveles</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/last-stop-in-miniature/showcase.jpg"><img src="../../assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="Un tranvía en miniatura iluminado junto a una marquesina vacía sobre una maqueta ferroviaria con borde de madera, al anochecer"></a><br><sub><b>Renderizado de maquetas</b><br><a href="../../examples/last-stop-in-miniature/README.md">Última parada, en miniatura</a></sub></td>
    <td align="center"><a href="../../examples/the-shape-of-a-note/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="Un violonchelo alámbrico con tapas curvadas de color cobre, aros azules y el puente y las cuerdas resaltados"></a><br><sub><b>Renderizado alámbrico</b><br><a href="../../examples/the-shape-of-a-note/README.md">La forma de una nota</a></sub></td>
    <td align="center"><a href="../../examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="../../assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="Dos cables aéreos cruzan el sol poniente hacia una cubierta de cobre nervada. Una cabina verde suspendida mira hacia una plataforma que asciende por escaleras hasta una puerta iluminada, con caballetes de acero abiertos que descienden entre las nubes."></a><br><sub><b>Renderizado de entornos de videojuego modulares</b><br><a href="../../examples/the-waystation-above-the-cloudline/README.md">La estación sobre las nubes</a></sub></td>
  </tr>
</table>

### Ilustración científica y explicación visual

<table>
  <tr>
    <td align="center"><a href="../../examples/the-lamp-that-folds-flat/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="Un plano técnico de dos paneles plegables de luz de lectura, con vistas ortogonales alineadas y tres posiciones acotadas"></a><br><sub><b>Plano técnico de ingeniería</b><br><a href="../../examples/the-lamp-that-folds-flat/README.md">Folio de litera</a></sub></td>
    <td align="center"><a href="../../examples/inside-the-last-lifeboat/showcase.jpg"><img src="../../assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="Un bote salvavidas polar naranja encabritado sobre un oleaje azul, seccionado para mostrar la escalerilla de embarque, los asientos y el timón"></a><br><sub><b>Diagrama en corte</b><br><a href="../../examples/inside-the-last-lifeboat/README.md">Dentro del último bote salvavidas</a></sub></td>
    <td align="center"><a href="../../examples/how-much-evidence-fits/showcase.jpg"><img src="../../assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="Una curva compara la ordenación por palabras clave con la reordenación añadida para presupuestos de 1, 2, 4 y 8 pasajes. Con cuatro pasajes, los aciertos son 144 y 192 de 240. Unas barras emparejadas muestran tasas de acierto que suben del 80 % al 85 % en la búsqueda de datos, del 55 % al 80 % en paráfrasis y del 45 % al 75 % en preguntas de comparación. Un anillo reparte los 48 fallos de la reordenación en 24 colisiones de nombres, 14 ediciones erróneas y 10 pasajes de referencia fuera del conjunto de candidatos."></a><br><sub><b>Figuras de resultados científicos</b><br><a href="../../examples/how-much-evidence-fits/README.md">¿Cuánta evidencia cabe?</a></sub></td>
    <td align="center"><a href="../../examples/the-cold-ledger/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="Gráfico financiero en color coral titulado El libro mayor del frío, con una pera entera y otra cortada sobre un gráfico de seis filas. La pérdida presupuestada de 80 000 £ pasa a un beneficio operativo real de 60 000 £ mediante +90 000 £ de venta de fruta al contado, +55 000 £ de almacenamiento por contrato, −30 000 £ de electricidad y +25 000 £ de menor deterioro. Una barra color crema marca el primer cruce a 10 000 £ por encima de cero. Trimestre de invierno, cifras ilustrativas."></a><br><sub><b>Gráficos financieros y de negocio</b><br><a href="../../examples/the-cold-ledger/README.md">El libro mayor del frío</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-watershed-in-morning-light/showcase.jpg"><img src="../../assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="Mapa de relieve sombreado de dos glaciares alpinos, la confluencia de sus aguas de deshielo y un desfiladero aguas abajo"></a><br><sub><b>Mapa de relieve sombreado</b><br><a href="../../examples/a-watershed-in-morning-light/README.md">La cuenca del Serein</a></sub></td>
    <td align="center"><a href="../../examples/last-trains-through-the-bay/showcase.jpg"><img src="../../assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="Un mapa ferroviario nocturno de una bahía ficticia con cuatro servicios y un cruce compartido de dos vías entre ambas orillas"></a><br><sub><b>Mapa de transporte</b><br><a href="../../examples/last-trains-through-the-bay/README.md">Tren nocturno de Latchwater</a></sub></td>
    <td align="center"><a href="../../examples/the-lens-comes-apart/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="Despiece de una lámpara de señales portuaria sobre blanco. Una manivela de mango rojo se acerca al bastidor verde azulado desde la parte inferior izquierda. Una rueda de obturación, una lente de vidrio claro y tres tornillos se separan hacia la derecha siguiendo guías punteadas."></a><br><sub><b>Dibujo de despiece</b><br><a href="../../examples/the-lens-comes-apart/README.md">La lente se desmonta</a></sub></td>
    <td align="center"><a href="../../examples/the-cistern-knows-when/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="Dos cisternas en corte sobre un fondo verde claro. Con el agua baja, el flotador de cobre queda hundido, el extremo opuesto de su palanca sostiene una junta oscura por encima de la entrada y el agua sale en arco. Al nivel máximo, el flotador sube, la palanca gira sobre un pivote fijo y la junta tapa la entrada."></a><br><sub><b>Diagramas de mecanismos y principios de funcionamiento</b><br><a href="../../examples/the-cistern-knows-when/README.md">La cisterna sabe cuándo</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/who-gets-the-night-back/showcase.jpg"><img src="../../assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="Cartel de estadística pictórica sobre fondo violeta oscuro. Cada símbolo representa diez farolas. Las lámparas color menta proyectan haces rayados hacia abajo. Las lámparas naranjas envían rayos hacia arriba. De 120 luces por barrio, North Hill ha convertido 100; East Works, 60, y Low Quay, 80. Las cifras son ilustrativas."></a><br><sub><b>Estadística pictórica ISOTYPE</b><br><a href="../../examples/who-gets-the-night-back/README.md">¿Quién recupera la noche?</a></sub></td>
    <td align="center"><a href="../../examples/the-hour-the-city-cooled/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="Un gráfico de enfriamiento anotado para dos ubicaciones urbanas ficticias que destaca las tres horas de diferencia entre sus primeras lecturas por debajo de 30 °C"></a><br><sub><b>Gráfico de datos narrativo</b><br><a href="../../examples/the-hour-the-city-cooled/README.md">La hora en que la ciudad se enfrió</a></sub></td>
    <td align="center"><a href="../../examples/a-boat-from-one-sheet/showcase.jpg"><img src="../../assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="Instrucciones paso a paso para plegar un barco de papel, con marcas de esquina emparejadas y el casco terminado sobre un fondo oscuro"></a><br><sub><b>Diagrama paso a paso</b><br><a href="../../examples/a-boat-from-one-sheet/README.md">El barco de papel</a></sub></td>
    <td align="center"><a href="../../examples/river-watch/showcase.jpg"><img src="../../assets/showcase-thumbs/river-watch.jpg" width="176" alt="Panel de Vigía del río que compara los niveles aguas arriba y aguas abajo, las ventanas de alerta y las lecturas horarias"></a><br><sub><b>Diseño de paneles de datos</b><br><a href="../../examples/river-watch/README.md">Vigía del río</a></sub></td>
  </tr>
</table>

### Restricciones de píxeles y gráficos procedurales

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="Un tranvía de mantenimiento rojo óxido con ventanas ámbar y una grúa plegada en una playa de maniobras nevada en pixel art"></a><br><sub><b>Pixel art</b><br><a href="../../examples/the-last-tram-beneath-the-snow/README.md">Antes del primer turno</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/a-light-beyond-the-breakers/showcase.jpg"><img src="../../assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="Faro y mar tramados a dos colores, con una ola que rompe e interrumpe un abanico de luz"></a><br><sub><b>Tramado de 1 bit</b><br><a href="../../examples/a-light-beyond-the-breakers/README.md">Una luz más allá de las rompientes</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/signal-through-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="Arte ASCII monoespaciado de una antena de radio que se alza sobre un horizonte nocturno entre la lluvia oblicua"></a><br><sub><b>Arte ASCII</b><br><a href="../../examples/signal-through-the-rain/README.md">Señal entre la lluvia</a></sub></td>
    <td align="center"><a href="../../examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="Dos corrientes de pájaros pequeños se separan en torno a una torre del reloj al anochecer y vuelven a unirse contra el cielo rosa"></a><br><sub><b>Sistemas de partículas y gráficos de bandadas</b><br><a href="../../examples/the-flock-opens-around-the-tower/README.md">La bandada se abre en torno a la torre</a></sub></td>
    <td align="center"><a href="../../examples/where-the-currents-almost-meet/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="Finas líneas de campo de flujo en cobre y cian se curvan junto a una estrecha bolsa central de espacio negativo oscuro"></a><br><sub><b>Arte generativo de campos de flujo</b><br><a href="../../examples/where-the-currents-almost-meet/README.md">Tramo en calma</a></sub></td>
    <td align="center"><a href="../../examples/the-coast-at-every-scale/showcase.jpg"><img src="../../assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="Costa fractal de color ocre con un cabo amplio, una pequeña flecha en forma de gancho, una poza de marea cerrada y un mar oscuro y tranquilo"></a><br><sub><b>Gráficos fractales</b><br><a href="../../examples/the-coast-at-every-scale/README.md">La costa que regresa</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/every-landing-is-higher/showcase.jpg"><img src="../../assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="Escalera imposible de biblioteca con cuatro tramos ascendentes que regresan a la misma sala de lectura ámbar"></a><br><sub><b>Geometría imposible</b><br><a href="../../examples/every-landing-is-higher/README.md">Fuera de horario</a></sub></td>
    <td align="center"><a href="../../examples/on-either-side-of-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="Un teselado entrelazado de aves limícolas y peces a lo largo de una transición diagonal entre arena y agua"></a><br><sub><b>Teselado procedural</b><br><a href="../../examples/on-either-side-of-the-tide/README.md">Línea de marea</a></sub></td>
    <td align="center"><a href="../../examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="Imagen original de reacción–difusión de un salar en retroceso, con islas minerales dispersas y un denso margen húmedo verde azulado"></a><br><sub><b>Patrones de reacción–difusión</b><br><a href="../../examples/after-the-salt-lake-withdrew/README.md">El último margen húmedo</a></sub></td>
    <td align="center"><a href="../../examples/the-bridge-under-moonlight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="Arte con hilos pálidos de clavo a clavo de un puente de mampostería a la luz de la luna, cuyos escasos hilos reflejados encierran un casi círculo de oscuridad"></a><br><sub><b>Arte con hilos</b><br><a href="../../examples/the-bridge-under-moonlight/README.md">El puente a la luz de la luna</a></sub></td>
  </tr>
</table>

## Estilos

**101 fichas de estilo y guías de técnica repartidas en 10 familias.** Cada estilo explica qué rasgos visuales hay que establecer, cómo dibujarlos y qué comprobar en la imagen renderizada. Las fichas de estilo se pueden combinar.

<details>
<summary>Trazos, líneas y grano (10)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Dibujo a grafito](../../styles/graphite/STYLE.md) | Tonos suaves de grafito y un rayado fino describen los giros graduales de la forma. |
| 2 | [Carboncillo](../../styles/charcoal/STYLE.md) | Negros pulverulentos forman amplias masas de sombra, con trazos luminosos levantados del carboncillo. |
| 3 | [Lápiz de color](../../styles/colored-pencil/STYLE.md) | Trazos de color superpuestos siguen la forma y dejan a la vista el grano del papel. |
| 4 | [Dibujo a pluma](../../styles/pen-drawing/STYLE.md) | Un grosor de línea variable define los bordes y el rayado direccional da volumen a la superficie. |
| 5 | [Marcador](../../styles/marker/STYLE.md) | Amplias bandas de punta biselada describen los planos, con solapes más oscuros entre pasadas. |
| 6 | [Punteado](../../styles/stippling/STYLE.md) | Las sombras y las luces surgen de las variaciones en la separación de cada punto. |
| 7 | [Lápiz de cera](../../styles/crayon/STYLE.md) | Los trazos cerosos se agarran al grano del papel y el color se densifica donde aumenta la presión. |
| 8 | [Dibujo a tiza](../../styles/chalk-drawing/STYLE.md) | El papel tonal aporta los medios tonos y la tiza blanca resalta los planos iluminados. |
| 9 | [Punta de plata](../../styles/silverpoint/STYLE.md) | Finas líneas de plata sobre un fondo preparado construyen delicados cambios de tono. |
| 10 | [Línea continua](../../styles/continuous-line/STYLE.md) | Una única línea ininterrumpida describe el gesto y se repliega para mostrar los solapamientos. |

</details>

<details>
<summary>Pigmento, capas y modelado (10)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Acuarela](../../styles/watercolor/STYLE.md) | Aguadas transparentes, luces del blanco del papel y una mezcla de bordes nítidos y difuminados. |
| 2 | [Gouache](../../styles/gouache/STYLE.md) | El color mate y opaco agrupa luces y sombras, con acentos claros pintados sobre zonas más oscuras. |
| 3 | [Pintura acrílica](../../styles/acrylic/STYLE.md) | Las capas de secado rápido admiten tanto veladuras transparentes como correcciones opacas y nítidas. |
| 4 | [Pintura al óleo / empaste](../../styles/oil-impasto/STYLE.md) | Los trazos cargados de pintura siguen la forma y las crestas en relieve atrapan la luz. |
| 5 | [Pastel al óleo](../../styles/oil-pastel/STYLE.md) | Los colores espesos y grasos se arrastran unos sobre otros, con marcas afiladas rasgadas en la superficie. |
| 6 | [Pastel blando](../../styles/soft-pastel/STYLE.md) | Trazos pulverulentos cálidos y fríos conviven uno junto a otro y se funden allí donde giran las formas. |
| 7 | [Pluma y aguada](../../styles/pen-wash/STYLE.md) | Las líneas de tinta fijan la estructura y las aguadas translúcidas reparten sobre ella la luz y la sombra. |
| 8 | [Temple al huevo](../../styles/egg-tempera/STYLE.md) | Trazos finos de secado rápido construyen la forma por capas sutiles sobre un fondo claro. |
| 9 | [Fresco](../../styles/fresco/STYLE.md) | Las formas amplias se leen a escala mural y las jornadas de enlucido pintado se encuentran a lo largo de los contornos. |
| 10 | [Ilustración con aerógrafo](../../styles/airbrush/STYLE.md) | El pulverizado difuminado crea degradados suaves y las máscaras mantienen nítidos los bordes elegidos. |

</details>

<details>
<summary>Separaciones, planchas e impresiones (9)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Impresión en semitonos](../../styles/halftone/STYLE.md) | Los puntos se disponen en una retícula regular y varían de tamaño para producir luz y sombra. |
| 2 | [Aguafuerte](../../styles/etching/STYLE.md) | Las líneas finas impresas desde los surcos mordidos se cruzan y engrosan hasta formar la sombra. |
| 3 | [Cianotipia](../../styles/cyanotype/STYLE.md) | Siluetas pálidas se asientan sobre un fondo azul de Prusia, con bordes más suaves allí donde los objetos se separan del papel. |
| 4 | [Xilografía](../../styles/woodcut/STYLE.md) | Los canales blancos tallados rompen las masas de tinta sólida y siguen la forma. |
| 5 | [Riso](../../styles/riso/STYLE.md) | Las tintas planas independientes se superponen para crear colores adicionales y conservan la textura de la impresión. |
| 6 | [Serigrafía](../../styles/screenprint/STYLE.md) | Los colores planos se encuentran en bordes limpios definidos por la plantilla. |
| 7 | [Litografía](../../styles/lithography/STYLE.md) | Los trazos granulosos de lápiz graso y las aguadas fluidas de tusche comparten la misma superficie impresa. |
| 8 | [Mezzotinta sobre cobre](../../styles/mezzotint/STYLE.md) | Un fondo negro aterciopelado cede paso a una luz suave allí donde la plancha de cobre se raspa y se bruñe. |
| 9 | [Monotipia](../../styles/monotype/STYLE.md) | La tinta arrastrada y empujada deja marcas amplias y direccionales en una única estampación. |

</details>

<details>
<summary>Pliegues, ensamblaje y superficies artesanales (10)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Papel recortado](../../styles/papercut/STYLE.md) | Los recortes y los puentes de papel sin cortar forman una única silueta entrelazada. |
| 2 | [Collage de papel](../../styles/paper-collage/STYLE.md) | Los fragmentos de papel superpuestos muestran bordes contrastados: cortados, rasgados y en capas. |
| 3 | [Escultura de papel](../../styles/paper-sculpture/STYLE.md) | Los pliegues, los cantos de las hojas a la vista y las sombras proyectadas revelan la profundidad del papel superpuesto. |
| 4 | [Bordado](../../styles/embroidery/STYLE.md) | Las hileras de puntadas siguen la forma y los hilos superpuestos se elevan sobre la superficie. |
| 5 | [Mosaico](../../styles/mosaic/STYLE.md) | Las hileras de teselas giran con la forma y entre ellas se ven las juntas de lechada. |
| 6 | [Vidriera](../../styles/stained-glass/STYLE.md) | Los plomos trazan los contornos entre las piezas de vidrio de color translúcido. |
| 7 | [Tapiz de trama vista](../../styles/brocade-tapestry/STYLE.md) | Los hilos suplementarios repiten los motivos del brocado y tramas independientes forman los bloques de color propios del tapiz. |
| 8 | [Relieve cerámico esmaltado](../../styles/ceramic-glaze-relief/STYLE.md) | El esmalte se acumula en los surcos rehundidos y atrapa la luz en los bordes en relieve. |
| 9 | [Marquetería de madera](../../styles/wood-marquetry/STYLE.md) | Las piezas de chapa enrasadas describen los planos mediante direcciones de veta y tonos contrastados. |
| 10 | [Incrustación de nácar en laca](../../styles/mother-of-pearl-lacquer/STYLE.md) | Las incrustaciones iridiscentes de nácar destellan sobre la laca pulida y perfilan pequeñas formas y contornos. |

</details>

<details>
<summary>Tradiciones visuales regionales (10)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Pintura china a la tinta](../../styles/chinese-ink/STYLE.md) | Los valores de la tinta, la pincelada húmeda y seca y las reservas de papel establecen la profundidad. |
| 2 | [Pintura gongbi de color intenso](../../styles/gongbi/STYLE.md) | Los contornos finos definen las formas y los solapamientos, con un color intenso construido en aguadas superpuestas. |
| 3 | [Pintura mural de Dunhuang](../../styles/dunhuang-mural/STYLE.md) | Las composiciones a escala mural y los colores minerales remiten a la época, con desgaste y enlucido a la vista en las superficies envejecidas. |
| 4 | [Pintura decorativa de Petrykivka](../../styles/petrykivka/STYLE.md) | Los ramilletes ramificados de flores, hojas y bayas se construyen con trazos modelados por la presión del pincel. |
| 5 | [Minhwa coreano](../../styles/korean-minhwa/STYLE.md) | Los contornos claros, los motivos emblemáticos y las composiciones con patrones dan a los temas populares su ritmo característico. |
| 6 | [Miniatura persa](../../styles/persian-miniature/STYLE.md) | Los patios inclinados, la arquitectura apilada y los contornos finos muestran varias partes de una historia a la vez. |
| 7 | [Pintura gond de la India](../../styles/gond-painting/STYLE.md) | Hileras de puntos y líneas rellenan las formas vivas y guían la mirada a lo largo del cuerpo. |
| 8 | [Pintura mexicana sobre papel amate](../../styles/amate-painting/STYLE.md) | Las figuras de contorno marcado, el color a pincel y el papel de corteza a la vista dan forma a los paisajes y relatos de Guerrero. |
| 9 | [Iluminación de manuscritos medievales occidentales](../../styles/medieval-manuscript-illumination/STYLE.md) | El texto pautado, las iniciales decoradas, el pan de oro y los márgenes ilustrados comparten la página del manuscrito. |
| 10 | [Thangka tibetano](../../styles/tibetan-thangka/STYLE.md) | Las figuras sagradas sobre tela siguen proporciones, atributos y disposiciones establecidos. |

</details>

<details>
<summary>Composición gráfica y maquetación (10)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Cartel brutalista](../../styles/brutalist-poster/STYLE.md) | La rotulación sobredimensionada, las retículas a la vista y los recortes abruptos dan al cartel una jerarquía visual contundente. |
| 2 | [Art déco](../../styles/art-deco/STYLE.md) | Los patrones escalonados y radiales se repiten en siluetas, orlas y rotulación. |
| 3 | [Bauhaus](../../styles/bauhaus/STYLE.md) | La tipografía, las formas geométricas y las fotografías comparten la composición mediante cambios de escala y posición. |
| 4 | [Tipografía suiza](../../styles/swiss-typography/STYLE.md) | Una composición asimétrica alinea la información mediante columnas y líneas base compartidas. |
| 5 | [De Stijl](../../styles/de-stijl/STYLE.md) | Las líneas horizontales y verticales enmarcan rectángulos de color desiguales y espacio libre. |
| 6 | [Diseño Memphis](../../styles/memphis-design/STYLE.md) | Las formas descentradas, los colores contrastados y los patrones desenfadados dan a la composición un ritmo alegre. |
| 7 | [Art nouveau](../../styles/art-nouveau/STYLE.md) | Las curvas orgánicas pasan del motivo a la orla y la rotulación. |
| 8 | [Cartel tipográfico](../../styles/typographic-poster/STYLE.md) | Las formas de las letras, los saltos de línea y el espaciado convierten las palabras en la imagen principal. |
| 9 | [Diseño gráfico minimalista](../../styles/minimalist-graphic-design/STYLE.md) | Un único contraste visual y un espaciado generoso dirigen la atención a un solo mensaje. |
| 10 | [Op art](../../styles/op-art/STYLE.md) | Los desplazamientos locales de una retícula repetida hacen que una superficie plana parezca abombarse, hundirse o moverse. |

</details>

<details>
<summary>Interpretación de personajes e ilustración narrativa (11)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Entintado de cómic](../../styles/comic-inking/STYLE.md) | Las líneas de tinta que se afilan, los negros macizos y los huecos blancos intencionados muestran peso y movimiento. |
| 2 | [Ilustración narrativa en silueta](../../styles/silhouette-narrative/STYLE.md) | Los perfiles macizos, los puntos de contacto y los huecos entre las extremidades hacen legible la acción. |
| 3 | [Ilustración vectorial plana](../../styles/flat-vector-illustration/STYLE.md) | Las formas planas de color superpuestas y un espacio negativo claro describen los gestos y la profundidad. |
| 4 | [Cómic film noir](../../styles/noir-comics/STYLE.md) | Las sombras monocromas profundas y la luz selectiva revelan lo justo para crear suspense. |
| 5 | [Cómic de línea clara](../../styles/ligne-claire/STYLE.md) | Los contornos uniformes y los colores planos mantienen figuras, objetos y entorno igual de legibles. |
| 6 | [Ilustración geométrica para álbum ilustrado](../../styles/geometric-picture-book/STYLE.md) | Una pequeña familia de formas repetidas mantiene reconocibles a los personajes en distintas poses y páginas. |
| 7 | [Ilustración editorial metafórica](../../styles/editorial-metaphor/STYLE.md) | Una interacción inesperada entre objetos cotidianos hace visible un argumento abstracto. |
| 8 | [Viñeta satírica](../../styles/caricature/STYLE.md) | La exageración selectiva de un rasgo, una expresión o una pose hace legibles el personaje y la sátira. |
| 9 | [Sombreado cel estilo chibi](../../styles/cel-shading/STYLE.md) | Las cabezas grandes, los cuerpos compactos y los bloques de sombra nítidos dan a los personajes un aire chibi. |
| 10 | [Ilustración surrealista](../../styles/surreal-illustration/STYLE.md) | Un cambio imposible de escala, identidad o espacio se sostiene gracias a una perspectiva y una luz coherentes. |
| 11 | [Narrativa gráfica sin palabras](../../styles/wordless-sequential-art/STYLE.md) | Los objetos recurrentes y las direcciones de mirada llevan la historia visualmente de viñeta en viñeta. |

</details>

<details>
<summary>Modelado espacial e iluminación (9)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Renderizado de la refracción en materiales transparentes](../../styles/transparent-refraction/STYLE.md) | Los detalles del fondo desplazados y los cambios de tinte revelan la forma y el grosor de un objeto transparente. |
| 2 | [Ilustración 3D con luz suave](../../styles/soft-3d/STYLE.md) | Las fuentes de luz amplias y las sombras de contacto suaves revelan cómo se encuentran las formas modeladas. |
| 3 | [Bodegón de producto fotorrealista](../../styles/product-still-life/STYLE.md) | Los reflejos controlados de estudio definen el acabado, los biseles y el perfil de un producto. |
| 4 | [Estética de stop-motion en plastilina](../../styles/claymation/STYLE.md) | Las superficies modeladas a mano, las juntas visibles y los puntos de contacto aplastados sugieren marionetas de plastilina. |
| 5 | [Low poly](../../styles/low-poly/STYLE.md) | Un número reducido de caras define la silueta y la luz separa las facetas. |
| 6 | [Ilustración isométrica](../../styles/isometric/STYLE.md) | Tres ejes igualmente escorzados mantienen las aristas paralelas y una escala constante a cualquier profundidad. |
| 7 | [Renderizado de maquetas](../../styles/miniature-diorama/STYLE.md) | Una base física, objetos a pequeña escala y un enfoque selectivo hacen que la escena se lea como una maqueta. |
| 8 | [Renderizado alámbrico](../../styles/wireframe-rendering/STYLE.md) | Las líneas visibles de la malla trazan la curvatura de la superficie y los cambios de sección. |
| 9 | [Renderizado de entornos de videojuego modulares](../../styles/modular-game-environment/STYLE.md) | Piezas 3D reutilizables forman un espacio transitable, con hitos, iluminación y cambios de altura que guían el recorrido. |

</details>

<details>
<summary>Ilustración científica y explicación visual (12)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Plano técnico de ingeniería](../../styles/blueprint/STYLE.md) | Las vistas ortogonales alineadas y las líneas de cota especifican el mismo objeto desde varias direcciones. |
| 2 | [Diagrama en corte](../../styles/cutaway-diagram/STYLE.md) | Una sección elegida deja al descubierto los conductos y contactos internos de un objeto montado. |
| 3 | [Figuras de resultados científicos](../../styles/scientific-results-figures/STYLE.md) | Las observaciones, las estimaciones del efecto y la incertidumbre aparecen en escalas comparables, con la unidad de análisis clara. |
| 4 | [Gráficos financieros y de negocio](../../styles/financial-business-charts/STYLE.md) | Unas medidas y líneas de referencia coherentes hacen comparables los datos reales, los presupuestos, las previsiones o los motores del cambio. |
| 5 | [Mapa de relieve sombreado](../../styles/shaded-relief-map/STYLE.md) | La iluminación de una superficie de elevación hace legibles las crestas, los valles y las cuencas. |
| 6 | [Mapa de transporte](../../styles/transit-map/STYLE.md) | Los trazados simplificados y unas marcas de transbordo bien diferenciadas facilitan seguir un servicio entre estaciones. |
| 7 | [Dibujo de despiece](../../styles/exploded-assembly/STYLE.md) | Las piezas se separan a lo largo de sus ejes de montaje para que sus posiciones y uniones queden claras. |
| 8 | [Diagramas de mecanismos y principios de funcionamiento](../../styles/mechanism-principle-diagrams/STYLE.md) | Las flechas, los contactos y las rutas de señal muestran cómo una entrada produce una respuesta. |
| 9 | [Estadística pictórica ISOTYPE](../../styles/isotype/STYLE.md) | Cada pictograma repetido representa la misma cantidad, según se define en una leyenda de unidades. |
| 10 | [Gráfico de datos narrativo](../../styles/data-story/STYLE.md) | Una secuencia de comparaciones anotadas lleva al lector de los datos a una conclusión. |
| 11 | [Diagrama paso a paso](../../styles/step-by-step-diagram/STYLE.md) | Las viñetas sucesivas muestran qué hacer y qué aspecto debe tener cada paso una vez completado. |
| 12 | [Diseño de paneles de datos](../../styles/data-dashboard/STYLE.md) | Los valores actuales, las referencias y las tendencias se disponen para poder revisarlos y compararlos de un vistazo. |

</details>

<details>
<summary>Restricciones de píxeles y gráficos procedurales (10)</summary>

| # | Ficha de estilo | Rasgos del estilo |
| ---: | --- | --- |
| 1 | [Pixel art](../../styles/pixel-art/STYLE.md) | Los grupos de color deliberados sobre una retícula fija de píxeles construyen la silueta y los detalles. |
| 2 | [Tramado de 1 bit](../../styles/one-bit-dither/STYLE.md) | Dos valores de píxel producen tonos intermedios mediante cambios de densidad con patrón. |
| 3 | [Arte ASCII](../../styles/ascii-art/STYLE.md) | Los caracteres monoespaciados crean sombreado y dirección mediante su forma y su densidad de tinta. |
| 4 | [Sistemas de partículas y gráficos de bandadas](../../styles/particle-flocking/STYLE.md) | Muchas partículas pequeñas se alinean, se agrupan y se separan formando grandes formas en movimiento. |
| 5 | [Arte generativo de campos de flujo](../../styles/flow-field/STYLE.md) | Las líneas curvas siguen un campo de direcciones y forman corrientes, remolinos y huecos coherentes. |
| 6 | [Gráficos fractales](../../styles/fractal-art/STYLE.md) | Las formas generadas por una misma regla se repiten a distintas escalas. |
| 7 | [Geometría imposible](../../styles/impossible-geometry/STYLE.md) | Uniones plausibles a nivel local crean una estructura que no puede existir en su conjunto. |
| 8 | [Teselado procedural](../../styles/voronoi/STYLE.md) | Los contornos encajados, las teselas de sustitución o las celdas de Voronoi cubren el plano sin huecos. |
| 9 | [Patrones de reacción–difusión](../../styles/reaction-diffusion/STYLE.md) | Procesos de difusión acoplados generan manchas, bandas ramificadas o patrones laberínticos. |
| 10 | [Arte con hilos](../../styles/string-art/STYLE.md) | Los hilos rectos tendidos entre clavos construyen envolventes curvas y zonas sombreadas por superposición. |

</details>

[Todas las fichas de estilo](../../references/style-library.md)

## Herramientas y técnicas

**61 herramientas y técnicas.** Tu agente puede combinar herramientas según la obra y los archivos que necesites.

<details>
<summary>Construcción de escenas, cámaras e iluminación (8)</summary>

| Herramienta | Qué hace |
| --- | --- |
| [Three.js](../../catalog/references/threejs.md) | Crea escenas 3D en el navegador con JavaScript y compara ángulos de cámara. |
| [Babylon.js](../../catalog/references/babylonjs.md) | Crea escenas 3D interactivas con materiales basados en física y exporta los recursos compatibles como GLB. |
| [Blender Python](../../catalog/references/blender.md) | Programa geometría, cámaras, materiales y luces para renderizado offline. |
| [Mitsuba](../../catalog/references/mitsuba.md) | Renderiza el transporte de luz a través del vidrio y de medios dispersivos. |
| [POV-Ray](../../catalog/references/pov-ray.md) | Traza rayos sobre escenas definidas por geometría analítica y sólidos booleanos. |
| [OpenSCAD](../../catalog/references/openscad.md) | Define sólidos acotados mediante código y exporta la geometría para secciones o proyecciones. |
| [FreeCAD](../../catalog/references/freecad.md) | Crea piezas y conjuntos paramétricos a partir de bocetos acotados. |
| [Zdog](../../catalog/references/zdog.md) | Crea formas redondeadas pseudo-3D a partir de trazados gruesos y grupos en rotación. |

</details>

<details>
<summary>Trazos, texturas y gráficos procedurales (15)</summary>

| Herramienta | Qué hace |
| --- | --- |
| [p5.js](../../catalog/references/p5js.md) | Genera patrones y animaciones a partir de sketches de JavaScript. |
| [p5.brush](../../catalog/references/p5-brush.md) | Dibuja aguadas de acuarela, rayados y trazos tipo lápiz con pinceles WebGL2. |
| [Rough.js](../../catalog/references/roughjs.md) | Da a las formas contornos de boceto y rayado. |
| [Canvas 2D](../../catalog/references/canvas2d.md) | Dibuja trazos y pixel art directamente en un lienzo del navegador. |
| [canvas-sketch](../../catalog/references/canvas-sketch.md) | Controla las dimensiones de impresión, las semillas aleatorias y el ritmo de los fotogramas en sketches de JavaScript. |
| [Pillow](../../catalog/references/pillow.md) | Dibuja grupos de píxeles, pinta máscaras y construye obra ráster en Python. |
| [NumPy](../../catalog/references/numpy.md) | Calcula el grano del papel, los campos de pigmento y las máscaras como matrices. |
| [Processing](../../catalog/references/processing.md) | Genera imágenes fijas o secuencias de fotogramas en modo Java. |
| [openFrameworks](../../catalog/references/openframeworks.md) | Dibuja polilíneas, mallas y gráficos por GPU en C++. |
| [Cinder](../../catalog/references/cinder.md) | Crea gráficos en C++ con geometría y shaders de OpenGL reutilizables. |
| [nannou](../../catalog/references/nannou.md) | Convierte estados de simulación en geometría y captura fotogramas en Rust. |
| [GLSL/WebGL](../../catalog/references/glsl-webgl.md) | Genera texturas, campos de distancia y materiales con shaders de vértices y de fragmentos. |
| [WGSL/WebGPU](../../catalog/references/wgsl-webgpu.md) | Ejecuta cálculos de campos en la GPU y genera gráficos en varias pasadas. |
| [regl](../../catalog/references/regl.md) | Usa comandos de dibujo de JavaScript reutilizables para repetir dibujados de WebGL y actualizar texturas. |
| [SkSL](../../catalog/references/sksl.md) | Añade materiales y efectos de píxel personalizados dentro de Skia. |

</details>

<details>
<summary>Trazados, capas y obra editable (14)</summary>

| Herramienta | Qué hace |
| --- | --- |
| [SVG](../../catalog/references/svg.md) | Mantén editables los trazados vectoriales, los grupos y el texto activo. |
| [SVG.js](../../catalog/references/svgjs.md) | Crea y ajusta elementos SVG concretos desde JavaScript. |
| [svgwrite](../../catalog/references/svgwrite.md) | Escribe trazados SVG, símbolos reutilizables y texto a partir de datos de Python. |
| [drawsvg](../../catalog/references/drawsvg.md) | Crea curvas vectoriales, regiones de recorte y definiciones reutilizables en Python. |
| [Paper.js](../../catalog/references/paperjs.md) | Edita manejadores Bézier y combina formas con operaciones booleanas de trazados. |
| [Fabric.js](../../catalog/references/fabricjs.md) | Crea objetos arrastrables en el lienzo y guarda la escena editable como JSON. |
| [Konva](../../catalog/references/konva.md) | Organiza las formas en capas del lienzo y añade manejadores de selección y de redimensionado. |
| [Two.js](../../catalog/references/twojs.md) | Gestiona formas y grupos 2D en un único árbol de escena para SVG, Canvas o WebGL. |
| [PixiJS](../../catalog/references/pixijs.md) | Organiza sprites 2D en contenedores y reutiliza texturas de atlas. |
| [Luxor.jl](../../catalog/references/luxor.md) | Construye trazados y transformaciones 2D precisos en Julia. |
| [Illustrator](../../catalog/references/illustrator.md) | Crea trazados, marcos de texto y mesas de trabajo editables en archivos AI nativos. |
| [Inkscape](../../catalog/references/inkscape.md) | Refina curvas SVG, objetos concretos y texto. |
| [Aseprite](../../catalog/references/aseprite.md) | Edita obra de sprites con una paleta fija, capas y fotogramas de animación individuales. |
| [Krita](../../catalog/references/krita.md) | Mantén las pinturas digitales editables como documentos ráster por capas. |

</details>

<details>
<summary>Tipografía, gráficos y diagramas (19)</summary>

| Herramienta | Qué hace |
| --- | --- |
| [HTML/CSS](../../catalog/references/html-css.md) | Maqueta carteles y páginas con texto activo y recursos de imagen por capas. |
| [Typst](../../catalog/references/typst.md) | Compone ecuaciones, figuras y pies de imagen a lo largo de varias páginas. |
| [TikZ/PGF](../../catalog/references/tikz.md) | Dibuja diagramas vectoriales anclados dentro de documentos TeX. |
| [Asymptote](../../catalog/references/asymptote.md) | Dibuja curvas matemáticas, diagramas geométricos y etiquetas de fórmulas a partir de coordenadas exactas. |
| [Matplotlib](../../catalog/references/matplotlib.md) | Crea figuras científicas estáticas con ejes y anotaciones controlados en Python. |
| [Seaborn](../../catalog/references/seaborn.md) | Muestra distribuciones y compara grupos con gráficos estadísticos y facetas. |
| [R](../../catalog/references/r.md) | Calcula estadísticos y dibuja figuras con los gráficos base de R. |
| [ggplot2](../../catalog/references/ggplot2.md) | Compón gráficos en R con marcas, escalas y facetas por capas. |
| [Gnuplot](../../catalog/references/gnuplot.md) | Representa funciones y mediciones con ejes y rangos definidos por script. |
| [D3](../../catalog/references/d3.md) | Vincula datos a marcas para crear gráficos y anotaciones personalizados en el navegador. |
| [ECharts](../../catalog/references/echarts.md) | Crea gráficos y paneles en el navegador con leyendas y líneas de tiempo coordinadas. |
| [Plotly](../../catalog/references/plotly.md) | Crea gráficos interactivos con zoom, valores al pasar el cursor y varios paneles. |
| [Bokeh](../../catalog/references/bokeh.md) | Enlaza las selecciones entre gráficos del navegador que comparten una fuente de datos. |
| [Observable Plot](../../catalog/references/observable-plot.md) | Compón gráficos explicativos a partir de marcas, facetas y capas de anotación. |
| [Vega](../../catalog/references/vega.md) | Especifica el flujo de datos, las marcas, las escalas y las interacciones de un gráfico. |
| [Vega-Lite](../../catalog/references/vega-lite.md) | Describe las capas, las comparaciones y las facetas de un gráfico con una especificación concisa. |
| [Mermaid](../../catalog/references/mermaid.md) | Describe flujos, secuencias y transiciones de estado en texto. |
| [Graphviz](../../catalog/references/graphviz.md) | Dispone grafos automáticamente a partir de nodos, aristas y restricciones. |
| [D2](../../catalog/references/d2.md) | Describe diagramas de arquitectura con contenedores y conexiones con nombre. |

</details>

<details>
<summary>Composición, rasterización y exportación (5)</summary>

| Herramienta | Qué hace |
| --- | --- |
| [resvg](../../catalog/references/resvg.md) | Renderiza el SVG creado a PNG con las dimensiones de destino. |
| [ImageMagick](../../catalog/references/imagemagick.md) | Recorta, une y procesa imágenes ráster y canales alfa desde la línea de comandos. |
| [Cairo](../../catalog/references/cairo.md) | Reutiliza trazados, recortes y comandos de composición en PNG, SVG y PDF. |
| [Skia](../../catalog/references/skia.md) | Compón trazados y capas de imagen con filtros, o registra comandos para reproducirlos después. |
| [GIMP](../../catalog/references/gimp.md) | Compón regiones seleccionadas con capas ráster y máscaras editables. |

</details>

[Selección de herramientas y técnicas](../../references/tool-selection.md)

## Tipografía

**31 recursos tipográficos, 25 familias, ocho idiomas.** El catálogo indica la cobertura de idiomas, las funciones de texto, las etiquetas de estilo y las combinaciones sugeridas.

<p align="center">
  <a href="../../assets/font-specimens.png"><img src="../../assets/font-specimens.png" width="1120" alt="Tres tipografías para cada uno de los ocho idiomas: chino simplificado, japonés, coreano, árabe, inglés, francés, español y ruso"></a>
</p>

[Guía de fuentes](../../fonts/README.md)

## Recursos

| Ruta | Contenido |
| --- | --- |
| [Documentación](../../docs/README.md) | Instalación, recorridos por la Muestra, guía del banco de trabajo y contratos técnicos |
| [Entrada del Skill](../../SKILL.md) | Flujo de trabajo de dibujo y referencias de método |
| [Flujo de trabajo de dibujo](../../references/workflow.md) | Del encargo y los estudios de composición a la revisión independiente y la corrección final |
| [Índice de la Muestra](../../examples/README.md) | Imágenes 2K, prompts, código fuente editable e instrucciones de reejecución |
| [Ejemplos de ejecución](../../docs/execution-examples.md) | Comandos para reejecutar obras de la Muestra y abrir una imagen terminada en el banco de trabajo |
| [Guía del banco de trabajo](../../docs/workbench-guide.md) | Edición de capas y parámetros, notas, comparación de versiones y exportación |
| [Biblioteca de estilos](../../references/style-library.md) | Fichas de estilo y notas de técnica |
| [Referencia de herramientas](../../catalog/references/) | Herramientas de dibujo y guías tecnológicas |
| [Guía de fuentes](../../fonts/README.md) | Catálogo de fuentes y fuentes del banco de trabajo |
| [Comandos de ejecución](../../runtime/README.md) | Ejecutor local, configuración de dependencias y herramientas de exportación |

[Licencia Apache 2.0](../../LICENSE) · [Avisos de terceros](../../THIRD_PARTY_NOTICES.md)
