<h1 align="center">🖼️ Code2Image Master</h1>

<p align="center">
  <strong>Мощный набор инструментов в виде Skill, который позволяет кодовым агентам превращать ваши идеи в редактируемые изображения.</strong>
</p>

<p align="center">
  <a href="#возможности">Возможности</a> ·
  <a href="#сообщество">Сообщество</a> ·
  <a href="#установка">Установка</a> ·
  <a href="#быстрый-старт">Быстрый старт</a> ·
  <a href="#мастерская">Мастерская</a> ·
  <a href="#галерея">Галерея</a> ·
  <a href="#стили">Стили</a> ·
  <a href="#инструменты-и-техники">Инструменты и техники</a> ·
  <a href="#типографика">Типографика</a> ·
  <a href="../../docs/README.md">Документация</a>
</p>

<p align="center">
  <a href="../../README.md"><kbd>English</kbd></a>
  <a href="README.zh-CN.md"><kbd>简体中文</kbd></a>
  <a href="README.zh-Hant.md"><kbd>繁體中文</kbd></a>
  <a href="README.ja.md"><kbd>日本語</kbd></a>
  <a href="README.ko.md"><kbd>한국어</kbd></a>
  <a href="README.fr.md"><kbd>Français</kbd></a>
  <a href="README.es.md"><kbd>Español</kbd></a>
  <kbd><strong>Русский</strong></kbd>
  <a href="README.ar.md"><kbd>العربية</kbd></a>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## Возможности

- **Поддерживает 101 стиль, 61 инструмент и технику, а также 31 шрифт для 8 языков.** Изобразительное искусство, графический дизайн, научная визуализация и 3D-сцены в одном наборе.
- **Сначала черновик. Финал доводится по кругам.** Независимые агенты-рецензенты точно указывают на проблемы в отрисованной работе, а рисующий агент правит, перерисовывает и отправляет её снова.
- **Стройте изображение расчётом.** Проверяйте ракурсы камеры в 3D, решайте позы обратной кинематикой и вычисляйте перекрытия, освещение, опору, деформацию, преломление и форму жидкости.
- **Правьте работу прямо в браузере.** Меняйте текст, двигайте слои, настраивайте параметры и прикалывайте заметки прямо на холсте.



## Сообщество

Сделано сообществом с помощью Code2Image Master:

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="../../assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="Фотография космей и ромашек над белой стеной, под ней та же сцена, перерисованная масляной пастелью с рукописной строкой Bloom where you are planted"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">Рассказ Easya в X</a>: фотографии, перерисованные в открытки масляной пастелью, каждая с рукописной строкой и красной печатью. У поста <b>45K+</b> просмотров и <b>1K+</b> лайков.
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="../../assets/community/sharedinventions-style-gallery.jpg" width="135" alt="Страница «Галерея стилей Code2Image» с сеткой образцов стилей из семейства Marks, lines and grain"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">Галерея стилей Code2Image</a>: Shared Inventions выкладывает всю библиотеку стилей на одной странице: для каждого из 101 стиля есть образец, который ведёт к карточке стиля, по которой он нарисован.
</td>
</tr>
</table>

Нарисовали что-нибудь? Откройте пулл-реквест и добавьте сюда!

## Установка

### Установка через агентов

Вставьте это в Codex или Claude Code. Как только установка будет проверена, переходите сразу к разделу [Быстрый старт](#быстрый-старт).

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>Установка через NPX Skills</strong></summary>

Предпочтительный способ установить Code2Image Master самостоятельно. Понадобятся Node.js 22 или новее и npm.

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

The Skill lands in `.agents/skills/code2image-master`. Install its runtime dependencies from there.

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>Ручная установка</strong></summary>

Выполните эти команды, чтобы скачать репозиторий и установить его зависимости. Понадобятся Git, Node.js 22 или новее и npm.

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

Из корня репозитория зарегистрируйте Skill командой для вашего хоста.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

Проверьте установку, запросив стиль graphite.

```sh
node scripts/c2i.mjs styles show graphite
```

[Руководство по установке](../../docs/installation.md)

</details>

## Быстрый старт

### Создайте изображение

Дайте вашему кодовому агенту первую сцену для рисования, вставив приведённый ниже запрос.

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### Повторите работу из Экспозиции

Каждая работа Экспозиции включает исходный код и собственную инструкцию по повторному запуску. Чтобы заново получить [Руки взаймы](../../examples/borrowed-hands/README.md), выполните эти команды из корня репозитория.

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[Все работы Экспозиции](../../examples/README.md)

## Мастерская

Попросите агента открыть готовую работу в мастерской. В браузере выбирайте редактируемый текст на панели «Слои», оставляйте точечные или прямоугольные заметки и меняйте зарегистрированные параметры рисования. Нажмите «Обновить», чтобы пересобрать предпросмотр. Готовые версии можно сравнивать, а последнюю — экспортировать в PNG или в архив исходников.

<p align="center">
  <a href="../../assets/workbench-scientific-results.png"><img src="../../assets/workbench-scientific-results.png" width="1120" alt="Англоязычный интерфейс мастерской Code2Image Master: выделен заголовок научного графика результатов, а свойства его текста открыты на панели «Слои»"></a>
</p>

[Открыть пример Экспозиции](../../docs/execution-examples.md#how-much-evidence-fits--%E5%A4%9A%E5%B0%91%E8%AF%81%E6%8D%AE%E6%89%8D%E5%A4%9F) · [Руководство по мастерской](../../docs/workbench-guide.md)

## Галерея

**101 оригинальная работа в десяти семействах стилей.** Нажмите на изображение, чтобы получить JPEG в 2K, или на его название — чтобы увидеть исходный бриф, редактируемый код и команды повторного запуска.

[Указатель Экспозиции](../../examples/README.md) · [Библиотека стилей](../../references/style-library.md)

### Штрих, линия и фактура

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/borrowed-hands/showcase.jpg"><img src="../../assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="Два музейных реставратора передают кость под подвешенным скелетом кита"></a><br><sub><b>Графитный рисунок</b><br><a href="../../examples/borrowed-hands/README.md">Руки взаймы</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/after-the-curtain/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="Рабочий сцены поднимает цветок в пустом театре"></a><br><sub><b>Уголь</b><br><a href="../../examples/after-the-curtain/README.md">Когда занавес затих</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-blue-the-sea-sent/showcase.jpg"><img src="../../assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="Кобальтовое морское стекло между двумя камнями приливной заводи"></a><br><sub><b>Цветные карандаши</b><br><a href="../../examples/a-blue-the-sea-sent/README.md">Синева, присланная морем</a></sub></td>
    <td align="center"><a href="../../examples/spring-beneath-the-bridge/showcase.jpg"><img src="../../assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="Ласточки под клёпаным железнодорожным мостом"></a><br><sub><b>Рисунок пером</b><br><a href="../../examples/spring-beneath-the-bridge/README.md">Весна под мостом</a></sub></td>
    <td align="center"><a href="../../examples/the-wind-through-the-coats/showcase.jpg"><img src="../../assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="Двое дорожных рабочих передают оранжевую куртку на ветру"></a><br><sub><b>Маркер</b><br><a href="../../examples/the-wind-through-the-coats/README.md">Ветер сквозь куртки</a></sub></td>
    <td align="center"><a href="../../examples/night-beneath-the-surface/showcase.jpg"><img src="../../assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="Мотылёк взлетает с поросшего лишайником камня"></a><br><sub><b>Точечная штриховка</b><br><a href="../../examples/night-beneath-the-surface/README.md">Ночь под поверхностью</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="Пустая оранжерея, вид от дверного проёма. На двускатной крыше лежит снег, вверху слева не хватает стекла. Диагональ бледного золота пересекает три терракотовых горшка и два зелёных сеянца на верстаке, а за остеклением — сине-серые сугробы."></a><br><sub><b>Восковые мелки</b><br><a href="../../examples/the-greenhouse-after-the-snow/README.md">Оранжерея после снега</a></sub></td>
    <td align="center"><a href="../../examples/a-constellation-in-cold-storage/showcase.jpg"><img src="../../assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="Фонарь освещает белые туберозы в тёмной холодной комнате"></a><br><sub><b>Рисунок мелом</b><br><a href="../../examples/a-constellation-in-cold-storage/README.md">Созвездие в холодильной камере</a></sub></td>
    <td align="center"><a href="../../examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="../../assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="Раковина наутилуса в разрезе прислонена к свитку, сухие водоросли высыпаются на бумагу"></a><br><sub><b>Серебряный штифт</b><br><a href="../../examples/tides-in-a-trace-of-salt/README.md">Приливы в следе соли</a></sub></td>
    <td align="center"><a href="../../examples/a-belated-embrace/showcase.jpg"><img src="../../assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="Двое обнимаются у чемодана и вокзальных ворот, нарисованные одной непрерывной линией"></a><br><sub><b>Непрерывная линия</b><br><a href="../../examples/a-belated-embrace/README.md">Запоздалое объятие</a></sub></td>
  </tr>
</table>

### Пигмент, слои и лепка формы

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="Белая цапля взлетает с залитых водой рисовых террас в утреннем тумане"></a><br><sub><b>Акварель</b><br><a href="../../examples/the-rice-fields-hold-the-sky/README.md">Рисовые поля держат небо</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/before-the-whiteout/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="Справа тёмные ели стоят на узком скалистом островке и отражаются в неподвижной серой воде. Слева сквозь косой снег проступает еле заметный гребень, над узкой полосой бледно-голубого света."></a><br><sub><b>Гуашь</b><br><a href="../../examples/before-the-whiteout/README.md">Перед белой мглой</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-pool-in-winter/showcase.jpg"><img src="../../assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="Двое смотрителей вытаскивают красный разделитель дорожек в пустом бассейне"></a><br><sub><b>Акриловая живопись</b><br><a href="../../examples/the-pool-in-winter/README.md">Бассейн зимой</a></sub></td>
    <td align="center"><a href="../../examples/a-bell-full-of-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="Потемневший бронзовый колокол с дождевой водой в деревянной люльке на рассвете"></a><br><sub><b>Масляная живопись / импасто</b><br><a href="../../examples/a-bell-full-of-rain/README.md">Колокол, полный дождя</a></sub></td>
    <td align="center"><a href="../../examples/the-windfall/showcase.jpg"><img src="../../assets/showcase-thumbs/the-windfall.jpg" width="176" alt="Красные апельсины высыпаются из расколотого ящика на мощёный склон"></a><br><sub><b>Масляная пастель</b><br><a href="../../examples/the-windfall/README.md">Падалица</a></sub></td>
    <td align="center"><a href="../../examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="Лиса замерла там, где трава дюн встречается с последним тёплым песком в сумерках"></a><br><sub><b>Мягкая пастель</b><br><a href="../../examples/where-the-dunes-keep-the-day/README.md">Там, где дюны хранят день</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-shadow-of-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="Смотритель сметает мокрые лепестки под каменной лестницей и её тенью"></a><br><sub><b>Перо и отмывка</b><br><a href="../../examples/the-shadow-of-the-stair/README.md">Тень лестницы</a></sub></td>
    <td align="center"><a href="../../examples/the-falcons-hood/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="Подмастерье чинит кожаный клобучок, а сокол наблюдает за ним с присады"></a><br><sub><b>Яичная темпера</b><br><a href="../../examples/the-falcons-hood/README.md">Клобучок сокола</a></sub></td>
    <td align="center"><a href="../../examples/the-orchard-on-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="Рабочий в терракотовой одежде одной рукой придерживает плодовую ветвь, а другой опускает айву. Сидящий ниже рабочий в синем принимает её над плетёной корзиной. По дальним холмам тянутся ряды сада и деревни."></a><br><sub><b>Фреска</b><br><a href="../../examples/the-orchard-on-the-stair/README.md">Сад на ступенях</a></sub></td>
    <td align="center"><a href="../../examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="Глянцевый карусельный конь под рядом огней, уходящим в темноту"></a><br><sub><b>Аэрографическая иллюстрация</b><br><a href="../../examples/the-last-turn-of-the-carousel/README.md">Последний круг карусели</a></sub></td>
  </tr>
</table>

### Цветоделение, печатные формы и оттиски

<table>
  <tr>
    <td align="center"><a href="../../examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="../../assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="Трое трековых велогонщиков на вираже крытого трека, отпечатанные монохромным растром"></a><br><sub><b>Растровая печать</b><br><a href="../../examples/the-velodrome-holds-its-breath/README.md">Велодром затаил дыхание</a></sub></td>
    <td align="center"><a href="../../examples/the-winter-conservatory/showcase.jpg"><img src="../../assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="Пальма тянется через проход зимней оранжереи из железа и стекла"></a><br><sub><b>Офорт</b><br><a href="../../examples/the-winter-conservatory/README.md">Зимняя оранжерея</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-in-negative/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="Надломленная ветка гинкго с наслоёнными полупрозрачными листьями в синем и бумажно-белом"></a><br><sub><b>Цианотипия</b><br><a href="../../examples/the-garden-in-negative/README.md">Сад в негативе</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-sail-comes-down/showcase.jpg"><img src="../../assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="Двое членов команды спускают наполненный ветром парус на стоящей у причала рыбацкой лодке"></a><br><sub><b>Ксилография</b><br><a href="../../examples/the-sail-comes-down/README.md">Парус спускают</a></sub></td>
    <td align="center"><a href="../../examples/night-garden/showcase.jpg"><img src="../../assets/showcase-thumbs/night-garden.jpg" width="240" alt="Плакат «Ночной сад» в индиго и киновари: мотылёк кормится на цветке"></a><br><sub><b>Ризография</b><br><a href="../../examples/night-garden/README.md">Ночной сад</a></sub></td>
    <td align="center"><a href="../../examples/the-umbrella-crossing/showcase.jpg"><img src="../../assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="Красные и жёлтые зонты среди пешеходов на залитом дождём переходе"></a><br><sub><b>Шелкография</b><br><a href="../../examples/the-umbrella-crossing/README.md">Перекрёсток зонтов</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-field-before-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="Три лошади поворачиваются к пролому в сухой каменной стене перед снегом"></a><br><sub><b>Литография</b><br><a href="../../examples/the-field-before-snow/README.md">Поле перед снегом</a></sub></td>
    <td align="center"><a href="../../examples/the-watchmakers-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="Открытые карманные часы, выпавшая шестерёнка и чёрная ткань в приглушённом свете"></a><br><sub><b>Меццо-тинто на меди</b><br><a href="../../examples/the-watchmakers-midnight/README.md">Полночь часовщика</a></sub></td>
    <td align="center"><a href="../../examples/the-tide-erases-the-path/showcase.jpg"><img src="../../assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="Цепочка следов исчезает под передней кромкой наступающего прилива"></a><br><sub><b>Монотипия</b><br><a href="../../examples/the-tide-erases-the-path/README.md">Прилив стирает тропу</a></sub></td>
  </tr>
</table>

### Сгибы, ассамбляж и ремесленные фактуры

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-hares-between-the-rows/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="Два тёмных вырезанных из бумаги зайца: один припал к земле, другой прыгает между бледными зимними бороздами"></a><br><sub><b>Вырезание из бумаги</b><br><a href="../../examples/the-hares-between-the-rows/README.md">Зайцы между бороздами</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lost-mitten/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="Ребёнок тянется к яркой варежке в залитой дождём прачечной самообслуживания"></a><br><sub><b>Бумажный коллаж</b><br><a href="../../examples/the-lost-mitten/README.md">Потерянная варежка</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-gorge-opens/showcase.jpg"><img src="../../assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="Красный бумажный мостик через реку между сложенными из бумаги берегами"></a><br><sub><b>Бумажная скульптура</b><br><a href="../../examples/the-gorge-opens/README.md">Ущелье раскрывается</a></sub></td>
    <td align="center"><a href="../../examples/the-kingfishers-wake/showcase.jpg"><img src="../../assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="Вышитый сине-оранжевый зимородок взлетает с ряби, держа в клюве серебристую рыбу"></a><br><sub><b>Вышивка</b><br><a href="../../examples/the-kingfishers-wake/README.md">След зимородка</a></sub></td>
    <td align="center"><a href="../../examples/where-the-current-splits/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="Мозаика во весь лист: две изогнутые рыбы с раздвоенными хвостами расходятся вокруг серо-сливового камня, а вокруг тянутся длинные ряды зелёной и синей плитки."></a><br><sub><b>Мозаика</b><br><a href="../../examples/where-the-current-splits/README.md">Там, где делится течение</a></sub></td>
    <td align="center"><a href="../../examples/a-window-for-returning/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="Витражный морской пейзаж на просвет занимает весь кадр. Слева от центра парусник с красным корпусом идёт вправо между размашистыми бирюзовыми волнами к маленькому маяку, окружённому янтарными и фиолетовыми стёклами."></a><br><sub><b>Витраж</b><br><a href="../../examples/a-window-for-returning/README.md">Окно для возвращения</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-flock-through-the-pass/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="Подвесной гобелен: отара овец растекается из прохода между кипарисами"></a><br><sub><b>Гобелен уточного переплетения</b><br><a href="../../examples/the-flock-through-the-pass/README.md">Отара через перевал</a></sub></td>
    <td align="center"><a href="../../examples/the-first-blossom/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="Селадоновый рельеф во весь кадр. Толстая ребристая ветвь входит снизу слева и обрывается сломом. Более тонкий побег изгибается под сломом и, минуя мелкие бутоны, ведёт к бледному пятилепестковому цветку вверху справа."></a><br><sub><b>Глазурованный керамический рельеф</b><br><a href="../../examples/the-first-blossom/README.md">Первый цветок</a></sub></td>
    <td align="center"><a href="../../examples/the-house-above-the-ravine/showcase.jpg"><img src="../../assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="Домик и группа елей занимают верхний левый угол пейзажа из древесного маркетри. Светлые ступени спускаются к краю над тёмным обрывом. Косые полосы красноватого и светлого дерева образуют противоположные склоны и дальние гребни."></a><br><sub><b>Маркетри</b><br><a href="../../examples/the-house-above-the-ravine/README.md">Дом над оврагом</a></sub></td>
    <td align="center"><a href="../../examples/magnolia-at-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="На чёрном поле ветвь входит снизу слева и, минуя небольшой бутон, ведёт к крупному вееру перламутровых лепестков магнолии. Золотистая сердцевина цветка и три всё более мелких отдельных лепестка уводят вправо."></a><br><sub><b>Перламутровая инкрустация по лаку</b><br><a href="../../examples/magnolia-at-midnight/README.md">Магнолия в полночь</a></sub></td>
  </tr>
</table>

### Региональные изобразительные традиции

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-clouds-leave-a-passage/showcase.jpg"><img src="../../assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="Пейзаж тушью: одинокий путник на узком мосту между затянутыми туманом горами"></a><br><sub><b>Китайская живопись тушью</b><br><a href="../../examples/the-clouds-leave-a-passage/README.md">Облака оставляют проход</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="Красная стрекоза над прозрачной каплей на подвёрнутом крае сине-зелёного листа лотоса"></a><br><sub><b>Живопись гунби с плотным цветом</b><br><a href="../../examples/the-lotus-leaf-lets-go/README.md">Лист лотоса отпускает</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/before-the-deer-crosses/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="Бледный пятнистый олень стоит в профиль на узком охристом берегу слева. Его согнутая передняя нога висит над поднимающимся зелёным потоком. Мелкие островерхие скалы разрывают потёртое красное поле."></a><br><sub><b>Дуньхуанская стенопись</b><br><a href="../../examples/before-the-deer-crosses/README.md">Прежде чем олень перейдёт</a></sub></td>
    <td align="center"><a href="../../examples/the-first-ripe-berry/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="Плоская украинская петриковская роспись по тёплому фону цвета слоновой кости. Сине-зелёная птица сидит на ветви, поднимающейся снизу слева вверх направо, её длинный сужающийся хвост — под розовыми цветами. Клюв чуть-чуть не достаёт до красной ягоды на изогнутом стебле."></a><br><sub><b>Петриковская роспись</b><br><a href="../../examples/the-first-ripe-berry/README.md">Первая спелая ягода</a></sub></td>
    <td align="center"><a href="../../examples/the-vase-holds-the-spring/showcase.jpg"><img src="../../assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="Расписная складная ширма: розовые, киноварные, бледно-голубые и охристые пионы собраны в бело-синей фарфоровой вазе. Две птички смотрят друг на друга над сине-зелёным камнем, а по верхним створкам рассыпаны опавшие лепестки."></a><br><sub><b>Корейская минхва</b><br><a href="../../examples/the-vase-holds-the-spring/README.md">Ваза держит весну</a></sub></td>
    <td align="center"><a href="../../examples/the-falcon-crosses-the-court/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="Персидская миниатюра: сокол пролетает над наклонённым водоёмом между сокольничим и галереей"></a><br><sub><b>Персидская миниатюра</b><br><a href="../../examples/the-falcon-crosses-the-court/README.md">Сокол пересекает двор</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-river-remembers-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="Крупная узорчатая рыба в стиле гонд поворачивает к бурому потоку со стайкой рыб поменьше"></a><br><sub><b>Индийская живопись гонд</b><br><a href="../../examples/the-river-remembers-the-rain/README.md">Река помнит дождь</a></sub></td>
    <td align="center"><a href="../../examples/when-the-balsas-bends/showcase.jpg"><img src="../../assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="Сине-зелёная река входит снизу слева, огибает рыжеватые террасы и камни и уходит между красно-бурыми и оливковыми холмами. По берегам на волокнистой охристой бумаге растут мелкие ветвистые деревья и тростник."></a><br><sub><b>Мексиканская живопись на бумаге амате</b><br><a href="../../examples/when-the-balsas-bends/README.md">Когда Бальсас изгибается</a></sub></td>
    <td align="center"><a href="../../examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="Два развёрнутых пергаменных листа с красно-синими плющевыми бордюрами. Слева под латинской рубрикой стоит звёздный город. Справа заяц упирается лапами в гнущийся стебель и вытягивает наклонённую золотую букву O из O-образного пустого места в синей инициальной панели."></a><br><sub><b>Западноевропейская средневековая книжная миниатюра</b><br><a href="../../examples/the-hare-that-stole-the-moon/README.md">Заяц, укравший луну</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-of-green-tara/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="Живопись в стиле тибетской тханки: Зелёная Тара над лотосовым прудом и горным садом"></a><br><sub><b>Тибетская тханка</b><br><a href="../../examples/the-garden-of-green-tara/README.md">Сад Зелёной Тары</a></sub></td>
  </tr>
</table>

### Графическая композиция и вёрстка

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/after-the-factory/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="Красно-чёрный бруталистский плакат о заводе с крупными буквами и резко обрезанной осциллограммой"></a><br><sub><b>Бруталистский плакат</b><br><a href="../../examples/after-the-factory/README.md">После завода</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/at-the-edge-of-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="Плакат планетария в стиле ар-деко: ступенчатый фасад под веерообразной картой неба"></a><br><sub><b>Ар-деко</b><br><a href="../../examples/at-the-edge-of-the-sky/README.md">На краю неба</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/sound-in-space/showcase.jpg"><img src="../../assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="Плакат об акустике в стиле Баухаус: красные уходящие волны и более мелкие чёрные отражения"></a><br><sub><b>Баухаус</b><br><a href="../../examples/sound-in-space/README.md">Звук в пространстве</a></sub></td>
    <td align="center"><a href="../../examples/read-the-city/showcase.jpg"><img src="../../assets/showcase-thumbs/read-the-city.jpg" width="176" alt="Плакат в швейцарской типографике с крупным чёрным заголовком и четырьмя красными полосами маршрутов"></a><br><sub><b>Швейцарская типографика</b><br><a href="../../examples/read-the-city/README.md">Читай город</a></sub></td>
    <td align="center"><a href="../../examples/the-open-interval/showcase.jpg"><img src="../../assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="Композиция в духе Де Стейл из красного, синего, жёлтого, белого и чёрного с расширяющимся белым интервалом"></a><br><sub><b>Де Стейл</b><br><a href="../../examples/the-open-interval/README.md">Открытый интервал</a></sub></td>
    <td align="center"><a href="../../examples/side-b/showcase.jpg"><img src="../../assets/showcase-thumbs/side-b.jpg" width="176" alt="Плакат в стиле Мемфис: вращающаяся пластинка, фиолетовый фон, этикетка стороны B и коралловый зигзаг"></a><br><sub><b>Дизайн Мемфис</b><br><a href="../../examples/side-b/README.md">Сторона B</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-night-orchard/showcase.jpg"><img src="../../assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="Ботанический плакат в стиле ар-нуво: размашистые ветви кактуса и светящийся цветок рядом с надписью цвета слоновой кости"></a><br><sub><b>Ар-нуво</b><br><a href="../../examples/the-night-orchard/README.md">Сад в ночи</a></sub></td>
    <td align="center"><a href="../../examples/breath-between-bells/showcase.jpg"><img src="../../assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="Ультрамариновая надпись, убывающая от двух крупных заглавных букв B с длинным интервалом между ними"></a><br><sub><b>Типографический плакат</b><br><a href="../../examples/breath-between-bells/README.md">Дыхание между звонами</a></sub></td>
    <td align="center"><a href="../../examples/room-for-a-pause/showcase.jpg"><img src="../../assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="Минималистичный синий знак паузы на кремовом фоне с вырезанным в центре профилем человека"></a><br><sub><b>Минималистичный графический дизайн</b><br><a href="../../examples/room-for-a-pause/README.md">Место для паузы</a></sub></td>
    <td align="center"><a href="../../examples/the-still-point/showcase.jpg"><img src="../../assets/showcase-thumbs/the-still-point.jpg" width="176" alt="Кремовый просвет в волнистом поле тонких синих и оранжевых полос"></a><br><sub><b>Оп-арт</b><br><a href="../../examples/the-still-point/README.md">Точка покоя</a></sub></td>
  </tr>
</table>

### Игра персонажей и повествовательная иллюстрация

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-weight-of-the-bell/showcase.jpg"><img src="../../assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="Сцена на колокольне, обведённая тушью: звонарь упирается, удерживая канат огромного раскачивающегося колокола"></a><br><sub><b>Обводка комикса тушью</b><br><a href="../../examples/the-weight-of-the-bell/README.md">Вес колокола</a></sub></td>
    <td align="center"><a href="../../examples/the-third-dancer/showcase.jpg"><img src="../../assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="Двое танцоров берутся за руки и отбрасывают на стену репетиционного зала силуэт одного танцора побольше"></a><br><sub><b>Повествовательная силуэтная иллюстрация</b><br><a href="../../examples/the-third-dancer/README.md">Третий танцор</a></sub></td>
    <td align="center"><a href="../../examples/an-island-for-two/showcase.jpg"><img src="../../assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="Человек в оранжевом дождевике подставляет сухой камень нерешительной собачке"></a><br><sub><b>Плоская векторная иллюстрация</b><br><a href="../../examples/an-island-for-two/README.md">Остров для двоих</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/someone-left-the-light-running/showcase.jpg"><img src="../../assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="Бессловесный чёрно-белый интерьер депо. Инспектор в фуражке стоит слева от тёмного трамвая с пустыми окнами. Смотровая лампа выхватывает нижний передний фартук, одно колесо и мокрые следы обуви, подходящие снизу справа."></a><br><sub><b>Комикс в стиле нуар</b><br><a href="../../examples/someone-left-the-light-running/README.md">Кто-то оставил свет гореть</a></sub></td>
    <td align="center"><a href="../../examples/one-floor-too-high/showcase.jpg"><img src="../../assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="Курьер с красной посылкой у верхней двери замечает жильца, машущего снизу"></a><br><sub><b>Комикс в стиле ligne claire</b><br><a href="../../examples/one-floor-too-high/README.md">Этажом выше</a></sub></td>
    <td align="center"><a href="../../examples/the-last-seat-on-the-branch/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="Круглая сова тёплого цвета освобождает место на изогнутой ветке для маленькой синей птички"></a><br><sub><b>Геометрическая иллюстрация для книжки-картинки</b><br><a href="../../examples/the-last-seat-on-the-branch/README.md">Последнее место на ветке</a></sub></td>
    <td align="center"><a href="../../examples/the-city-on-mute/showcase.jpg"><img src="../../assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="Гигантский красный ключ с перечёркнутым динамиком давит на золотой колокольчик. Под его левой опорой тёмная трещина в крыше раскрывается в бледный рваный разрыв между двумя половинами сине-зелёного здания."></a><br><sub><b>Редакционная иллюстрация-метафора</b><br><a href="../../examples/the-city-on-mute/README.md">Город без звука</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/public-consultation/showcase.jpg"><img src="../../assets/showcase-thumbs/public-consultation.jpg" width="176" alt="Седовласый председатель ухмыляется за деревянной трибуной. Один конверт входит в латунную щель, другие скользят по прозрачному жёлобу, а ещё один падает в корзину для бумаг."></a><br><sub><b>Сатирическая карикатура</b><br><a href="../../examples/public-consultation/README.md">Общественные слушания</a></sub></td>
    <td align="center"><a href="../../examples/the-dandelion-takes-off/showcase.jpg"><img src="../../assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="Кремовое привидение с тянущимся лавандовым подолом сжимает согнутый зелёный стебель над склонённой ветром травой. Головка одуванчика поднимается вверх направо, роняя несколько бледных семян в фиолетовое небо."></a><br><sub><b>Чиби с целл-шейдингом</b><br><a href="../../examples/the-dandelion-takes-off/README.md">Одуванчик взлетает</a></sub></td>
    <td align="center"><a href="../../examples/the-room-that-holds-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="Поднимающаяся синяя волна возникает в зеркале в конце обычного коридора приморского пансиона"></a><br><sub><b>Сюрреалистическая иллюстрация</b><br><a href="../../examples/the-room-that-holds-the-tide/README.md">Комната, где живёт прилив</a></sub></td>
    <td align="center"><a href="../../examples/a-place-in-the-sun/showcase.jpg"><img src="../../assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="Три бессловесных кадра показывают, как работник кафе переставляет стул на солнце для вернувшегося посетителя"></a><br><sub><b>Немой комикс</b><br><a href="../../examples/a-place-in-the-sun/README.md">Место под солнцем</a></sub></td>
  </tr>
</table>

### Пространственное моделирование и свет

<table>
  <tr>
    <td align="center"><a href="../../examples/a-window-in-a-pitcher/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="Наполовину полный прозрачный кувшин искривляет синюю оконную решётку и собирает солнечный свет на каменной поверхности"></a><br><sub><b>Рендеринг преломления в прозрачных материалах</b><br><a href="../../examples/a-window-in-a-pitcher/README.md">Окно в кувшине</a></sub></td>
    <td align="center"><a href="../../examples/shelter-at-three-ten/showcase.jpg"><img src="../../assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="Маленький колёсный робот прячется под синим магазинным навесом у мокрой мостовой в тёплом свете фонаря"></a><br><sub><b>3D-иллюстрация с мягким светом</b><br><a href="../../examples/shelter-at-three-ten/README.md">Укрытие в 03:10</a></sub></td>
    <td align="center"><a href="../../examples/the-after-hours-radio/showcase.jpg"><img src="../../assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="Настольное радио в тёмной эмали с перфорированной металлической решёткой динамика и рифлёной серебристой ручкой настройки"></a><br><sub><b>Фотореалистичный предметный натюрморт</b><br><a href="../../examples/the-after-hours-radio/README.md">Радио в неурочный час</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-jar-wont-budge/showcase.jpg"><img src="../../assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="Пластилиновый енот упирается обеими лапами в красную банку варенья на кухонном столе"></a><br><sub><b>Стилистика пластилиновой анимации</b><br><a href="../../examples/the-jar-wont-budge/README.md">Банка не поддаётся</a></sub></td>
    <td align="center"><a href="../../examples/the-glaciers-blue-door/showcase.jpg"><img src="../../assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="Гранёный синий ледник перекинулся через талый ручей под большой природной аркой"></a><br><sub><b>Лоу-поли</b><br><a href="../../examples/the-glaciers-blue-door/README.md">Синяя дверь ледника</a></sub></td>
    <td align="center"><a href="../../examples/a-garden-on-three-levels/showcase.jpg"><img src="../../assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="Трёхъярусный изометрический сад на крыше с центральной цистерной, ступенями, водными каналами и садовниками"></a><br><sub><b>Изометрическая иллюстрация</b><br><a href="../../examples/a-garden-on-three-levels/README.md">Сад в три яруса</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/last-stop-in-miniature/showcase.jpg"><img src="../../assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="Освещённый трамвай-модель у пустой остановки на макете железной дороги с деревянным краем в сумерках"></a><br><sub><b>Рендеринг миниатюрного макета</b><br><a href="../../examples/last-stop-in-miniature/README.md">Конечная, в миниатюре</a></sub></td>
    <td align="center"><a href="../../examples/the-shape-of-a-note/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="Каркасная виолончель с изогнутыми деками медного цвета, синими обечайками и подсвеченной подставкой со струнами"></a><br><sub><b>Каркасный рендеринг</b><br><a href="../../examples/the-shape-of-a-note/README.md">Форма ноты</a></sub></td>
    <td align="center"><a href="../../examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="../../assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="Два подвесных троса пересекают заходящее солнце, уходя к ребристому медному навесу. Подвешенная зелёная кабина обращена к платформе, которая лестницей поднимается к освещённым воротам, а открытые стальные эстакады уходят в облака."></a><br><sub><b>Рендеринг модульного игрового окружения</b><br><a href="../../examples/the-waystation-above-the-cloudline/README.md">Станция над облаками</a></sub></td>
  </tr>
</table>

### Научная иллюстрация и визуальное объяснение

<table>
  <tr>
    <td align="center"><a href="../../examples/the-lamp-that-folds-flat/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="Инженерный чертёж двух складных панелей с лампой для чтения: согласованные ортогональные виды и три положения с размерами"></a><br><sub><b>Инженерный чертёж</b><br><a href="../../examples/the-lamp-that-folds-flat/README.md">Фолио спального места</a></sub></td>
    <td align="center"><a href="../../examples/inside-the-last-lifeboat/showcase.jpg"><img src="../../assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="Оранжевая полярная спасательная шлюпка задрана вверх на синей зыби и показана в разрезе: видны трап, сиденья и штурвал"></a><br><sub><b>Схема в разрезе</b><br><a href="../../examples/inside-the-last-lifeboat/README.md">Внутри последней шлюпки</a></sub></td>
    <td align="center"><a href="../../examples/how-much-evidence-fits/showcase.jpg"><img src="../../assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="Кривая сравнивает ранжирование по ключевым словам и ранжирование с добавленным переранжированием при бюджете в 1, 2, 4 и 8 фрагментов. При четырёх фрагментах число попаданий равно 144 и 192 из 240. Парные столбцы показывают рост доли попаданий с 80 % до 85 % на поиске фактов, с 55 % до 80 % на перефразировках и с 45 % до 75 % на вопросах со сравнением. Кольцо делит 48 промахов после переранжирования на 24 совпадения имён, 14 неверных изданий и 10 эталонных фрагментов вне пула кандидатов."></a><br><sub><b>Научные графики результатов</b><br><a href="../../examples/how-much-evidence-fits/README.md">Сколько доказательств поместится?</a></sub></td>
    <td align="center"><a href="../../examples/the-cold-ledger/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="Финансовая графика кораллового цвета под названием «Холодный гроссбух»: целая и разрезанная груша над таблицей из шести строк. Заложенный в бюджет убыток в 80 тыс. фунтов меняется на +90 тыс. от спотовых продаж фруктов, +55 тыс. от хранения по договору, −30 тыс. на электроэнергию и +25 тыс. за счёт снижения порчи — до фактической операционной прибыли в 60 тыс. фунтов. Кремовая полоса отмечает первый переход через ноль, к 10 тыс. фунтов. Зимний квартал, цифры условные."></a><br><sub><b>Финансовые и бизнес-графики</b><br><a href="../../examples/the-cold-ledger/README.md">Холодный гроссбух</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-watershed-in-morning-light/showcase.jpg"><img src="../../assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="Карта рельефа с отмывкой: два альпийских ледника, слияние их талых вод и ущелье ниже по течению"></a><br><sub><b>Карта с отмывкой рельефа</b><br><a href="../../examples/a-watershed-in-morning-light/README.md">Водосбор Серена</a></sub></td>
    <td align="center"><a href="../../examples/last-trains-through-the-bay/showcase.jpg"><img src="../../assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="Ночная схема железнодорожных маршрутов вымышленной бухты: четыре линии и общий двухпутный переход между двумя берегами"></a><br><sub><b>Схема транспортных маршрутов</b><br><a href="../../examples/last-trains-through-the-bay/README.md">Ночные рельсы Латчуотера</a></sub></td>
    <td align="center"><a href="../../examples/the-lens-comes-apart/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="Портовый сигнальный фонарь в разнесённом виде на белом фоне. Рукоятка с красным держателем подходит к бирюзовой раме снизу слева. Колесо затвора, бледная стеклянная линза и три винта разнесены вправо вдоль пунктирных осей."></a><br><sub><b>Сборочный чертёж в разнесённом виде</b><br><a href="../../examples/the-lens-comes-apart/README.md">Линза распадается</a></sub></td>
    <td align="center"><a href="../../examples/the-cistern-knows-when/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="Две цистерны в разрезе на светло-зелёном поле. При низком уровне медный поплавок опущен, противоположный конец его рычага держит тёмную прокладку над впускным отверстием, и вода бьёт дугой наружу. При полном уровне поплавок поднимается, рычаг поворачивается вокруг неподвижной оси, и прокладка закрывает впуск."></a><br><sub><b>Схемы механизмов и принципов действия</b><br><a href="../../examples/the-cistern-knows-when/README.md">Цистерна знает когда</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/who-gets-the-night-back/showcase.jpg"><img src="../../assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="Плакат изобразительной статистики на тёмно-фиолетовом фоне. Каждый символ обозначает десять уличных фонарей. Мятные фонари отбрасывают полосатые лучи вниз. Оранжевые посылают лучи вверх. Из 120 фонарей на район в Норт-Хилле переведено 100, в Ист-Уоркс — 60, в Лоу-Ки — 80. Цифры условные."></a><br><sub><b>Изобразительная статистика ISOTYPE</b><br><a href="../../examples/who-gets-the-night-back/README.md">Кому вернут ночь?</a></sub></td>
    <td align="center"><a href="../../examples/the-hour-the-city-cooled/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="Аннотированный график охлаждения для двух вымышленных городских точек с выделенным трёхчасовым разрывом между их первыми показаниями ниже 30 °C"></a><br><sub><b>Повествовательная инфографика</b><br><a href="../../examples/the-hour-the-city-cooled/README.md">Час, когда город остыл</a></sub></td>
    <td align="center"><a href="../../examples/a-boat-from-one-sheet/showcase.jpg"><img src="../../assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="Пошаговая инструкция складывания бумажного кораблика с парными угловыми метками и готовым корпусом на тёмном фоне"></a><br><sub><b>Пошаговая схема</b><br><a href="../../examples/a-boat-from-one-sheet/README.md">Бумажный кораблик</a></sub></td>
    <td align="center"><a href="../../examples/river-watch/showcase.jpg"><img src="../../assets/showcase-thumbs/river-watch.jpg" width="176" alt="Панель «Речной дозор» сравнивает уровни выше и ниже по течению, окна тревоги и почасовые показания"></a><br><sub><b>Дизайн информационной панели</b><br><a href="../../examples/river-watch/README.md">Речной дозор</a></sub></td>
  </tr>
</table>

### Пиксельные ограничения и процедурная графика

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="Ржаво-красный ремонтный трамвай с янтарными окнами и сложенным краном на заснеженной сортировочной станции в технике пиксель-арта"></a><br><sub><b>Пиксель-арт</b><br><a href="../../examples/the-last-tram-beneath-the-snow/README.md">Перед первой сменой</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/a-light-beyond-the-breakers/showcase.jpg"><img src="../../assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="Двухцветный дизеринг: маяк и море, где разбивающаяся волна разрывает веер света"></a><br><sub><b>1-битный дизеринг</b><br><a href="../../examples/a-light-beyond-the-breakers/README.md">Свет за бурунами</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/signal-through-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="Моноширинный ASCII-арт: радиомачта поднимается над ночным силуэтом города сквозь косой дождь"></a><br><sub><b>ASCII-арт</b><br><a href="../../examples/signal-through-the-rain/README.md">Сигнал сквозь дождь</a></sub></td>
    <td align="center"><a href="../../examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="Два потока мелких птиц расходятся вокруг сумеречной часовой башни и снова сходятся на фоне розового неба"></a><br><sub><b>Системы частиц и графика стайного поведения</b><br><a href="../../examples/the-flock-opens-around-the-tower/README.md">Стая обтекает башню</a></sub></td>
    <td align="center"><a href="../../examples/where-the-currents-almost-meet/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="Тонкие медные и голубые линии поля течения огибают узкий центральный карман тёмного негативного пространства"></a><br><sub><b>Генеративная графика полей течения</b><br><a href="../../examples/where-the-currents-almost-meet/README.md">Тихий плёс</a></sub></td>
    <td align="center"><a href="../../examples/the-coast-at-every-scale/showcase.jpg"><img src="../../assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="Фрактальный охристый берег с широким мысом, небольшой загнутой косой, замкнутой приливной заводью и тихим тёмным морем"></a><br><sub><b>Фрактальная графика</b><br><a href="../../examples/the-coast-at-every-scale/README.md">Возвращающийся берег</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/every-landing-is-higher/showcase.jpg"><img src="../../assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="Невозможная библиотечная лестница: четыре восходящих марша возвращаются в тот же янтарный читальный зал"></a><br><sub><b>Невозможная геометрия</b><br><a href="../../examples/every-landing-is-higher/README.md">После закрытия</a></sub></td>
    <td align="center"><a href="../../examples/on-either-side-of-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="Сцепленное замощение из куликов и рыб по диагональной границе песка и воды"></a><br><sub><b>Процедурное замощение</b><br><a href="../../examples/on-either-side-of-the-tide/README.md">Линия прилива</a></sub></td>
    <td align="center"><a href="../../examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="Оригинальное реакционно-диффузионное изображение отступающего солончака с редкими минеральными островами и плотной сине-зелёной влажной кромкой"></a><br><sub><b>Реакционно-диффузионные узоры</b><br><a href="../../examples/after-the-salt-lake-withdrew/README.md">Последняя влажная кромка</a></sub></td>
    <td align="center"><a href="../../examples/the-bridge-under-moonlight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="Бледная нитяная графика от гвоздика к гвоздику: каменный мост в лунном свете, редкие отражённые нити замыкают почти круг темноты"></a><br><sub><b>Нитяная графика</b><br><a href="../../examples/the-bridge-under-moonlight/README.md">Мост под луной</a></sub></td>
  </tr>
</table>

## Стили

**101 карточка стилей и руководств по техникам в 10 семействах.** Каждый стиль объясняет, какие визуальные признаки нужно задать, как их нарисовать и что проверить в отрисованном изображении. Карточки стилей можно комбинировать.

<details>
<summary>Штрих, линия и фактура (10)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Графитный рисунок](../../styles/graphite/STYLE.md) | Мягкие графитные тона и тонкая штриховка передают плавные повороты формы. |
| 2 | [Уголь](../../styles/charcoal/STYLE.md) | Порошковые чёрные тона образуют широкие массы теней, а светлые акценты сняты с угольного слоя. |
| 3 | [Цветные карандаши](../../styles/colored-pencil/STYLE.md) | Слои цветных штрихов следуют форме и оставляют видимой зернистость бумаги. |
| 4 | [Рисунок пером](../../styles/pen-drawing/STYLE.md) | Переменная толщина линии задаёт края, а направленная штриховка придаёт поверхности объём. |
| 5 | [Маркер](../../styles/marker/STYLE.md) | Широкие полосы скошенного наконечника описывают плоскости, с более тёмными перекрытиями между проходами. |
| 6 | [Точечная штриховка](../../styles/stippling/STYLE.md) | Тени и блики возникают за счёт изменения расстояния между отдельными точками. |
| 7 | [Восковые мелки](../../styles/crayon/STYLE.md) | Восковые штрихи цепляют выступающую зернистость бумаги, а цвет плотнее там, где сильнее нажим. |
| 8 | [Рисунок мелом](../../styles/chalk-drawing/STYLE.md) | Тонированная бумага даёт полутона, а белый мел выявляет освещённые плоскости. |
| 9 | [Серебряный штифт](../../styles/silverpoint/STYLE.md) | Тонкие серебряные линии по подготовленному грунту создают деликатные переходы тона. |
| 10 | [Непрерывная линия](../../styles/continuous-line/STYLE.md) | Одна непрерывная линия передаёт жест и возвращается петлёй, показывая перекрытия. |

</details>

<details>
<summary>Пигмент, слои и лепка формы (10)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Акварель](../../styles/watercolor/STYLE.md) | Прозрачные заливки, блики белой бумаги и сочетание чётких и растекающихся краёв. |
| 2 | [Гуашь](../../styles/gouache/STYLE.md) | Матовый кроющий цвет собирает свет и тень, а светлые акценты ложатся поверх более тёмных участков. |
| 3 | [Акриловая живопись](../../styles/acrylic/STYLE.md) | Быстро сохнущие слои допускают и прозрачные лессировки, и чёткие кроющие исправления. |
| 4 | [Масляная живопись / импасто](../../styles/oil-impasto/STYLE.md) | Насыщенные краской мазки следуют форме, а поднятые гребни краски ловят свет. |
| 5 | [Масляная пастель](../../styles/oil-pastel/STYLE.md) | Густые маслянистые краски затягиваются одна в другую, а по поверхности процарапаны резкие штрихи. |
| 6 | [Мягкая пастель](../../styles/soft-pastel/STYLE.md) | Порошковые тёплые и холодные штрихи лежат рядом и смешиваются там, где форма поворачивается. |
| 7 | [Перо и отмывка](../../styles/pen-wash/STYLE.md) | Линии туши закрепляют структуру, а полупрозрачные заливки проносят по ней свет и тень. |
| 8 | [Яичная темпера](../../styles/egg-tempera/STYLE.md) | Тонкие быстро сохнущие мазки послойно строят мягкую форму поверх светлого грунта. |
| 9 | [Фреска](../../styles/fresco/STYLE.md) | Крупные формы читаются в масштабе стены, а участки расписанной штукатурки стыкуются по контурам. |
| 10 | [Аэрографическая иллюстрация](../../styles/airbrush/STYLE.md) | Растушёванное напыление даёт плавные градиенты, а маски сохраняют отдельные края чёткими. |

</details>

<details>
<summary>Цветоделение, печатные формы и оттиски (9)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Растровая печать](../../styles/halftone/STYLE.md) | Точки стоят на регулярной сетке и меняют размер, создавая свет и тень. |
| 2 | [Офорт](../../styles/etching/STYLE.md) | Тонкие линии, отпечатанные с протравленных борозд, пересекаются и сгущаются в тень. |
| 3 | [Цианотипия](../../styles/cyanotype/STYLE.md) | Бледные силуэты лежат на фоне берлинской лазури, с более мягкими краями там, где предметы отходят от бумаги. |
| 4 | [Ксилография](../../styles/woodcut/STYLE.md) | Вырезанные белые канавки разбивают плотные пятна туши и следуют форме. |
| 5 | [Ризография](../../styles/riso/STYLE.md) | Отдельные плашечные краски перекрываются, давая дополнительные цвета и сохраняя фактуру печати. |
| 6 | [Шелкография](../../styles/screenprint/STYLE.md) | Плоские плашечные цвета сходятся по чистым краям, заданным трафаретом. |
| 7 | [Литография](../../styles/lithography/STYLE.md) | Зернистые штрихи литографского карандаша и текучие заливки тушью делят одну печатную поверхность. |
| 8 | [Меццо-тинто на меди](../../styles/mezzotint/STYLE.md) | Бархатно-чёрный фон переходит в плавный свет там, где медная доска выскоблена и заполирована. |
| 9 | [Монотипия](../../styles/monotype/STYLE.md) | Стёртая и сдвинутая краска оставляет широкие направленные следы в одном оттиске. |

</details>

<details>
<summary>Сгибы, ассамбляж и ремесленные фактуры (10)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Вырезание из бумаги](../../styles/papercut/STYLE.md) | Вырезы и перемычки невырезанной бумаги образуют единый связный силуэт. |
| 2 | [Бумажный коллаж](../../styles/paper-collage/STYLE.md) | Накладывающиеся обрывки бумаги показывают контраст резаных, рваных и наслоённых краёв. |
| 3 | [Бумажная скульптура](../../styles/paper-sculpture/STYLE.md) | Сгибы, открытые торцы листов и падающие тени выявляют глубину наслоённой бумаги. |
| 4 | [Вышивка](../../styles/embroidery/STYLE.md) | Ряды стежков следуют форме, а наслоённые нити поднимаются над поверхностью. |
| 5 | [Мозаика](../../styles/mosaic/STYLE.md) | Ряды смальты поворачиваются вместе с формой, и между ними видны швы затирки. |
| 6 | [Витраж](../../styles/stained-glass/STYLE.md) | Свинцовые профили обводят контуры между кусками цветного полупрозрачного стекла. |
| 7 | [Гобелен уточного переплетения](../../styles/brocade-tapestry/STYLE.md) | Дополнительные нити повторяют парчовые мотивы, а отдельные утки образуют гобеленовые блоки цвета. |
| 8 | [Глазурованный керамический рельеф](../../styles/ceramic-glaze-relief/STYLE.md) | Глазурь скапливается в углублённых канавках и ловит свет на выступающих краях. |
| 9 | [Маркетри](../../styles/wood-marquetry/STYLE.md) | Подогнанные заподлицо куски шпона описывают плоскости контрастом направления волокон и тона. |
| 10 | [Перламутровая инкрустация по лаку](../../styles/mother-of-pearl-lacquer/STYLE.md) | Переливчатые перламутровые вставки вспыхивают на полированном лаке, выделяя мелкие формы и контуры. |

</details>

<details>
<summary>Региональные изобразительные традиции (10)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Китайская живопись тушью](../../styles/chinese-ink/STYLE.md) | Градации туши, работа мокрой и сухой кистью и оставленная чистой бумага задают глубину. |
| 2 | [Живопись гунби с плотным цветом](../../styles/gongbi/STYLE.md) | Тонкие контуры определяют формы и перекрытия, а насыщенный цвет набирается послойными заливками. |
| 3 | [Дуньхуанская стенопись](../../styles/dunhuang-mural/STYLE.md) | Композиции в масштабе стены и минеральные краски отвечают эпохе, а на состаренных поверхностях видны потёртости и обнажённая штукатурка. |
| 4 | [Петриковская роспись](../../styles/petrykivka/STYLE.md) | Ветвящиеся кисти цветов, листьев и ягод складываются из мазков, форму которым задаёт нажим кисти. |
| 5 | [Корейская минхва](../../styles/korean-minhwa/STYLE.md) | Чёткие контуры, эмблематичные мотивы и узорные композиции придают народным сюжетам характерный ритм. |
| 6 | [Персидская миниатюра](../../styles/persian-miniature/STYLE.md) | Наклонённые дворы, составленная ярусами архитектура и тонкие контуры показывают сразу несколько частей истории. |
| 7 | [Индийская живопись гонд](../../styles/gond-painting/STYLE.md) | Ряды точек и линий заполняют живые формы, ведя взгляд вдоль тела. |
| 8 | [Мексиканская живопись на бумаге амате](../../styles/amate-painting/STYLE.md) | Фигуры с сильным контуром, кистевой цвет и открытая бумага из коры формируют пейзажи и сюжеты Герреро. |
| 9 | [Западноевропейская средневековая книжная миниатюра](../../styles/medieval-manuscript-illumination/STYLE.md) | Разлинованный текст, украшенные инициалы, сусальное золото и иллюстрированные поля делят страницу рукописи. |
| 10 | [Тибетская тханка](../../styles/tibetan-thangka/STYLE.md) | Священные фигуры на ткани следуют установленным пропорциям, атрибутам и расположению. |

</details>

<details>
<summary>Графическая композиция и вёрстка (10)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Бруталистский плакат](../../styles/brutalist-poster/STYLE.md) | Огромные буквы, открытые модульные сетки и резкие обрезы задают плакату прямолинейную визуальную иерархию. |
| 2 | [Ар-деко](../../styles/art-deco/STYLE.md) | Ступенчатые и лучевые узоры перекликаются в силуэтах, бордюрах и надписях. |
| 3 | [Баухаус](../../styles/bauhaus/STYLE.md) | Шрифт, геометрические формы и фотографии делят макет за счёт смены масштаба и положения. |
| 4 | [Швейцарская типографика](../../styles/swiss-typography/STYLE.md) | Асимметричный макет выравнивает информацию по общим колонкам и базовым линиям. |
| 5 | [Де Стейл](../../styles/de-stijl/STYLE.md) | Горизонтальные и вертикальные линии обрамляют неравные цветные прямоугольники и открытое пространство. |
| 6 | [Дизайн Мемфис](../../styles/memphis-design/STYLE.md) | Смещённые от центра формы, контрастные цвета и игривые узоры задают макету бодрый ритм. |
| 7 | [Ар-нуво](../../styles/art-nouveau/STYLE.md) | Органичные кривые переходят от сюжета в рамку и надписи. |
| 8 | [Типографический плакат](../../styles/typographic-poster/STYLE.md) | Формы букв, переносы строк и интервалы делают слова главным изображением. |
| 9 | [Минималистичный графический дизайн](../../styles/minimalist-graphic-design/STYLE.md) | Единственный визуальный контраст и щедрые отступы направляют внимание к одному сообщению. |
| 10 | [Оп-арт](../../styles/op-art/STYLE.md) | Локальные сдвиги в повторяющейся сетке заставляют плоскую поверхность вздуваться, проваливаться или двигаться. |

</details>

<details>
<summary>Игра персонажей и повествовательная иллюстрация (11)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Обводка комикса тушью](../../styles/comic-inking/STYLE.md) | Сходящие на нет линии туши, плотные чёрные пятна и намеренные белые разрывы передают вес и движение. |
| 2 | [Повествовательная силуэтная иллюстрация](../../styles/silhouette-narrative/STYLE.md) | Плотные силуэты, точки касания и просветы между конечностями делают действие читаемым. |
| 3 | [Плоская векторная иллюстрация](../../styles/flat-vector-illustration/STYLE.md) | Перекрывающиеся плоские цветовые формы и ясное негативное пространство передают жесты и глубину. |
| 4 | [Комикс в стиле нуар](../../styles/noir-comics/STYLE.md) | Глубокие монохромные тени и выборочный свет раскрывают ровно столько, сколько нужно для напряжения. |
| 5 | [Комикс в стиле ligne claire](../../styles/ligne-claire/STYLE.md) | Ровные контуры и плоские цвета делают фигуры, реквизит и окружение одинаково читаемыми. |
| 6 | [Геометрическая иллюстрация для книжки-картинки](../../styles/geometric-picture-book/STYLE.md) | Небольшой набор повторяющихся форм сохраняет узнаваемость персонажей в разных позах и на разных страницах. |
| 7 | [Редакционная иллюстрация-метафора](../../styles/editorial-metaphor/STYLE.md) | Неожиданное взаимодействие привычных предметов делает отвлечённый тезис видимым. |
| 8 | [Сатирическая карикатура](../../styles/caricature/STYLE.md) | Выборочное преувеличение черты, выражения или позы делает характер и сатиру читаемыми. |
| 9 | [Чиби с целл-шейдингом](../../styles/cel-shading/STYLE.md) | Увеличенные головы, компактные тела и чёткие блоки тени придают персонажам вид чиби. |
| 10 | [Сюрреалистическая иллюстрация](../../styles/surreal-illustration/STYLE.md) | Невозможная смена масштаба, личности или пространства удерживается последовательной перспективой и светом. |
| 11 | [Немой комикс](../../styles/wordless-sequential-art/STYLE.md) | Повторяющийся реквизит и направления взглядов визуально ведут историю от кадра к кадру. |

</details>

<details>
<summary>Пространственное моделирование и свет (9)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Рендеринг преломления в прозрачных материалах](../../styles/transparent-refraction/STYLE.md) | Смещённые детали фона и изменения оттенка выявляют форму и толщину прозрачного предмета. |
| 2 | [3D-иллюстрация с мягким светом](../../styles/soft-3d/STYLE.md) | Широкие источники света и мягкие контактные тени показывают, как смыкаются смоделированные формы. |
| 3 | [Фотореалистичный предметный натюрморт](../../styles/product-still-life/STYLE.md) | Выверенные студийные отражения определяют отделку, фаски и профиль изделия. |
| 4 | [Стилистика пластилиновой анимации](../../styles/claymation/STYLE.md) | Вылепленные руками поверхности, видимые стыки и примятые точки касания выдают пластилиновых кукол. |
| 5 | [Лоу-поли](../../styles/low-poly/STYLE.md) | Силуэт задаёт небольшое число граней, а свет разделяет их. |
| 6 | [Изометрическая иллюстрация](../../styles/isometric/STYLE.md) | Три одинаково сокращённые оси сохраняют параллельность рёбер и единый масштаб на любой глубине. |
| 7 | [Рендеринг миниатюрного макета](../../styles/miniature-diorama/STYLE.md) | Физическая подставка, мелкий реквизит и выборочная резкость заставляют сцену читаться как миниатюра. |
| 8 | [Каркасный рендеринг](../../styles/wireframe-rendering/STYLE.md) | Видимые линии сетки прослеживают кривизну поверхности и изменения сечения. |
| 9 | [Рендеринг модульного игрового окружения](../../styles/modular-game-environment/STYLE.md) | Переиспользуемые 3D-модули складываются в проходимое пространство, а ориентиры, освещение и перепады высот подсказывают маршрут. |

</details>

<details>
<summary>Научная иллюстрация и визуальное объяснение (12)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Инженерный чертёж](../../styles/blueprint/STYLE.md) | Выровненные ортогональные виды и размерные линии задают один и тот же объект с нескольких сторон. |
| 2 | [Схема в разрезе](../../styles/cutaway-diagram/STYLE.md) | Выбранный разрез открывает внутренние каналы и контакты внутри собранного изделия. |
| 3 | [Научные графики результатов](../../styles/scientific-results-figures/STYLE.md) | Наблюдения, оценки эффекта и неопределённость показаны в сопоставимых шкалах, с ясной единицей анализа. |
| 4 | [Финансовые и бизнес-графики](../../styles/financial-business-charts/STYLE.md) | Единые показатели и базовые уровни позволяют сравнивать факт, бюджет, прогноз или факторы изменения. |
| 5 | [Карта с отмывкой рельефа](../../styles/shaded-relief-map/STYLE.md) | Отмывка поверхности рельефа делает читаемыми хребты, долины и водосборы. |
| 6 | [Схема транспортных маршрутов](../../styles/transit-map/STYLE.md) | Упрощённые маршруты и отдельные знаки пересадок позволяют легко проследить линию между станциями. |
| 7 | [Сборочный чертёж в разнесённом виде](../../styles/exploded-assembly/STYLE.md) | Детали разнесены вдоль осей сборки, так что их положение и соединения остаются понятными. |
| 8 | [Схемы механизмов и принципов действия](../../styles/mechanism-principle-diagrams/STYLE.md) | Стрелки, контакты и пути сигнала показывают, как входное воздействие порождает отклик. |
| 9 | [Изобразительная статистика ISOTYPE](../../styles/isotype/STYLE.md) | Повторяющиеся пиктограммы обозначают одинаковое количество, заданное в легенде единицы. |
| 10 | [Повествовательная инфографика](../../styles/data-story/STYLE.md) | Последовательность снабжённых пояснениями сравнений ведёт читателя от данных к выводу. |
| 11 | [Пошаговая схема](../../styles/step-by-step-diagram/STYLE.md) | Последовательные кадры показывают, что делать и как должен выглядеть каждый завершённый шаг. |
| 12 | [Дизайн информационной панели](../../styles/data-dashboard/STYLE.md) | Текущие значения, базовые уровни и тренды расставлены так, чтобы их можно было быстро просмотреть и сравнить. |

</details>

<details>
<summary>Пиксельные ограничения и процедурная графика (10)</summary>

| # | Карточка стиля | Признаки стиля |
| ---: | --- | --- |
| 1 | [Пиксель-арт](../../styles/pixel-art/STYLE.md) | Продуманные скопления цвета на фиксированной пиксельной сетке строят силуэт и детали. |
| 2 | [1-битный дизеринг](../../styles/one-bit-dither/STYLE.md) | Два значения пикселя дают промежуточные тона за счёт узорных изменений плотности. |
| 3 | [ASCII-арт](../../styles/ascii-art/STYLE.md) | Моноширинные символы создают светотень и направление формой и плотностью начертания. |
| 4 | [Системы частиц и графика стайного поведения](../../styles/particle-flocking/STYLE.md) | Множество мелких частиц выстраивается, собирается и распадается в более крупные движущиеся формы. |
| 5 | [Генеративная графика полей течения](../../styles/flow-field/STYLE.md) | Кривые линии следуют полю направлений, образуя связные потоки, завихрения и разрывы. |
| 6 | [Фрактальная графика](../../styles/fractal-art/STYLE.md) | Формы, порождённые одним и тем же правилом, повторяются в разных масштабах. |
| 7 | [Невозможная геометрия](../../styles/impossible-geometry/STYLE.md) | Локально правдоподобные соединения образуют структуру, которая не может существовать целиком. |
| 8 | [Процедурное замощение](../../styles/voronoi/STYLE.md) | Совпадающие контуры, плитки замещения или ячейки Вороного покрывают плоскость без зазоров. |
| 9 | [Реакционно-диффузионные узоры](../../styles/reaction-diffusion/STYLE.md) | Связанные процессы диффузии порождают пятна, ветвящиеся полосы или лабиринтные узоры. |
| 10 | [Нитяная графика](../../styles/string-art/STYLE.md) | Прямые нити между гвоздиками строят кривые огибающие и затенённые области за счёт перекрытий. |

</details>

[Все карточки стилей](../../references/style-library.md)

## Инструменты и техники

**61 инструмент и техника.** Ваш агент может комбинировать инструменты под конкретную работу и под нужные вам файлы.

<details>
<summary>Построение сцены, камеры и свет (8)</summary>

| Инструмент | Что делает |
| --- | --- |
| [Three.js](../../catalog/references/threejs.md) | Строит браузерные 3D-сцены на JavaScript и сравнивает ракурсы камеры. |
| [Babylon.js](../../catalog/references/babylonjs.md) | Строит интерактивные 3D-сцены с физически корректными материалами и экспортирует поддерживаемые ассеты в GLB. |
| [Blender Python](../../catalog/references/blender.md) | Скриптует геометрию, камеры, материалы и свет для офлайн-рендеринга. |
| [Mitsuba](../../catalog/references/mitsuba.md) | Рассчитывает перенос света сквозь стекло и рассеивающие среды. |
| [POV-Ray](../../catalog/references/pov-ray.md) | Трассирует лучи в сценах из аналитической геометрии и булевых тел. |
| [OpenSCAD](../../catalog/references/openscad.md) | Описывает в коде тела с размерами и экспортирует геометрию для разрезов и проекций. |
| [FreeCAD](../../catalog/references/freecad.md) | Строит параметрические детали и сборки из эскизов с размерами. |
| [Zdog](../../catalog/references/zdog.md) | Строит скруглённые псевдо-3D-формы из толстых контуров и вращающихся групп. |

</details>

<details>
<summary>Штрихи, текстуры и процедурная графика (15)</summary>

| Инструмент | Что делает |
| --- | --- |
| [p5.js](../../catalog/references/p5js.md) | Генерирует узоры и анимации из скетчей на JavaScript. |
| [p5.brush](../../catalog/references/p5-brush.md) | Рисует акварельные заливки, штриховку и карандашные следы кистями на WebGL2. |
| [Rough.js](../../catalog/references/roughjs.md) | Придаёт формам эскизные контуры и штриховку. |
| [Canvas 2D](../../catalog/references/canvas2d.md) | Рисует штрихи и пиксель-арт прямо на холсте в браузере. |
| [canvas-sketch](../../catalog/references/canvas-sketch.md) | Управляет печатными размерами, зерном случайности и таймингом кадров для скетчей на JavaScript. |
| [Pillow](../../catalog/references/pillow.md) | Рисует пиксельные кластеры, красит маски и собирает растровую графику на Python. |
| [NumPy](../../catalog/references/numpy.md) | Вычисляет зернистость бумаги, поля пигмента и маски как массивы. |
| [Processing](../../catalog/references/processing.md) | Генерирует отдельные кадры или их последовательности в режиме Java. |
| [openFrameworks](../../catalog/references/openframeworks.md) | Рисует полилинии, меши и графику на GPU в C++. |
| [Cinder](../../catalog/references/cinder.md) | Строит графику на C++ из переиспользуемой геометрии и шейдеров OpenGL. |
| [nannou](../../catalog/references/nannou.md) | Превращает состояния симуляции в геометрию и снимает кадры на Rust. |
| [GLSL/WebGL](../../catalog/references/glsl-webgl.md) | Генерирует текстуры, поля расстояний и материалы вершинными и фрагментными шейдерами. |
| [WGSL/WebGPU](../../catalog/references/wgsl-webgpu.md) | Выполняет расчёты полей на GPU и строит графику в несколько проходов. |
| [regl](../../catalog/references/regl.md) | Использует переиспользуемые команды рисования на JavaScript для повторяющейся отрисовки в WebGL и обновления текстур. |
| [SkSL](../../catalog/references/sksl.md) | Добавляет собственные материалы и пиксельные эффекты внутри Skia. |

</details>

<details>
<summary>Контуры, слои и редактируемая графика (14)</summary>

| Инструмент | Что делает |
| --- | --- |
| [SVG](../../catalog/references/svg.md) | Сохраняет векторные контуры, группы и живой текст редактируемыми. |
| [SVG.js](../../catalog/references/svgjs.md) | Создаёт и настраивает отдельные элементы SVG на JavaScript. |
| [svgwrite](../../catalog/references/svgwrite.md) | Пишет контуры SVG, переиспользуемые символы и текст из данных на Python. |
| [drawsvg](../../catalog/references/drawsvg.md) | Строит векторные кривые, области отсечения и переиспользуемые определения на Python. |
| [Paper.js](../../catalog/references/paperjs.md) | Правит рукоятки кривых Безье и объединяет формы булевыми операциями над контурами. |
| [Fabric.js](../../catalog/references/fabricjs.md) | Создаёт перетаскиваемые объекты на холсте и сохраняет редактируемую сцену в JSON. |
| [Konva](../../catalog/references/konva.md) | Раскладывает формы по слоям холста и добавляет маркеры выделения и изменения размера. |
| [Two.js](../../catalog/references/twojs.md) | Управляет 2D-формами и группами в одном дереве сцены для SVG, Canvas или WebGL. |
| [PixiJS](../../catalog/references/pixijs.md) | Группирует 2D-спрайты в контейнеры и переиспользует текстуры из атласов. |
| [Luxor.jl](../../catalog/references/luxor.md) | Строит точные 2D-контуры и преобразования на Julia. |
| [Illustrator](../../catalog/references/illustrator.md) | Создаёт редактируемые контуры, текстовые блоки и монтажные области в родных файлах AI. |
| [Inkscape](../../catalog/references/inkscape.md) | Доводит кривые SVG, отдельные объекты и текст. |
| [Aseprite](../../catalog/references/aseprite.md) | Правит спрайтовую графику с фиксированной палитрой, слоями и отдельными кадрами анимации. |
| [Krita](../../catalog/references/krita.md) | Сохраняет цифровую живопись редактируемой в виде многослойных растровых документов. |

</details>

<details>
<summary>Типографика, графики и схемы (19)</summary>

| Инструмент | Что делает |
| --- | --- |
| [HTML/CSS](../../catalog/references/html-css.md) | Верстает плакаты и страницы с живым текстом и слоями изображений. |
| [Typst](../../catalog/references/typst.md) | Набирает формулы, иллюстрации и подписи на нескольких страницах. |
| [TikZ/PGF](../../catalog/references/tikz.md) | Рисует привязанные векторные схемы внутри документов TeX. |
| [Asymptote](../../catalog/references/asymptote.md) | Рисует математические кривые, геометрические чертежи и подписи формул по точным координатам. |
| [Matplotlib](../../catalog/references/matplotlib.md) | Создаёт статичные научные иллюстрации с выверенными осями и аннотациями на Python. |
| [Seaborn](../../catalog/references/seaborn.md) | Показывает распределения и сравнивает группы статистическими графиками и фасетами. |
| [R](../../catalog/references/r.md) | Считает статистику и строит графики средствами базовой графики R. |
| [ggplot2](../../catalog/references/ggplot2.md) | Собирает графики в R из слоёв геометрий, шкал и фасетов. |
| [Gnuplot](../../catalog/references/gnuplot.md) | Строит функции и измерения со скриптовыми осями и диапазонами. |
| [D3](../../catalog/references/d3.md) | Связывает данные с графическими примитивами для собственной браузерной графики и аннотаций. |
| [ECharts](../../catalog/references/echarts.md) | Строит браузерные графики и дашборды с согласованными легендами и шкалами времени. |
| [Plotly](../../catalog/references/plotly.md) | Создаёт интерактивные графики с масштабированием, значениями при наведении и несколькими панелями. |
| [Bokeh](../../catalog/references/bokeh.md) | Связывает выделения между браузерными графиками с общим источником данных. |
| [Observable Plot](../../catalog/references/observable-plot.md) | Собирает объясняющие графики из примитивов, фасетов и слоёв аннотаций. |
| [Vega](../../catalog/references/vega.md) | Задаёт поток данных графика, примитивы, шкалы и взаимодействия. |
| [Vega-Lite](../../catalog/references/vega-lite.md) | Описывает слои, сравнения и фасеты графика лаконичной спецификацией. |
| [Mermaid](../../catalog/references/mermaid.md) | Описывает потоки, последовательности и переходы состояний текстом. |
| [Graphviz](../../catalog/references/graphviz.md) | Автоматически раскладывает графы по узлам, рёбрам и ограничениям. |
| [D2](../../catalog/references/d2.md) | Описывает архитектурные схемы именованными контейнерами и связями. |

</details>

<details>
<summary>Композитинг, растеризация и экспорт (5)</summary>

| Инструмент | Что делает |
| --- | --- |
| [resvg](../../catalog/references/resvg.md) | Отрисовывает подготовленный SVG в PNG в целевом размере. |
| [ImageMagick](../../catalog/references/imagemagick.md) | Обрезает, склеивает и обрабатывает растровые изображения и альфа-каналы из командной строки. |
| [Cairo](../../catalog/references/cairo.md) | Переиспользует контуры, отсечения и команды композитинга для PNG, SVG и PDF. |
| [Skia](../../catalog/references/skia.md) | Накладывает контуры и слои изображений с фильтрами или записывает команды для воспроизведения. |
| [GIMP](../../catalog/references/gimp.md) | Сводит выбранные области с редактируемыми растровыми слоями и масками. |

</details>

[Подбор инструментов и техник](../../references/tool-selection.md)

## Типографика

**31 шрифтовой ресурс, 25 гарнитур, восемь языков.** В каталоге указаны языковое покрытие, роли текста, стилевые теги и рекомендуемые сочетания.

<p align="center">
  <a href="../../assets/font-specimens.png"><img src="../../assets/font-specimens.png" width="1120" alt="Три гарнитуры для каждого из восьми языков: упрощённый китайский, японский, корейский, арабский, английский, французский, испанский и русский"></a>
</p>

[Руководство по шрифтам](../../fonts/README.md)

## Ресурсы

| Путь | Содержимое |
| --- | --- |
| [Документация](../../docs/README.md) | Установка, разборы работ Экспозиции, руководство по мастерской и технические контракты |
| [Точка входа Skill](../../SKILL.md) | Процесс рисования и справочники методов |
| [Процесс рисования](../../references/workflow.md) | От брифа и композиционных эскизов до независимого разбора и финальной правки |
| [Указатель Экспозиции](../../examples/README.md) | Изображения в 2K, промпты, редактируемый исходный код и инструкции по повторному запуску |
| [Примеры выполнения](../../docs/execution-examples.md) | Команды для повторного запуска работ Экспозиции и открытия готового изображения в мастерской |
| [Руководство по мастерской](../../docs/workbench-guide.md) | Правка слоёв и параметров, заметки, сравнение версий и экспорт |
| [Библиотека стилей](../../references/style-library.md) | Карточки стилей и заметки о техниках |
| [Справочник инструментов](../../catalog/references/) | Инструменты рисования и технические руководства |
| [Руководство по шрифтам](../../fonts/README.md) | Каталог шрифтов и шрифты мастерской |
| [Команды запуска](../../runtime/README.md) | Локальный раннер, настройка зависимостей и инструменты экспорта |

[Лицензия Apache 2.0](../../LICENSE) · [Уведомления о стороннем ПО](../../THIRD_PARTY_NOTICES.md)
