<h1 align="center">🖼️ Code2Image Master</h1>

<div dir="rtl">

<p align="center">
  <strong>حزمة أدوات قوية في هيئة Skill تتيح لوكلاء البرمجة تحويل أفكارك إلى أعمال فنية قابلة للتحرير.</strong>
</p>

<p align="center">
  <a href="#أبرز-المزايا">أبرز المزايا</a> ·
  <a href="#المجتمع">المجتمع</a> ·
  <a href="#التثبيت">التثبيت</a> ·
  <a href="#البدء-السريع">البدء السريع</a> ·
  <a href="#طاولة-العمل">طاولة العمل</a> ·
  <a href="#المعرض">المعرض</a> ·
  <a href="#الأساليب">الأساليب</a> ·
  <a href="#الأدوات-والتقنيات">الأدوات والتقنيات</a> ·
  <a href="#الخطوط-والتنضيد">الخطوط والتنضيد</a> ·
  <a href="../../docs/README.md">الوثائق</a>
</p>

<p align="center">
  <a href="../../README.md"><kbd>English</kbd></a>
  <a href="README.zh-CN.md"><kbd>简体中文</kbd></a>
  <a href="README.zh-Hant.md"><kbd>繁體中文</kbd></a>
  <a href="README.ja.md"><kbd>日本語</kbd></a>
  <a href="README.ko.md"><kbd>한국어</kbd></a>
  <a href="README.fr.md"><kbd>Français</kbd></a>
  <a href="README.es.md"><kbd>Español</kbd></a>
  <a href="README.ru.md"><kbd>Русский</kbd></a>
  <kbd><strong>العربية</strong></kbd>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## أبرز المزايا

- **يدعم 101 أسلوب فني، و61 أداة وتقنية، و31 خطًا عبر 8 لغات.** الفنون الجميلة والتصميم الجرافيكي والتصوير العلمي والمشاهد 3D في حزمة أدوات واحدة.
- **ابدأ بمسودة، وأتقن النسخة النهائية على جولات.** يحدّد وكلاء مراجعة مستقلون مواضع الخلل في العمل الفني بعد تصييره، فيراجعه وكيل الرسم ويعيد تصييره ويعيد تقديمه.
- **شكِّل الصورة بالحساب.** جرّب زوايا الكاميرا في الفضاء 3D، وحُلّ الوضعيات بالحركيات العكسية، واحسب الحجب والإضاءة والاستناد والتشوّه والانكسار وشكل السوائل.
- **حرِّر العمل الفني في متصفحك.** عدّل النصوص، وحرّك الطبقات، واضبط المعاملات، وثبّت الملاحظات على لوحة الرسم مباشرة.



## المجتمع

أعمال صنعها المجتمع باستخدام Code2Image Master:

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="../../assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="صورة فوتوغرافية لأزهار الكوزموس والأقحوان تتدلى فوق جدار أبيض، وتحتها المشهد نفسه مُعاد رسمه بالباستيل الزيتي مع عبارة Bloom where you are planted بخط اليد"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">تعريف Easya على X</a>: صور فوتوغرافية أُعيد رسمها كبطاقات بريدية بالباستيل الزيتي، كل واحدة بعبارة مكتوبة بخط اليد وختم أحمر. حصد المنشور <b>45K+</b> مشاهدة و<b>1K+</b> إعجاب.
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="../../assets/community/sharedinventions-style-gallery.jpg" width="135" alt="صفحة معرض أساليب Code2Image، وتعرض شبكة من الصور النموذجية لأساليب عائلة Marks, lines and grain"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">معرض أساليب Code2Image</a>: يعرض Shared Inventions مكتبة الأساليب كاملة في صفحة واحدة، مع صورة نموذجية لكل أسلوب من الأساليب الـ101 تربطها ببطاقة الأسلوب التي رُسمت منها.
</td>
</tr>
</table>

هل رسمت شيئًا به؟ افتح طلب سحب وأضفه هنا!

## التثبيت

### التثبيت عبر الوكلاء

الصق هذا في Codex أو Claude Code. وبمجرد أن يتحقق من التثبيت، انتقل مباشرة إلى [البدء السريع](#البدء-السريع).

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>التثبيت عبر NPX Skills</strong></summary>

الطريقة المفضّلة لتثبيت Code2Image Master بنفسك. ستحتاج إلى Node.js 22 أو أحدث وإلى npm.

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

The Skill lands in `.agents/skills/code2image-master`. Install its runtime dependencies from there.

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>التثبيت اليدوي</strong></summary>

نفّذ هذه الأوامر لتنزيل المستودع وتثبيت اعتمادياته. ستحتاج إلى Git وNode.js 22 أو أحدث وnpm.

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

من جذر المستودع، سجّل الـ Skill بالأمر الخاص بالمضيف الذي تستخدمه.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

تحقّق من التثبيت بالبحث عن أسلوب الجرافيت.

```sh
node scripts/c2i.mjs styles show graphite
```

[دليل التثبيت](../../docs/installation.md)

</details>

## البدء السريع

### أنشئ صورة

امنح وكيل البرمجة أول مشهد يرسمه بلصق الموجّه التالي.

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### أعِد تشغيل عمل من معرض الأعمال

يتضمّن كل عمل في معرض الأعمال مصدره وتعليمات إعادة تشغيله الخاصة به. لإعادة تشغيل [أيادٍ مُعارة](../../examples/borrowed-hands/README.md)، نفّذ هذه الأوامر من جذر المستودع.

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[جميع أعمال المعرض](../../examples/README.md)

## طاولة العمل

اطلب من وكيلك فتح عمل فني مكتمل في طاولة العمل. في المتصفح، حدّد النصوص القابلة للتحرير من لوحة الطبقات، وأضف ملاحظات نقطية أو مستطيلة، واضبط معاملات الرسم المسجَّلة. انقر Update لإعادة توليد المعاينة. ويمكنك مقارنة النسخ المكتملة وتصدير أحدثها بصيغة PNG أو كحزمة مصدر.

<p align="center">
  <a href="../../assets/workbench-scientific-results.png"><img src="../../assets/workbench-scientific-results.png" width="1120" alt="طاولة عمل Code2Image Master بالإنجليزية، وقد حُدّد فيها عنوان شكل نتائج علمية وفُتحت خصائص نصه في لوحة الطبقات"></a>
</p>

[افتح مثالاً من معرض الأعمال](../../docs/execution-examples.md#how-much-evidence-fits--%E5%A4%9A%E5%B0%91%E8%AF%81%E6%8D%AE%E6%89%8D%E5%A4%9F) · [دليل طاولة العمل](../../docs/workbench-guide.md)

## المعرض

**101 عمل فني أصلي موزّعة على عشر عائلات أسلوبية.** انقر أي صورة للحصول على نسخة JPEG بدقة 2K، أو انقر عنوانها للاطلاع على الموجز الأصلي والمصدر القابل للتحرير وأوامر إعادة التشغيل.

[فهرس معرض الأعمال](../../examples/README.md) · [مكتبة الأساليب](../../references/style-library.md)

### العلامات والخطوط والحُبيبات

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/borrowed-hands/showcase.jpg"><img src="../../assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="مرمِّمان في متحف يتناولان عظمة تحت هيكل حوت معلّق"></a><br><sub><b>رسم بقلم الجرافيت</b><br><a href="../../examples/borrowed-hands/README.md">أيادٍ مُعارة</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/after-the-curtain/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="عامل مسرح يلتقط زهرة في مسرح خالٍ"></a><br><sub><b>الفحم</b><br><a href="../../examples/after-the-curtain/README.md">حين أسدل الستار صمته</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-blue-the-sea-sent/showcase.jpg"><img src="../../assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="زجاج بحري بلون الكوبالت بين صخرتين في بِركة مدّ"></a><br><sub><b>أقلام ملونة</b><br><a href="../../examples/a-blue-the-sea-sent/README.md">زرقة أرسلها البحر</a></sub></td>
    <td align="center"><a href="../../examples/spring-beneath-the-bridge/showcase.jpg"><img src="../../assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="سنونوات تحت جسر سكة حديد مبرشم"></a><br><sub><b>الرسم بالقلم الحبر</b><br><a href="../../examples/spring-beneath-the-bridge/README.md">ربيع تحت الجسر</a></sub></td>
    <td align="center"><a href="../../examples/the-wind-through-the-coats/showcase.jpg"><img src="../../assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="عاملا طريق يتناولان سترة برتقالية في مهبّ الريح"></a><br><sub><b>أقلام التحديد</b><br><a href="../../examples/the-wind-through-the-coats/README.md">الريح في المعاطف</a></sub></td>
    <td align="center"><a href="../../examples/night-beneath-the-surface/showcase.jpg"><img src="../../assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="فراشة ليلية تنطلق عن حجر يكسوه الأشنُ"></a><br><sub><b>التنقيط</b><br><a href="../../examples/night-beneath-the-surface/README.md">ليل تحت السطح</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="بيت زجاجي خالٍ يُرى من المدخل. يغطي الثلج السقف المائل حول لوح زجاجي مفقود في الأعلى إلى اليسار. ويعبر خطٌّ قُطري من الذهب الشاحب ثلاث أصص من الفخار وشتلتين خضراوين على منضدة عمل، وتمتد خلف الزجاج أكوام ثلج زرقاء رمادية."></a><br><sub><b>أقلام الشمع</b><br><a href="../../examples/the-greenhouse-after-the-snow/README.md">البيت الزجاجي بعد الثلج</a></sub></td>
    <td align="center"><a href="../../examples/a-constellation-in-cold-storage/showcase.jpg"><img src="../../assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="مصباح يدوي يضيء زهور مسك الليل البيضاء في غرفة تبريد مظلمة"></a><br><sub><b>الرسم بالطباشير</b><br><a href="../../examples/a-constellation-in-cold-storage/README.md">كوكبة في مخزن بارد</a></sub></td>
    <td align="center"><a href="../../examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="../../assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="صدفة نوتيلوس مقطوعة مُسنَدة إلى لفافة ورقية، وأعشاب بحرية جافة تنساب على الورق"></a><br><sub><b>الرسم بالفضة</b><br><a href="../../examples/tides-in-a-trace-of-salt/README.md">مدٌّ في أثر من ملح</a></sub></td>
    <td align="center"><a href="../../examples/a-belated-embrace/showcase.jpg"><img src="../../assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="شخصان يتعانقان قرب حقيبة سفر وبوابات محطة، مرسومان بخط واحد متصل"></a><br><sub><b>الخط المتصل</b><br><a href="../../examples/a-belated-embrace/README.md">عناق متأخر</a></sub></td>
  </tr>
</table>

### الصِّبغة والطبقات والتجسيم

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="بلشون أبيض يحلّق من مدرجات أرز مغمورة بالماء في ضباب الصباح"></a><br><sub><b>الألوان المائية</b><br><a href="../../examples/the-rice-fields-hold-the-sky/README.md">حقول الأرز تحتضن السماء</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/before-the-whiteout/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="إلى اليمين، تقف أشجار تنوب داكنة على جزيرة صخرية ضيقة وتنعكس في ماء رمادي ساكن. ويظهر نتوء جبلي خافت من وراء الثلج المائل إلى اليسار، فوق شريط ضيق من ضوء أزرق شاحب."></a><br><sub><b>الغواش</b><br><a href="../../examples/before-the-whiteout/README.md">قبل العاصفة البيضاء</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-pool-in-winter/showcase.jpg"><img src="../../assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="قيّمان يجمعان فاصل مسارات أحمر في مسبح خالٍ"></a><br><sub><b>التصوير بالأكريليك</b><br><a href="../../examples/the-pool-in-winter/README.md">المسبح في الشتاء</a></sub></td>
    <td align="center"><a href="../../examples/a-bell-full-of-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="جرس برونزي عتيق يحتفظ بماء المطر في حمّالة خشبية عند الفجر"></a><br><sub><b>التصوير الزيتي / الإمباستو</b><br><a href="../../examples/a-bell-full-of-rain/README.md">جرس مليء بالمطر</a></sub></td>
    <td align="center"><a href="../../examples/the-windfall/showcase.jpg"><img src="../../assets/showcase-thumbs/the-windfall.jpg" width="176" alt="برتقال دموي يتدحرج من صندوق متشقق على منحدر مرصوف بالحصى"></a><br><sub><b>الباستيل الزيتي</b><br><a href="../../examples/the-windfall/README.md">ما أسقطته الريح</a></sub></td>
    <td align="center"><a href="../../examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="ثعلب يتوقف حيث يلتقي عشب الكثبان بآخر رمل دافئ عند الغسق"></a><br><sub><b>الباستيل الطري</b><br><a href="../../examples/where-the-dunes-keep-the-day/README.md">حيث تحفظ الكثبان النهار</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-shadow-of-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="قيّم يكنس أزهارًا مبلّلة أسفل درج حجري وظلّه"></a><br><sub><b>القلم والمسحة المائية</b><br><a href="../../examples/the-shadow-of-the-stair/README.md">ظل الدرج</a></sub></td>
    <td align="center"><a href="../../examples/the-falcons-hood/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="صبي حِرَفي يرمّم بُرقعًا جلديًا بينما يراقبه صقر من مَجثَمه"></a><br><sub><b>التمبرا بالبيض</b><br><a href="../../examples/the-falcons-hood/README.md">بُرقع الصقر</a></sub></td>
    <td align="center"><a href="../../examples/the-orchard-on-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="عامل بزيّ لون الطين يثبّت غصنًا مثمرًا بيد ويُنزل سفرجلة بالأخرى. ويتلقّاها عامل بثياب زرقاء جالس أسفله فوق سلة من الخوص. وتمتد صفوف البساتين والقرى عبر التلال البعيدة."></a><br><sub><b>الفريسكو</b><br><a href="../../examples/the-orchard-on-the-stair/README.md">البستان على الدرج</a></sub></td>
    <td align="center"><a href="../../examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="حصان دوّامة لامع تحت صف من الأضواء يتلاشى في الظلام"></a><br><sub><b>الرسم بالمرذاذ</b><br><a href="../../examples/the-last-turn-of-the-carousel/README.md">دورة الدوّامة الأخيرة</a></sub></td>
  </tr>
</table>

### الفصل اللوني والألواح والطبعات

<table>
  <tr>
    <td align="center"><a href="../../examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="../../assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="ثلاثة دراجي مضمار على منعطف مائل داخلي، مطبوعين بالهافتون أحادي اللون"></a><br><sub><b>طباعة الهافتون</b><br><a href="../../examples/the-velodrome-holds-its-breath/README.md">المضمار يحبس أنفاسه</a></sub></td>
    <td align="center"><a href="../../examples/the-winter-conservatory/showcase.jpg"><img src="../../assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="نخلة تمتد عبر ممر بيت نباتات شتوي من الحديد والزجاج"></a><br><sub><b>الحفر بالحمض</b><br><a href="../../examples/the-winter-conservatory/README.md">بيت النباتات الشتوي</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-in-negative/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="غصن جنكة مكسور بأوراق شفيفة متراكبة بالأزرق وبياض الورق"></a><br><sub><b>السيانوتايب</b><br><a href="../../examples/the-garden-in-negative/README.md">الحديقة بالسالب</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-sail-comes-down/showcase.jpg"><img src="../../assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="بحّاران يُنزلان شراعًا ملأته الريح على قارب صيد راسٍ"></a><br><sub><b>الحفر على الخشب</b><br><a href="../../examples/the-sail-comes-down/README.md">الشراع ينزل</a></sub></td>
    <td align="center"><a href="../../examples/night-garden/showcase.jpg"><img src="../../assets/showcase-thumbs/night-garden.jpg" width="240" alt="ملصق «حديقة الليل» بالنيلي والقرمزي، وفراشة ليلية ترتشف من زهرة"></a><br><sub><b>طباعة الريزو</b><br><a href="../../examples/night-garden/README.md">حديقة الليل</a></sub></td>
    <td align="center"><a href="../../examples/the-umbrella-crossing/showcase.jpg"><img src="../../assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="مظلات حمراء وصفراء بين المارة على معبر غارق في المطر"></a><br><sub><b>الطباعة بالشاشة الحريرية</b><br><a href="../../examples/the-umbrella-crossing/README.md">معبر المظلات</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-field-before-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="ثلاثة خيول تتجه نحو فتحة في جدار حجري جاف قبل الثلج"></a><br><sub><b>الطباعة الحجرية</b><br><a href="../../examples/the-field-before-snow/README.md">الحقل قبل الثلج</a></sub></td>
    <td align="center"><a href="../../examples/the-watchmakers-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="ساعة جيب مفتوحة وترس منفصل وقماش أسود في ضوء خافت"></a><br><sub><b>المِزوتينت على النحاس</b><br><a href="../../examples/the-watchmakers-midnight/README.md">منتصف ليل الساعاتي</a></sub></td>
    <td align="center"><a href="../../examples/the-tide-erases-the-path/showcase.jpg"><img src="../../assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="أثر أقدام يتلاشى تحت حافة مدٍّ قادم"></a><br><sub><b>الطبعة الأحادية</b><br><a href="../../examples/the-tide-erases-the-path/README.md">المدّ يمحو الدرب</a></sub></td>
  </tr>
</table>

### الطيّات والتجميع والأسطح الحِرَفية

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-hares-between-the-rows/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="أرنبان بريّان داكنان مقصوصان من الورق، أحدهما جاثم والآخر يثب بين أتلام شتوية شاحبة"></a><br><sub><b>قص الورق</b><br><a href="../../examples/the-hares-between-the-rows/README.md">الأرانب بين الأتلام</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lost-mitten/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="طفل يمد يده نحو قفاز زاهٍ في مغسلة غارقة في المطر"></a><br><sub><b>الكولاج الورقي</b><br><a href="../../examples/the-lost-mitten/README.md">القفاز الضائع</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-gorge-opens/showcase.jpg"><img src="../../assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="جسر مشاة من الورق الأحمر يعبر نهرًا بين ضفتين من الورق المطوي"></a><br><sub><b>النحت الورقي</b><br><a href="../../examples/the-gorge-opens/README.md">الوادي ينفرج</a></sub></td>
    <td align="center"><a href="../../examples/the-kingfishers-wake/showcase.jpg"><img src="../../assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="طائر رفراف مطرَّز بالأزرق والبرتقالي ينهض من التموجات وفي منقاره سمكة فضية"></a><br><sub><b>التطريز</b><br><a href="../../examples/the-kingfishers-wake/README.md">أثر الرفراف على الماء</a></sub></td>
    <td align="center"><a href="../../examples/where-the-current-splits/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="فسيفساء تملأ الإطار من حافة إلى حافة لسمكتين منحنيتين بذيلين مشقوقين تفترقان حول حجر رمادي بلون البرقوق، تحيط بهما صفوف طويلة من البلاط الأخضر والأزرق."></a><br><sub><b>الفسيفساء</b><br><a href="../../examples/where-the-current-splits/README.md">حيث ينشقّ التيار</a></sub></td>
    <td align="center"><a href="../../examples/a-window-for-returning/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="منظر بحري من الزجاج المعشّق المُضاء من الخلف يملأ الإطار. يتجه قارب شراعي بهيكل أحمر يسار المنتصف نحو اليمين بين أمواج فيروزية متدفقة صوب منارة صغيرة تحيط بها ألواح كهرمانية وبنفسجية."></a><br><sub><b>الزجاج المعشّق</b><br><a href="../../examples/a-window-for-returning/README.md">نافذة للعودة</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-flock-through-the-pass/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="نسيج جداري معلّق لقطيع غنم ينتشر من فجوة بين أشجار السرو"></a><br><sub><b>النسيج الجداري ذو اللحمة الظاهرة</b><br><a href="../../examples/the-flock-through-the-pass/README.md">القطيع عبر الممر</a></sub></td>
    <td align="center"><a href="../../examples/the-first-blossom/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="نقش بارز بطلاء السيلادون يملأ الإطار. يدخل غصن غليظ مضلّع من أسفل اليسار وينتهي عند طرف مكسور. ويلتف فرع أنحف تحت موضع الكسر، مارًّا ببراعم صغيرة، إلى زهرة شاحبة بخمس بتلات في أعلى اليمين."></a><br><sub><b>النقش البارز على الخزف المزجّج</b><br><a href="../../examples/the-first-blossom/README.md">أول زهرة</a></sub></td>
    <td align="center"><a href="../../examples/the-house-above-the-ravine/showcase.jpg"><img src="../../assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="منزل صغير وتجمّع من أشجار التنوب يشغلان أعلى يسار منظر طبيعي من تطعيم الخشب. تنحدر درجات فاتحة إلى حافة فوق جرف داكن. وتشكّل شرائح مائلة من الخشب المحمرّ والشاحب المنحدرات المقابلة والنتوءات البعيدة."></a><br><sub><b>تطعيم الخشب</b><br><a href="../../examples/the-house-above-the-ravine/README.md">البيت فوق الوادي</a></sub></td>
    <td align="center"><a href="../../examples/magnolia-at-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="على أرضية سوداء، ينحني غصن داخلًا من أسفل اليسار مارًّا بزهرة صغيرة إلى مروحة كبيرة من بتلات المغنوليا اللؤلؤية. ويقود قلب زهري بلون الذهب وثلاث بتلات سائبة تصغر تباعًا إلى جهة اليمين."></a><br><sub><b>تطعيم عرق اللؤلؤ في اللّك</b><br><a href="../../examples/magnolia-at-midnight/README.md">مغنوليا في منتصف الليل</a></sub></td>
  </tr>
</table>

### التقاليد البصرية الإقليمية

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-clouds-leave-a-passage/showcase.jpg"><img src="../../assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="منظر طبيعي بالحبر يضم سائرًا وحيدًا على جسر ضيق بين جبال يملؤها الضباب"></a><br><sub><b>التصوير الصيني بالحبر</b><br><a href="../../examples/the-clouds-leave-a-passage/README.md">الغيوم تترك ممرًّا</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="يعسوب أحمر فوق قطرة صافية على الحافة المطوية لورقة لوتس خضراء مزرقّة"></a><br><sub><b>التصوير الصيني الدقيق (قونغبي) بالألوان الثقيلة</b><br><a href="../../examples/the-lotus-leaf-lets-go/README.md">ورقة اللوتس تُفلت قطرتها</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/before-the-deer-crosses/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="غزال شاحب مرقّط يقف جانبيًا على ضفة ضيقة بلون المغرة إلى اليسار. وتتدلّى قائمته الأمامية المثنية فوق التيار الأخضر الصاعد. وتقطع تكوينات صخرية صغيرة مدبّبة المساحة الحمراء المتآكلة."></a><br><sub><b>التصوير الجداري في دون هوانغ</b><br><a href="../../examples/before-the-deer-crosses/README.md">قبل أن يعبر الغزال</a></sub></td>
    <td align="center"><a href="../../examples/the-first-ripe-berry/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="تصوير أوكراني مسطّح بأسلوب بيتريكيفكا على أرضية عاجية دافئة. يحطّ طائر أخضر مزرقّ على غصن يصعد من أسفل اليسار إلى أعلى اليمين، وذيله الطويل المدبّب تحت أزهار وردية. ويتوقف منقاره قبل حبة توت حمراء متدلية من ساق منحنٍ بقليل."></a><br><sub><b>التصوير الزخرفي البيتريكيفكي</b><br><a href="../../examples/the-first-ripe-berry/README.md">أول توتة ناضجة</a></sub></td>
    <td align="center"><a href="../../examples/the-vase-holds-the-spring/showcase.jpg"><img src="../../assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="حاجز قابل للطي مرسوم عليه زهور فاوانيا وردية وقرمزية وزرقاء شاحبة وبلون المغرة مجتمعة في مزهرية خزفية زرقاء وبيضاء. ويتقابل طائران صغيران فوق صخرة خضراء مزرقّة، وتعبر بتلات متناثرة الألواح العلوية."></a><br><sub><b>المينهوا الكورية</b><br><a href="../../examples/the-vase-holds-the-spring/README.md">المزهرية تحتضن الربيع</a></sub></td>
    <td align="center"><a href="../../examples/the-falcon-crosses-the-court/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="منمنمة فارسية لصقر يعبر فوق بِركة مائلة بين حارسه ورواق"></a><br><sub><b>المنمنمات الفارسية</b><br><a href="../../examples/the-falcon-crosses-the-court/README.md">الصقر يعبر الفناء</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-river-remembers-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="سمكة كبيرة مزخرفة بأسلوب الغوند تتجه نحو تيار بنّي مع سرب من أسماك أصغر"></a><br><sub><b>التصوير الهندي الغوندي</b><br><a href="../../examples/the-river-remembers-the-rain/README.md">النهر يتذكّر المطر</a></sub></td>
    <td align="center"><a href="../../examples/when-the-balsas-bends/showcase.jpg"><img src="../../assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="يدخل نهر أخضر مزرقّ من أسفل اليسار، ويلتف حول مدرجات وصخور بلون أسمر، ثم ينحسر بين تلال بلون الصدأ والزيتون. وتصطف أشجار صغيرة متفرّعة وقصب على الضفاف فوق ورق ليفي بلون المغرة."></a><br><sub><b>التصوير المكسيكي على ورق لحاء الأماتي</b><br><a href="../../examples/when-the-balsas-bends/README.md">حين ينعطف نهر البالساس</a></sub></td>
    <td align="center"><a href="../../examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="ورقتان متقابلتان من الرقّ بحواشٍ من اللبلاب الأحمر والأزرق. تقف بلدة مرصّعة بالنجوم تحت عنوان لاتيني أحمر إلى اليسار. وإلى اليمين، يثبّت أرنب بريّ كفّيه على ساق منحنٍ ويجذب حرف O ذهبيًا مائلًا بعيدًا عن بقعة عارية على هيئة O في لوحة حرف استهلالي زرقاء."></a><br><sub><b>تذهيب المخطوطات الأوروبية في العصور الوسطى</b><br><a href="../../examples/the-hare-that-stole-the-moon/README.md">الأرنب الذي سرق القمر</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-of-green-tara/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="لوحة بأسلوب التانكا التبتية تصوّر تارا الخضراء فوق بِركة لوتس وحديقة جبلية"></a><br><sub><b>التانكا التبتية</b><br><a href="../../examples/the-garden-of-green-tara/README.md">حديقة تارا الخضراء</a></sub></td>
  </tr>
</table>

### التكوين الجرافيكي والإخراج

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/after-the-factory/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="ملصق مصنع بالأحمر والأسود بأسلوب العمارة الوحشية، بحروف ضخمة وشكل موجي مقطوع فجأة"></a><br><sub><b>الملصق الوحشي</b><br><a href="../../examples/after-the-factory/README.md">بعد المصنع</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/at-the-edge-of-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="ملصق قبة فلكية بأسلوب الآرت ديكو، بواجهة مدرَّجة تحت خريطة سماوية على هيئة مروحة"></a><br><sub><b>الآرت ديكو</b><br><a href="../../examples/at-the-edge-of-the-sky/README.md">عند حافة السماء</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/sound-in-space/showcase.jpg"><img src="../../assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="ملصق صوتيات بأسلوب الباوهاوس، بموجات حمراء صادرة وانعكاسات سوداء أصغر"></a><br><sub><b>الباوهاوس</b><br><a href="../../examples/sound-in-space/README.md">الصوت في الفراغ</a></sub></td>
    <td align="center"><a href="../../examples/read-the-city/showcase.jpg"><img src="../../assets/showcase-thumbs/read-the-city.jpg" width="176" alt="ملصق بأسلوب التنضيد السويسري بعنوان أسود كبير وأربعة أشرطة مسار حمراء"></a><br><sub><b>التنضيد السويسري</b><br><a href="../../examples/read-the-city/README.md">اقرأ المدينة</a></sub></td>
    <td align="center"><a href="../../examples/the-open-interval/showcase.jpg"><img src="../../assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="تكوين بأسلوب دي ستايل بالأحمر والأزرق والأصفر والأبيض والأسود مع فاصل أبيض يتسع"></a><br><sub><b>دي ستايل</b><br><a href="../../examples/the-open-interval/README.md">الفاصل المفتوح</a></sub></td>
    <td align="center"><a href="../../examples/side-b/showcase.jpg"><img src="../../assets/showcase-thumbs/side-b.jpg" width="176" alt="ملصق ممفيس بأسطوانة دوّارة وأرضية بنفسجية وملصق الوجه الثاني وخط متعرج مرجاني اللون"></a><br><sub><b>تصميم ممفيس</b><br><a href="../../examples/side-b/README.md">الوجه الثاني</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-night-orchard/showcase.jpg"><img src="../../assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="ملصق نباتي بأسلوب الآرت نوفو بأفرع صبّار منسابة وزهرة متوهجة إلى جانب حروف عاجية"></a><br><sub><b>الآرت نوفو</b><br><a href="../../examples/the-night-orchard/README.md">بستان الليل</a></sub></td>
    <td align="center"><a href="../../examples/breath-between-bells/showcase.jpg"><img src="../../assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="حروف لازوردية تتناقص انطلاقًا من شكلَي حرف B كبيرين بينهما فاصل طويل"></a><br><sub><b>الملصق التنضيدي</b><br><a href="../../examples/breath-between-bells/README.md">نَفَسٌ بين الأجراس</a></sub></td>
    <td align="center"><a href="../../examples/room-for-a-pause/showcase.jpg"><img src="../../assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="علامة إيقاف مؤقت زرقاء مبسّطة على أرضية كريمية، وفي وسطها جانب وجه بشري مقطوع"></a><br><sub><b>التصميم الجرافيكي المينيمالي</b><br><a href="../../examples/room-for-a-pause/README.md">متّسع للتوقف</a></sub></td>
    <td align="center"><a href="../../examples/the-still-point/showcase.jpg"><img src="../../assets/showcase-thumbs/the-still-point.jpg" width="176" alt="فتحة كريمية في حقل متموج من خطوط زرقاء وبرتقالية رفيعة"></a><br><sub><b>الفن البصري</b><br><a href="../../examples/the-still-point/README.md">النقطة الساكنة</a></sub></td>
  </tr>
</table>

### أداء الشخصيات والرسم السردي

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-weight-of-the-bell/showcase.jpg"><img src="../../assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="مشهد برج أجراس بالحبر، وقارع الجرس متشبّث بحبل جرس ضخم متأرجح"></a><br><sub><b>تحبير القصص المصورة</b><br><a href="../../examples/the-weight-of-the-bell/README.md">ثِقل الجرس</a></sub></td>
    <td align="center"><a href="../../examples/the-third-dancer/showcase.jpg"><img src="../../assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="راقصان يتشابكان بالأيدي فيُلقيان ظلّ راقص واحد أكبر على جدار غرفة التدريب"></a><br><sub><b>الرسم السردي بالظلال الصمّاء</b><br><a href="../../examples/the-third-dancer/README.md">الراقص الثالث</a></sub></td>
    <td align="center"><a href="../../examples/an-island-for-two/showcase.jpg"><img src="../../assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="شخص بمعطف مطر برتقالي يقدّم حجر عبور جافًّا لكلب صغير متردد"></a><br><sub><b>الرسم المتجهي المسطّح</b><br><a href="../../examples/an-island-for-two/README.md">جزيرة لاثنين</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/someone-left-the-light-running/showcase.jpg"><img src="../../assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="داخل مستودع بالأبيض والأسود بلا كلمات. يقف مفتش بقبعة ذات حافة إلى يسار ترام داكن بنوافذ خالية. ويلتقط مصباح الفحص المئزر الأمامي السفلي وعجلة واحدة وآثار أحذية مبلّلة قادمة من أسفل اليمين."></a><br><sub><b>القصص المصورة بأسلوب الفيلم نوار</b><br><a href="../../examples/someone-left-the-light-running/README.md">أحدهم ترك الضوء مشتعلًا</a></sub></td>
    <td align="center"><a href="../../examples/one-floor-too-high/showcase.jpg"><img src="../../assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="ساعي بريد يحمل طردًا أحمر عند الباب العلوي ينتبه إلى ساكن يشير إليه من الطابق السفلي"></a><br><sub><b>القصص المصورة بأسلوب الخط الصافي</b><br><a href="../../examples/one-floor-too-high/README.md">طابق زائد</a></sub></td>
    <td align="center"><a href="../../examples/the-last-seat-on-the-branch/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="بومة مستديرة بألوان دافئة تفسح مكانًا على غصن منحنٍ لطائر أزرق صغير"></a><br><sub><b>رسوم كتب الأطفال الهندسية</b><br><a href="../../examples/the-last-seat-on-the-branch/README.md">آخر مقعد على الغصن</a></sub></td>
    <td align="center"><a href="../../examples/the-city-on-mute/showcase.jpg"><img src="../../assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="مفتاح أحمر عملاق يحمل علامة مكبّر صوت وصليبًا يضغط على جرس ذهبي. وتحت دعامته اليسرى، ينفتح شقٌّ داكن في سطح إلى فجوة شاحبة مسنّنة بين نصفَي مبنى أخضر مزرقّ."></a><br><sub><b>الرسم التحريري الاستعاري</b><br><a href="../../examples/the-city-on-mute/README.md">المدينة على وضع الصمت</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/public-consultation/showcase.jpg"><img src="../../assets/showcase-thumbs/public-consultation.jpg" width="176" alt="رئيس جلسة ذو شعر فضي يبتسم خلف منصة خشبية. يدخل ظرف في الفتحة النحاسية، وتنزلق ظروف أخرى عبر مزلق شفاف، ويسقط ظرف آخر في سلة المهملات."></a><br><sub><b>الكاريكاتير الساخر</b><br><a href="../../examples/public-consultation/README.md">استشارة عامة</a></sub></td>
    <td align="center"><a href="../../examples/the-dandelion-takes-off/showcase.jpg"><img src="../../assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="شبح بلون كريمي بذيل أرجواني منسدل يقبض على ساق خضراء منحنية فوق عشب تحنيه الريح. وترتفع كرة بذور هندباء إلى أعلى اليمين ناثرة بذورًا شاحبة في السماء البنفسجية."></a><br><sub><b>التظليل الخلوي بأسلوب التشيبي</b><br><a href="../../examples/the-dandelion-takes-off/README.md">الهندباء تُقلع</a></sub></td>
    <td align="center"><a href="../../examples/the-room-that-holds-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="موجة زرقاء صاعدة تظهر داخل مرآة في نهاية ممر عادي بنُزُل على شاطئ البحر"></a><br><sub><b>الرسم السريالي</b><br><a href="../../examples/the-room-that-holds-the-tide/README.md">الغرفة التي تحتوي المدّ</a></sub></td>
    <td align="center"><a href="../../examples/a-place-in-the-sun/showcase.jpg"><img src="../../assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="ثلاث لوحات بلا كلمات تُظهر عاملًا في مقهى ينقل كرسيًا إلى ضوء الشمس لزبون عائد"></a><br><sub><b>الفن التسلسلي بلا كلمات</b><br><a href="../../examples/a-place-in-the-sun/README.md">مكان في الشمس</a></sub></td>
  </tr>
</table>

### النمذجة المكانية والإضاءة

<table>
  <tr>
    <td align="center"><a href="../../examples/a-window-in-a-pitcher/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="إبريق زجاجي شفاف نصف ممتلئ يحني شبكة النافذة الزرقاء ويركّز ضوء الشمس على سطح حجري"></a><br><sub><b>تصيير الانكسار في المواد الشفافة</b><br><a href="../../examples/a-window-in-a-pitcher/README.md">نافذة في إبريق</a></sub></td>
    <td align="center"><a href="../../examples/shelter-at-three-ten/showcase.jpg"><img src="../../assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="روبوت صغير بعجلات يحتمي تحت مظلة متجر زرقاء قرب رصيف ممطر وضوء مصباح دافئ"></a><br><sub><b>الرسم 3D بإضاءة ناعمة</b><br><a href="../../examples/shelter-at-three-ten/README.md">مأوى عند 03:10</a></sub></td>
    <td align="center"><a href="../../examples/the-after-hours-radio/showcase.jpg"><img src="../../assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="مذياع طاولة بطلاء مينا داكن وشبكة سماعة معدنية مثقّبة وقرص ضبط فضي محزّز"></a><br><sub><b>الطبيعة الصامتة للمنتجات بواقعية فوتوغرافية</b><br><a href="../../examples/the-after-hours-radio/README.md">مذياع ما بعد الدوام</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-jar-wont-budge/showcase.jpg"><img src="../../assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="دمية راكون من الصلصال تستند بكلتا كفّيها إلى برطمان مربّى أحمر على منضدة مطبخ"></a><br><sub><b>مظهر التحريك بالصلصال</b><br><a href="../../examples/the-jar-wont-budge/README.md">البرطمان لا يتزحزح</a></sub></td>
    <td align="center"><a href="../../examples/the-glaciers-blue-door/showcase.jpg"><img src="../../assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="نهر جليدي أزرق متعدد الأوجه يمتد فوق جدول ماء ذائب تحت قوس طبيعي كبير"></a><br><sub><b>المضلعات المنخفضة</b><br><a href="../../examples/the-glaciers-blue-door/README.md">الباب الأزرق للنهر الجليدي</a></sub></td>
    <td align="center"><a href="../../examples/a-garden-on-three-levels/showcase.jpg"><img src="../../assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="حديقة سطح من ثلاثة مستويات بمنظور متساوي القياس، فيها صهريج مركزي ودرجات وقنوات مياه وبستانيون"></a><br><sub><b>الرسم متساوي القياس</b><br><a href="../../examples/a-garden-on-three-levels/README.md">حديقة على ثلاثة مستويات</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/last-stop-in-miniature/showcase.jpg"><img src="../../assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="ترام مصغّر مضاء بجوار مظلة انتظار خالية على قاعدة سكة حديد نموذجية محاطة بالخشب عند الغسق"></a><br><sub><b>تصيير المجسّمات المصغّرة</b><br><a href="../../examples/last-stop-in-miniature/README.md">المحطة الأخيرة، مصغّرة</a></sub></td>
    <td align="center"><a href="../../examples/the-shape-of-a-note/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="تشيلو بهيكل سلكي بألواح منحنية بلون النحاس وأضلاع زرقاء وجسر وأوتار مميّزة"></a><br><sub><b>التصيير بالهيكل السلكي</b><br><a href="../../examples/the-shape-of-a-note/README.md">شكل النغمة</a></sub></td>
    <td align="center"><a href="../../examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="../../assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="كبلان علويان يعبران الشمس الغاربة نحو مظلة نحاسية مضلّعة. وتواجه عربة خضراء معلّقة رصيفًا يصعد بالدرج إلى بوابة مضاءة، فيما تهبط دعامات فولاذية مكشوفة إلى داخل الغيوم."></a><br><sub><b>تصيير بيئات الألعاب المعيارية</b><br><a href="../../examples/the-waystation-above-the-cloudline/README.md">محطة الطريق فوق خط الغيوم</a></sub></td>
  </tr>
</table>

### الرسم العلمي والشرح البصري

<table>
  <tr>
    <td align="center"><a href="../../examples/the-lamp-that-folds-flat/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="مخطط هندسي للوحَي إضاءة قراءة قابلين للطي، بمساقط متعامدة متحاذية وثلاثة أوضاع مزوّدة بالأبعاد"></a><br><sub><b>المخطط الهندسي</b><br><a href="../../examples/the-lamp-that-folds-flat/README.md">كرّاسة المضجع</a></sub></td>
    <td align="center"><a href="../../examples/inside-the-last-lifeboat/showcase.jpg"><img src="../../assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="قارب نجاة قطبي برتقالي مرتفع المقدمة على موجة زرقاء، مقطوع ليكشف سلّم الصعود والمقاعد ودفّة القيادة"></a><br><sub><b>الرسم المقطوع</b><br><a href="../../examples/inside-the-last-lifeboat/README.md">داخل آخر قارب نجاة</a></sub></td>
    <td align="center"><a href="../../examples/how-much-evidence-fits/showcase.jpg"><img src="../../assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="منحنى يقارن الترتيب بالكلمات المفتاحية بإضافة إعادة الترتيب عند حدود 1 و2 و4 و8 مقاطع. وعند أربعة مقاطع يبلغ عدد الإصابات 144 و192 من أصل 240. وتُظهر أعمدة مزدوجة ارتفاع معدل الإصابة من 80% إلى 85% في استرجاع الحقائق، ومن 55% إلى 80% في إعادة الصياغة، ومن 45% إلى 75% في أسئلة المقارنة. وتقسّم حلقة الإخفاقات الـ48 بعد إعادة الترتيب إلى 24 تضاربًا في الأسماء، و14 طبعة خاطئة، و10 مقاطع ذهبية خارج مجموعة المرشحين."></a><br><sub><b>أشكال النتائج العلمية</b><br><a href="../../examples/how-much-evidence-fits/README.md">كم من الأدلة يتّسع؟</a></sub></td>
    <td align="center"><a href="../../examples/the-cold-ledger/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="رسم مالي بلون المرجان بعنوان «الدفتر البارد»، تعلوه إجاصة كاملة وأخرى مقطوعة فوق مخطط من ستة صفوف. تنتقل الخسارة المدرجة في الموازنة البالغة 80 ألف جنيه إسترليني بزيادة 90 ألفًا من مبيعات الفاكهة الفورية، و55 ألفًا من التخزين التعاقدي، وخصم 30 ألفًا للكهرباء، وزيادة 25 ألفًا من تقليل التلف، لتصل إلى ربح تشغيلي فعلي قدره 60 ألف جنيه إسترليني. ويشير عمود كريمي إلى أول تجاوز للصفر عند 10 آلاف جنيه. ربع شتوي، والأرقام توضيحية."></a><br><sub><b>المخططات المالية ومخططات الأعمال</b><br><a href="../../examples/the-cold-ledger/README.md">الدفتر البارد</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-watershed-in-morning-light/showcase.jpg"><img src="../../assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="خريطة تضاريس مظللة لنهرين جليديين ألبيين، وملتقى مياه ذوبانهما، ووادٍ ضيق في المصبّ"></a><br><sub><b>خريطة التضاريس المظللة</b><br><a href="../../examples/a-watershed-in-morning-light/README.md">حوض نهر السيران</a></sub></td>
    <td align="center"><a href="../../examples/last-trains-through-the-bay/showcase.jpg"><img src="../../assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="خريطة قطارات لما بعد منتصف الليل لخليج متخيَّل، بأربع خدمات سككية ومعبر مشترك بمسارين بين ضفتين"></a><br><sub><b>خريطة المواصلات</b><br><a href="../../examples/last-trains-through-the-bay/README.md">قطار ليل لاتشووتر</a></sub></td>
    <td align="center"><a href="../../examples/the-lens-comes-apart/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="مصباح إشارة مرفئي مفكّك على أرضية بيضاء. يقترب ذراع إدارة بمقبض أحمر من الإطار الفيروزي من أسفل اليسار. وتنفصل عجلة مصراع وعدسة زجاجية شاحبة وثلاثة براغٍ إلى اليمين على امتداد خطوط إرشادية منقّطة."></a><br><sub><b>رسم التجميع المفكّك</b><br><a href="../../examples/the-lens-comes-apart/README.md">العدسة تتفكّك</a></sub></td>
    <td align="center"><a href="../../examples/the-cistern-knows-when/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="صهريجان مقطوعان على أرضية خضراء فاتحة. عند انخفاض الماء يتدلّى العوّام النحاسي إلى أسفل، ويحمل الطرف المقابل من ذراعه وسادة داكنة فوق فتحة الدخول، فينبثق الماء في قوس. وعند امتلاء الصهريج يرتفع العوّام، فيدور الذراع حول محور ثابت وتغطي الوسادة فتحة الدخول."></a><br><sub><b>مخططات الآليات والمبادئ</b><br><a href="../../examples/the-cistern-knows-when/README.md">الصهريج يعرف متى</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/who-gets-the-night-back/showcase.jpg"><img src="../../assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="ملصق إحصاءات تصويرية على أرضية بنفسجية داكنة. يمثّل كل رمز عشرة أعمدة إنارة. تُسقط المصابيح النعناعية أشعة مخططة إلى الأسفل. وترسل المصابيح البرتقالية أشعتها إلى الأعلى. ومن أصل 120 مصباحًا لكل حي، حوّل حي نورث هيل 100 مصباح، وإيست وركس 60، ولو كي 80. والأرقام توضيحية."></a><br><sub><b>الإحصاءات التصويرية بنظام ISOTYPE</b><br><a href="../../examples/who-gets-the-night-back/README.md">مَن يستعيد الليل؟</a></sub></td>
    <td align="center"><a href="../../examples/the-hour-the-city-cooled/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="مخطط تبريد مشروح لموقعين في مدينة متخيَّلة، يبرز فارق الساعات الثلاث بين أول قراءة لكل منهما دون 30 درجة مئوية"></a><br><sub><b>الرسم البياني السردي</b><br><a href="../../examples/the-hour-the-city-cooled/README.md">الساعة التي بردت فيها المدينة</a></sub></td>
    <td align="center"><a href="../../examples/a-boat-from-one-sheet/showcase.jpg"><img src="../../assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="تعليمات خطوة بخطوة لطيّ قارب ورقي، مع علامات زوايا متقابلة وهيكل مكتمل على أرضية داكنة"></a><br><sub><b>الرسم التوضيحي خطوة بخطوة</b><br><a href="../../examples/a-boat-from-one-sheet/README.md">القارب الورقي</a></sub></td>
    <td align="center"><a href="../../examples/river-watch/showcase.jpg"><img src="../../assets/showcase-thumbs/river-watch.jpg" width="176" alt="لوحة بيانات «مرصد النهر» تقارن مناسيب المجرى الأعلى والأدنى ونوافذ التنبيه والقراءات الساعية"></a><br><sub><b>تصميم لوحات البيانات</b><br><a href="../../examples/river-watch/README.md">مرصد النهر</a></sub></td>
  </tr>
</table>

### قيود البكسل والرسوميات الإجرائية

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="ترام صيانة بلون الصدأ الأحمر بنوافذ كهرمانية ورافعة مطوية في ساحة تحويل مثلجة بفن البكسل"></a><br><sub><b>فن البكسل</b><br><a href="../../examples/the-last-tram-beneath-the-snow/README.md">قبل الوردية الأولى</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/a-light-beyond-the-breakers/showcase.jpg"><img src="../../assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="منارة وبحر بتبعثر لوني من لونين، وموجة متكسّرة تقطع مروحة من الضوء"></a><br><sub><b>التبعثر اللوني بـ1 بت</b><br><a href="../../examples/a-light-beyond-the-breakers/README.md">ضوء وراء الأمواج المتكسّرة</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/signal-through-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="فن ASCII بخط ثابت العرض لصاري إرسال يرتفع من أفق ليلي عبر مطر مائل"></a><br><sub><b>فن ASCII</b><br><a href="../../examples/signal-through-the-rain/README.md">إشارة عبر المطر</a></sub></td>
    <td align="center"><a href="../../examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="سربان من الطيور الصغيرة ينقسمان حول برج ساعة عند الغسق ثم يلتئمان أمام السماء الوردية"></a><br><sub><b>أنظمة الجسيمات ورسوميات الأسراب</b><br><a href="../../examples/the-flock-opens-around-the-tower/README.md">السرب ينفرج حول البرج</a></sub></td>
    <td align="center"><a href="../../examples/where-the-currents-almost-meet/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="خطوط حقل تدفّق رفيعة بلون النحاس والسماوي تنحني حول جيب مركزي ضيق من الفراغ الداكن"></a><br><sub><b>الفن التوليدي بحقول التدفق</b><br><a href="../../examples/where-the-currents-almost-meet/README.md">المجرى الراكد</a></sub></td>
    <td align="center"><a href="../../examples/the-coast-at-every-scale/showcase.jpg"><img src="../../assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="ساحل كسوري بلون المغرة برأس عريض ولسان رملي صغير معقوف وبِركة مدّ مغلقة وبحر داكن هادئ"></a><br><sub><b>الرسوميات الكسورية</b><br><a href="../../examples/the-coast-at-every-scale/README.md">الساحل العائد</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/every-landing-is-higher/showcase.jpg"><img src="../../assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="درج مكتبة مستحيل بأربع مجموعات صاعدة تعود جميعها إلى قاعة المطالعة الكهرمانية نفسها"></a><br><sub><b>الهندسة المستحيلة</b><br><a href="../../examples/every-landing-is-higher/README.md">بعد ساعات الدوام</a></sub></td>
    <td align="center"><a href="../../examples/on-either-side-of-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="تبليط متشابك من طيور الشاطئ والأسماك عبر انتقال قُطري بين الرمل والماء"></a><br><sub><b>التبليط الإجرائي</b><br><a href="../../examples/on-either-side-of-the-tide/README.md">خط المدّ</a></sub></td>
    <td align="center"><a href="../../examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="صورة أصلية بنمط التفاعل والانتشار لسبخة ملحية منحسرة، بجزر معدنية متفرقة وحافة رطبة كثيفة خضراء مزرقّة"></a><br><sub><b>أنماط التفاعل والانتشار</b><br><a href="../../examples/after-the-salt-lake-withdrew/README.md">آخر حافة رطبة</a></sub></td>
    <td align="center"><a href="../../examples/the-bridge-under-moonlight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="فن الخيوط الشاحب من دبوس إلى دبوس لجسر حجري في ضوء القمر، وخيوطه المنعكسة المتفرقة تحيط بدائرة شبه كاملة من الظلام"></a><br><sub><b>فن الخيوط</b><br><a href="../../examples/the-bridge-under-moonlight/README.md">الجسر تحت ضوء القمر</a></sub></td>
  </tr>
</table>

## الأساليب

**101 بطاقة أسلوب ودليل تقنية موزّعة على 10 عائلات.** يوضّح كل أسلوب السمات البصرية الواجب ترسيخها، وكيفية رسمها، وما ينبغي التحقق منه في الصورة بعد تصييرها. ويمكن الجمع بين بطاقات الأساليب.

<details>
<summary>العلامات والخطوط والحُبيبات (10)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [رسم بقلم الجرافيت](../../styles/graphite/STYLE.md) | درجات جرافيت ناعمة وتظليل خطي رفيع يصفان انعطافات الشكل التدريجية. |
| 2 | [الفحم](../../styles/charcoal/STYLE.md) | أسودٌ مسحوقية تكوّن كتل ظل عريضة، مع علامات ساطعة تُرفع من الفحم. |
| 3 | [أقلام ملونة](../../styles/colored-pencil/STYLE.md) | ضربات لونية متراكبة تتبع الشكل وتترك حُبيبات الورق ظاهرة. |
| 4 | [الرسم بالقلم الحبر](../../styles/pen-drawing/STYLE.md) | سماكات خطوط متباينة تحدّد الحواف، وتظليل خطي موجَّه يمنح السطح حجمًا. |
| 5 | [أقلام التحديد](../../styles/marker/STYLE.md) | أشرطة عريضة من السن الإزميلي تصف المستويات، مع تراكبات أغمق بين المرّات. |
| 6 | [التنقيط](../../styles/stippling/STYLE.md) | تنشأ الظلال والإضاءات من تغيّر المسافات بين النقاط المفردة. |
| 7 | [أقلام الشمع](../../styles/crayon/STYLE.md) | ضربات شمعية تعلق بحُبيبات الورق البارزة، ويزداد اللون كثافة حيث يزداد الضغط. |
| 8 | [الرسم بالطباشير](../../styles/chalk-drawing/STYLE.md) | يوفّر الورق المُلوَّن الدرجات الوسطى، ويبرز الطباشير الأبيض المستويات المضاءة. |
| 9 | [الرسم بالفضة](../../styles/silverpoint/STYLE.md) | خطوط فضية رفيعة على أرضية مُعدّة تبني تدرّجات لونية رقيقة. |
| 10 | [الخط المتصل](../../styles/continuous-line/STYLE.md) | خط واحد غير منقطع يصف الحركة ويلتف عائدًا ليُظهر التراكبات. |

</details>

<details>
<summary>الصِّبغة والطبقات والتجسيم (10)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [الألوان المائية](../../styles/watercolor/STYLE.md) | مسحات شفافة وإضاءات من بياض الورق ومزيج من الحواف الحادة والمتسرّبة. |
| 2 | [الغواش](../../styles/gouache/STYLE.md) | لون مطفأ معتم يجمّع الضوء والظل، مع لمسات شاحبة تُرسم فوق المساحات الأغمق. |
| 3 | [التصوير بالأكريليك](../../styles/acrylic/STYLE.md) | طبقات سريعة الجفاف تحتمل الطلاءات الشفافة والتصحيحات المعتمة الحادة معًا. |
| 4 | [التصوير الزيتي / الإمباستو](../../styles/oil-impasto/STYLE.md) | ضربات محمّلة بالطلاء تتبع الشكل، وحوافّ الطلاء البارزة تلتقط الضوء. |
| 5 | [الباستيل الزيتي](../../styles/oil-pastel/STYLE.md) | ألوان زيتية كثيفة تنجرّ بعضها في بعض، مع علامات حادة محفورة عبر السطح. |
| 6 | [الباستيل الطري](../../styles/soft-pastel/STYLE.md) | ضربات مسحوقية دافئة وباردة تتجاور وتمتزج حيث تنعطف الأشكال. |
| 7 | [القلم والمسحة المائية](../../styles/pen-wash/STYLE.md) | خطوط الحبر تثبّت البنية، والمسحات الشفيفة تحمل الضوء والظل عبرها. |
| 8 | [التمبرا بالبيض](../../styles/egg-tempera/STYLE.md) | ضربات رفيعة سريعة الجفاف تبني الشكل تدريجيًا بطبقات فوق أرضية فاتحة. |
| 9 | [الفريسكو](../../styles/fresco/STYLE.md) | أشكال عريضة تُقرأ على مقياس الجدار، مع أقسام من الجص المرسوم تلتقي على امتداد الحدود الخارجية. |
| 10 | [الرسم بالمرذاذ](../../styles/airbrush/STYLE.md) | رذاذ متدرّج الحواف يصنع تدرّجات ناعمة، وأقنعة تُبقي حوافّ مختارة حادة. |

</details>

<details>
<summary>الفصل اللوني والألواح والطبعات (9)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [طباعة الهافتون](../../styles/halftone/STYLE.md) | نقاط تستقر على شبكة منتظمة وتتفاوت أحجامها لإنتاج الضوء والظل. |
| 2 | [الحفر بالحمض](../../styles/etching/STYLE.md) | خطوط رفيعة مطبوعة من أخاديد محفورة تتقاطع وتغلظ لتصنع الظل. |
| 3 | [السيانوتايب](../../styles/cyanotype/STYLE.md) | ظلال شاحبة على أرضية زرقاء بروسية، بحواف أنعم حيث ترتفع الأجسام عن الورق. |
| 4 | [الحفر على الخشب](../../styles/woodcut/STYLE.md) | قنوات بيضاء محفورة تشقّ أشكال الحبر الصمّاء وتتبع الشكل. |
| 5 | [طباعة الريزو](../../styles/riso/STYLE.md) | أحبار موضعية منفصلة تتراكب لتوليد ألوان إضافية مع الاحتفاظ بملمس الطبعة. |
| 6 | [الطباعة بالشاشة الحريرية](../../styles/screenprint/STYLE.md) | ألوان موضعية مسطّحة تلتقي عند حواف نظيفة يحدّدها الاستنسل. |
| 7 | [الطباعة الحجرية](../../styles/lithography/STYLE.md) | علامات أقلام شمعية خشنة ومسحات حبر التوش السائلة تتقاسم السطح المطبوع نفسه. |
| 8 | [المِزوتينت على النحاس](../../styles/mezzotint/STYLE.md) | أرضية سوداء مخملية تفسح المجال لضوء ناعم حيث يُكشط لوح النحاس ويُصقل. |
| 9 | [الطبعة الأحادية](../../styles/monotype/STYLE.md) | حبر مُمسوح ومدفوع يترك علامات عريضة موجَّهة في طبعة واحدة. |

</details>

<details>
<summary>الطيّات والتجميع والأسطح الحِرَفية (10)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [قص الورق](../../styles/papercut/STYLE.md) | قصّات وجسور من الورق غير المقصوص تشكّل ظلًّا واحدًا متشابكًا. |
| 2 | [الكولاج الورقي](../../styles/paper-collage/STYLE.md) | شظايا ورقية متراكبة تُظهر حوافّ مقصوصة وممزّقة ومتراكبة متباينة. |
| 3 | [النحت الورقي](../../styles/paper-sculpture/STYLE.md) | الطيّات وحواف الأوراق المكشوفة والظلال المُلقاة تكشف عمق الورق المتراكب. |
| 4 | [التطريز](../../styles/embroidery/STYLE.md) | صفوف الغُرَز تتبع الشكل، والخيوط المتراكبة ترتفع فوق السطح. |
| 5 | [الفسيفساء](../../styles/mosaic/STYLE.md) | صفوف المكعبات الفسيفسائية تنعطف مع الشكل، وبينها خطوط حشو ظاهرة. |
| 6 | [الزجاج المعشّق](../../styles/stained-glass/STYLE.md) | أشرطة الرصاص ترسم الحدود بين قطع الزجاج الملوّن الشفيف. |
| 7 | [النسيج الجداري ذو اللحمة الظاهرة](../../styles/brocade-tapestry/STYLE.md) | خيوط إضافية تكرّر زخارف البروكار، ولحمات منفصلة تشكّل كتل اللون في النسيج الجداري. |
| 8 | [النقش البارز على الخزف المزجّج](../../styles/ceramic-glaze-relief/STYLE.md) | يتجمّع الطلاء الزجاجي في الأخاديد الغائرة ويلتقط الضوء على الحواف البارزة. |
| 9 | [تطعيم الخشب](../../styles/wood-marquetry/STYLE.md) | قطع قشرة خشبية مستوية تستخدم اتجاهات عروق ودرجات متباينة لوصف المستويات. |
| 10 | [تطعيم عرق اللؤلؤ في اللّك](../../styles/mother-of-pearl-lacquer/STYLE.md) | تطعيمات صدفية متقزّحة تومض على اللّك المصقول، فتُبرز أشكالًا وحدودًا صغيرة. |

</details>

<details>
<summary>التقاليد البصرية الإقليمية (10)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [التصوير الصيني بالحبر](../../styles/chinese-ink/STYLE.md) | درجات الحبر والعمل بالفرشاة الرطبة والجافة والورق المتروك أبيض ترسّخ العمق. |
| 2 | [التصوير الصيني الدقيق (قونغبي) بالألوان الثقيلة](../../styles/gongbi/STYLE.md) | حدود رفيعة تحدّد الأشكال والتراكبات، ولون غني يُبنى بمسحات متراكبة. |
| 3 | [التصوير الجداري في دون هوانغ](../../styles/dunhuang-mural/STYLE.md) | تكوينات بمقياس الجدار وألوان معدنية تعكس روح العصر، مع آثار البلى والجص المكشوف في الأسطح المتقادمة. |
| 4 | [التصوير الزخرفي البيتريكيفكي](../../styles/petrykivka/STYLE.md) | أغصان متفرّعة من الزهور والأوراق والتوت تُبنى من ضربات يشكّلها ضغط الفرشاة. |
| 5 | [المينهوا الكورية](../../styles/korean-minhwa/STYLE.md) | حدود واضحة وزخارف رمزية وترتيبات منقوشة تمنح الموضوعات الشعبية إيقاعها المميز. |
| 6 | [المنمنمات الفارسية](../../styles/persian-miniature/STYLE.md) | أفنية مائلة وعمارة متراكبة وحدود رفيعة تعرض أجزاء عدة من الحكاية في آن واحد. |
| 7 | [التصوير الهندي الغوندي](../../styles/gond-painting/STYLE.md) | صفوف من النقاط والخطوط تملأ الأشكال الحيّة وتقود العين على امتداد الجسد. |
| 8 | [التصوير المكسيكي على ورق لحاء الأماتي](../../styles/amate-painting/STYLE.md) | أشكال قوية الحدود ولون الفرشاة وورق اللحاء المكشوف تصوغ مناظر غيريرو وحكاياتها. |
| 9 | [تذهيب المخطوطات الأوروبية في العصور الوسطى](../../styles/medieval-manuscript-illumination/STYLE.md) | نص مسطَّر وحروف استهلالية مزخرفة ورقائق ذهب وحواشٍ مزوّقة تتقاسم صفحة المخطوط. |
| 10 | [التانكا التبتية](../../styles/tibetan-thangka/STYLE.md) | أشكال مقدّسة على القماش تتبع نسبًا وسِمات ومواضع متعارفًا عليها. |

</details>

<details>
<summary>التكوين الجرافيكي والإخراج (10)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [الملصق الوحشي](../../styles/brutalist-poster/STYLE.md) | حروف مفرطة الحجم وشبكات مكشوفة وقصّات مفاجئة تمنح الملصق تراتبية بصرية فجّة. |
| 2 | [الآرت ديكو](../../styles/art-deco/STYLE.md) | أنماط مدرَّجة ومشعّة تتردد عبر الظلال والإطارات والحروف. |
| 3 | [الباوهاوس](../../styles/bauhaus/STYLE.md) | الحروف والأشكال الهندسية والصور الفوتوغرافية تتقاسم الإخراج عبر تغيّرات في المقياس والموضع. |
| 4 | [التنضيد السويسري](../../styles/swiss-typography/STYLE.md) | إخراج غير متناظر يستخدم أعمدة وخطوط أساس مشتركة لمحاذاة المعلومات. |
| 5 | [دي ستايل](../../styles/de-stijl/STYLE.md) | خطوط أفقية ورأسية تؤطّر مستطيلات لونية غير متساوية ومساحات مفتوحة. |
| 6 | [تصميم ممفيس](../../styles/memphis-design/STYLE.md) | أشكال خارج المركز وألوان متباينة وأنماط مرحة تمنح الإخراج إيقاعًا مبتهجًا. |
| 7 | [الآرت نوفو](../../styles/art-nouveau/STYLE.md) | منحنيات عضوية تمتد من الموضوع إلى الإطار والحروف. |
| 8 | [الملصق التنضيدي](../../styles/typographic-poster/STYLE.md) | أشكال الحروف وفواصل الأسطر والتباعد تجعل الكلمات هي الصورة الرئيسة. |
| 9 | [التصميم الجرافيكي المينيمالي](../../styles/minimalist-graphic-design/STYLE.md) | تباين بصري واحد وتباعد سخي يوجّهان الانتباه إلى رسالة واحدة. |
| 10 | [الفن البصري](../../styles/op-art/STYLE.md) | إزاحات موضعية في شبكة مكرّرة تجعل السطح المستوي يبدو منتفخًا أو غائرًا أو متحركًا. |

</details>

<details>
<summary>أداء الشخصيات والرسم السردي (11)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [تحبير القصص المصورة](../../styles/comic-inking/STYLE.md) | خطوط حبر متناقصة السُّمك وأسودٌ صمّاء وفجوات بيضاء مقصودة تُظهر الثِّقل والحركة. |
| 2 | [الرسم السردي بالظلال الصمّاء](../../styles/silhouette-narrative/STYLE.md) | ظلال صمّاء ونقاط تماس وفجوات بين الأطراف تجعل الحركة مقروءة. |
| 3 | [الرسم المتجهي المسطّح](../../styles/flat-vector-illustration/STYLE.md) | أشكال لونية مسطّحة متراكبة وفراغ سلبي واضح يصفان الإيماءات والعمق. |
| 4 | [القصص المصورة بأسلوب الفيلم نوار](../../styles/noir-comics/STYLE.md) | ظلال عميقة أحادية اللون وضوء انتقائي يكشفان القدر الكافي لبناء التشويق. |
| 5 | [القصص المصورة بأسلوب الخط الصافي](../../styles/ligne-claire/STYLE.md) | حدود متساوية السُّمك وألوان مسطّحة تُبقي الشخصيات والأدوات والمحيط مقروءة بالدرجة نفسها. |
| 6 | [رسوم كتب الأطفال الهندسية](../../styles/geometric-picture-book/STYLE.md) | عائلة صغيرة من الأشكال المكرّرة تُبقي الشخصيات معروفة عبر الوضعيات والصفحات. |
| 7 | [الرسم التحريري الاستعاري](../../styles/editorial-metaphor/STYLE.md) | تفاعل غير متوقع بين أشياء مألوفة يجعل فكرة مجرّدة مرئية. |
| 8 | [الكاريكاتير الساخر](../../styles/caricature/STYLE.md) | مبالغة انتقائية في ملمح أو تعبير أو وضعية تجعل الشخصية والسخرية واضحتين. |
| 9 | [التظليل الخلوي بأسلوب التشيبي](../../styles/cel-shading/STYLE.md) | رؤوس مفرطة الحجم وأجساد مضغوطة وكتل ظل حادة تمنح الشخصيات مظهر التشيبي. |
| 10 | [الرسم السريالي](../../styles/surreal-illustration/STYLE.md) | تغيّر مستحيل في المقياس أو الهوية أو الفضاء يثبّته منظور وإضاءة متسقان. |
| 11 | [الفن التسلسلي بلا كلمات](../../styles/wordless-sequential-art/STYLE.md) | أدوات مكرّرة وخطوط نظر تنقل الحكاية بصريًا من لوحة إلى أخرى. |

</details>

<details>
<summary>النمذجة المكانية والإضاءة (9)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [تصيير الانكسار في المواد الشفافة](../../styles/transparent-refraction/STYLE.md) | تفاصيل خلفية مُزاحة وتغيّرات في الصبغة تكشف شكل الجسم الشفاف وسُمكه. |
| 2 | [الرسم 3D بإضاءة ناعمة](../../styles/soft-3d/STYLE.md) | مصادر ضوء عريضة وظلال تماس ناعمة تكشف كيف تلتقي الأشكال المجسّمة. |
| 3 | [الطبيعة الصامتة للمنتجات بواقعية فوتوغرافية](../../styles/product-still-life/STYLE.md) | انعكاسات استوديو محكومة تحدّد تشطيب المنتج وحوافه المشطوفة وهيئته الجانبية. |
| 4 | [مظهر التحريك بالصلصال](../../styles/claymation/STYLE.md) | أسطح مشكّلة باليد ومفاصل ظاهرة ونقاط تماس مضغوطة توحي بدمى الصلصال. |
| 5 | [المضلعات المنخفضة](../../styles/low-poly/STYLE.md) | عدد قليل من الأوجه يحدّد الظل الخارجي، والضوء يفصل بين الأوجه. |
| 6 | [الرسم متساوي القياس](../../styles/isometric/STYLE.md) | ثلاثة محاور متساوية الاختزال تُبقي الحواف متوازية والمقياس ثابتًا عند كل عمق. |
| 7 | [تصيير المجسّمات المصغّرة](../../styles/miniature-diorama/STYLE.md) | قاعدة مادية وأدوات صغيرة المقياس وبؤرة انتقائية تجعل المشهد يُقرأ كمجسّم مصغّر. |
| 8 | [التصيير بالهيكل السلكي](../../styles/wireframe-rendering/STYLE.md) | خطوط شبكة ظاهرة ترسم انحناء السطح وتغيّرات المقطع العرضي. |
| 9 | [تصيير بيئات الألعاب المعيارية](../../styles/modular-game-environment/STYLE.md) | قطع 3D قابلة لإعادة الاستخدام تشكّل فضاءً قابلًا للتنقل، وتوجّه المسارَ معالمُ وإضاءة وتغيّرات في الارتفاع. |

</details>

<details>
<summary>الرسم العلمي والشرح البصري (12)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [المخطط الهندسي](../../styles/blueprint/STYLE.md) | مساقط متعامدة متحاذية وخطوط أبعاد تصف الجسم نفسه من اتجاهات عدة. |
| 2 | [الرسم المقطوع](../../styles/cutaway-diagram/STYLE.md) | مقطع مختار يكشف الممرات الداخلية ونقاط التماس داخل جسم مُجمَّع. |
| 3 | [أشكال النتائج العلمية](../../styles/scientific-results-figures/STYLE.md) | تظهر المشاهدات وتقديرات الأثر وعدم اليقين على مقاييس قابلة للمقارنة، مع وضوح وحدة التحليل. |
| 4 | [المخططات المالية ومخططات الأعمال](../../styles/financial-business-charts/STYLE.md) | مقاييس وخطوط أساس متسقة تجعل القيم الفعلية والموازنات والتوقعات أو محرّكات التغيّر قابلة للمقارنة. |
| 5 | [خريطة التضاريس المظللة](../../styles/shaded-relief-map/STYLE.md) | إضاءة سطح الارتفاعات تجعل القمم والأودية وخطوط تقسيم المياه مقروءة. |
| 6 | [خريطة المواصلات](../../styles/transit-map/STYLE.md) | مسارات مبسّطة وعلامات تبديل مميزة تسهّل تتبّع خط بين المحطات. |
| 7 | [رسم التجميع المفكّك](../../styles/exploded-assembly/STYLE.md) | تُباعَد الأجزاء على امتداد محاور تجميعها لتبقى مواضعها ووصلاتها واضحة. |
| 8 | [مخططات الآليات والمبادئ](../../styles/mechanism-principle-diagrams/STYLE.md) | أسهم ونقاط تماس ومسارات إشارة تُظهر كيف يُنتج المدخل استجابةً. |
| 9 | [الإحصاءات التصويرية بنظام ISOTYPE](../../styles/isotype/STYLE.md) | رموز تصويرية مكرّرة يمثّل كل منها الكمية نفسها، وفق ما يحدّده مفتاح الوحدة. |
| 10 | [الرسم البياني السردي](../../styles/data-story/STYLE.md) | سلسلة من المقارنات المشروحة تقود القارئ من البيانات إلى نتيجة. |
| 11 | [الرسم التوضيحي خطوة بخطوة](../../styles/step-by-step-diagram/STYLE.md) | لوحات متتابعة تُظهر ما ينبغي فعله وكيف تبدو كل خطوة عند إتمامها. |
| 12 | [تصميم لوحات البيانات](../../styles/data-dashboard/STYLE.md) | تُرتَّب القيم الحالية وخطوط الأساس والاتجاهات لتسهيل المسح السريع والمقارنة. |

</details>

<details>
<summary>قيود البكسل والرسوميات الإجرائية (10)</summary>

| # | بطاقة الأسلوب | سمات الأسلوب |
| ---: | --- | --- |
| 1 | [فن البكسل](../../styles/pixel-art/STYLE.md) | تجمّعات لونية مقصودة على شبكة بكسل ثابتة تبني الظل الخارجي والتفاصيل. |
| 2 | [التبعثر اللوني بـ1 بت](../../styles/one-bit-dither/STYLE.md) | قيمتا بكسل اثنتان تنتجان درجات وسطى عبر تغيّرات منظّمة في الكثافة. |
| 3 | [فن ASCII](../../styles/ascii-art/STYLE.md) | محارف ثابتة العرض تخلق التظليل والاتجاه عبر أشكالها وكثافة حبرها. |
| 4 | [أنظمة الجسيمات ورسوميات الأسراب](../../styles/particle-flocking/STYLE.md) | جسيمات صغيرة كثيرة تتحاذى وتتجمّع وتنقسم إلى أشكال متحركة أكبر. |
| 5 | [الفن التوليدي بحقول التدفق](../../styles/flow-field/STYLE.md) | خطوط منحنية تتبع حقل اتجاه، فتشكّل تيارات متماسكة ودوّامات وفجوات. |
| 6 | [الرسوميات الكسورية](../../styles/fractal-art/STYLE.md) | أشكال تولّدها القاعدة نفسها تتكرر على مقاييس مختلفة. |
| 7 | [الهندسة المستحيلة](../../styles/impossible-geometry/STYLE.md) | وصلات معقولة موضعيًا تخلق بنية لا يمكن أن توجد ككل. |
| 8 | [التبليط الإجرائي](../../styles/voronoi/STYLE.md) | حدود متطابقة أو بلاطات استبدال أو خلايا فورونوي تغطي المستوي دون فجوات. |
| 9 | [أنماط التفاعل والانتشار](../../styles/reaction-diffusion/STYLE.md) | عمليات انتشار مقترنة تولّد بقعًا أو أشرطة متفرّعة أو أنماطًا شبيهة بالمتاهات. |
| 10 | [فن الخيوط](../../styles/string-art/STYLE.md) | خيوط مستقيمة بين الدبابيس تبني أغلفة منحنية ومساحات مظللة عبر التراكب. |

</details>

[جميع بطاقات الأساليب](../../references/style-library.md)

## الأدوات والتقنيات

**61 أداة وتقنية.** يمكن لوكيلك الجمع بين الأدوات بما يناسب العمل الفني والملفات التي تحتاج إليها.

<details>
<summary>بناء المشهد والكاميرات والإضاءة (8)</summary>

| الأداة | وظيفتها |
| --- | --- |
| [Three.js](../../catalog/references/threejs.md) | بناء مشاهد 3D في المتصفح باستخدام JavaScript ومقارنة زوايا الكاميرا. |
| [Babylon.js](../../catalog/references/babylonjs.md) | بناء مشاهد 3D تفاعلية بمواد مبنية فيزيائيًا وتصدير الأصول المدعومة بصيغة GLB. |
| [Blender Python](../../catalog/references/blender.md) | برمجة الهندسة والكاميرات والمواد والأضواء للتصيير غير الآني. |
| [Mitsuba](../../catalog/references/mitsuba.md) | تصيير انتقال الضوء عبر الزجاج والأوساط المشتِّتة. |
| [POV-Ray](../../catalog/references/pov-ray.md) | تتبّع الأشعة لمشاهد مُعرَّفة بهندسة تحليلية ومجسّمات بوليانية. |
| [OpenSCAD](../../catalog/references/openscad.md) | تعريف مجسّمات مزوّدة بالأبعاد في الشيفرة وتصدير الهندسة للمقاطع أو المساقط. |
| [FreeCAD](../../catalog/references/freecad.md) | بناء أجزاء ومجموعات بارامترية من رسوم تخطيطية مزوّدة بالأبعاد. |
| [Zdog](../../catalog/references/zdog.md) | بناء أشكال شبه 3D مستديرة من مسارات سميكة ومجموعات دوّارة. |

</details>

<details>
<summary>العلامات والملامس والرسوميات الإجرائية (15)</summary>

| الأداة | وظيفتها |
| --- | --- |
| [p5.js](../../catalog/references/p5js.md) | توليد الأنماط والرسوم المتحركة من رسوم JavaScript. |
| [p5.brush](../../catalog/references/p5-brush.md) | رسم المسحات المائية والتظليل الخطي وعلامات شبيهة بالقلم الرصاص بفرش WebGL2. |
| [Rough.js](../../catalog/references/roughjs.md) | منح الأشكال حدودًا تخطيطية وتظليلًا خطيًا. |
| [Canvas 2D](../../catalog/references/canvas2d.md) | رسم الضربات وفن البكسل مباشرة على لوحة رسم في المتصفح. |
| [canvas-sketch](../../catalog/references/canvas-sketch.md) | التحكم في أبعاد الطباعة وبذور العشوائية وتوقيت الإطارات لرسوم JavaScript. |
| [Pillow](../../catalog/references/pillow.md) | رسم تجمّعات البكسل وطلاء الأقنعة وبناء أعمال نقطية في Python. |
| [NumPy](../../catalog/references/numpy.md) | حساب حُبيبات الورق وحقول الصِّبغة والأقنعة في صورة مصفوفات. |
| [Processing](../../catalog/references/processing.md) | توليد صور ثابتة أو متتاليات إطارات في وضع Java. |
| [openFrameworks](../../catalog/references/openframeworks.md) | رسم الخطوط المتعددة والشبكات ورسوميات وحدة معالجة الرسوميات بلغة C++. |
| [Cinder](../../catalog/references/cinder.md) | بناء رسوميات C++ بهندسة OpenGL ومظلِّلات قابلة لإعادة الاستخدام. |
| [nannou](../../catalog/references/nannou.md) | تحويل حالات المحاكاة إلى هندسة والتقاط الإطارات بلغة Rust. |
| [GLSL/WebGL](../../catalog/references/glsl-webgl.md) | توليد الملامس وحقول المسافة والمواد بمظلِّلات الرؤوس والأجزاء. |
| [WGSL/WebGPU](../../catalog/references/wgsl-webgpu.md) | تنفيذ حسابات حقول على وحدة معالجة الرسوميات وتوليد الرسوميات على مرّات متعددة. |
| [regl](../../catalog/references/regl.md) | استخدام أوامر رسم JavaScript قابلة لإعادة الاستخدام للرسم المتكرر بـWebGL وتحديث الملامس. |
| [SkSL](../../catalog/references/sksl.md) | إضافة مواد ومؤثرات بكسل مخصصة داخل Skia. |

</details>

<details>
<summary>المسارات والطبقات والأعمال القابلة للتحرير (14)</summary>

| الأداة | وظيفتها |
| --- | --- |
| [SVG](../../catalog/references/svg.md) | إبقاء المسارات المتجهية والمجموعات والنصوص الحيّة قابلة للتحرير. |
| [SVG.js](../../catalog/references/svgjs.md) | إنشاء عناصر SVG المفردة وضبطها باستخدام JavaScript. |
| [svgwrite](../../catalog/references/svgwrite.md) | كتابة مسارات SVG والرموز القابلة لإعادة الاستخدام والنصوص من بيانات Python. |
| [drawsvg](../../catalog/references/drawsvg.md) | بناء المنحنيات المتجهية ومناطق القصّ والتعريفات القابلة لإعادة الاستخدام في Python. |
| [Paper.js](../../catalog/references/paperjs.md) | تحرير مقابض بيزييه ودمج الأشكال بعمليات المسارات البوليانية. |
| [Fabric.js](../../catalog/references/fabricjs.md) | إنشاء كائنات قابلة للسحب على لوحة الرسم وحفظ المشهد القابل للتحرير بصيغة JSON. |
| [Konva](../../catalog/references/konva.md) | تنظيم الأشكال في طبقات على لوحة الرسم وإضافة مقابض التحديد وتغيير الحجم. |
| [Two.js](../../catalog/references/twojs.md) | إدارة الأشكال والمجموعات ثنائية الأبعاد في شجرة مشهد واحدة لـSVG أو Canvas أو WebGL. |
| [PixiJS](../../catalog/references/pixijs.md) | تنظيم العناصر النقطية ثنائية الأبعاد في حاويات وإعادة استخدام الملامس من أطالس الملامس. |
| [Luxor.jl](../../catalog/references/luxor.md) | إنشاء مسارات وتحويلات ثنائية الأبعاد دقيقة بلغة Julia. |
| [Illustrator](../../catalog/references/illustrator.md) | إنشاء مسارات وإطارات نصية وألواح رسم قابلة للتحرير في ملفات AI الأصلية. |
| [Inkscape](../../catalog/references/inkscape.md) | تنقيح منحنيات SVG والكائنات المفردة والنصوص. |
| [Aseprite](../../catalog/references/aseprite.md) | تحرير أعمال العناصر النقطية بلوحة ألوان ثابتة وطبقات وإطارات حركة مفردة. |
| [Krita](../../catalog/references/krita.md) | إبقاء اللوحات الرقمية قابلة للتحرير كمستندات نقطية متعددة الطبقات. |

</details>

<details>
<summary>التنضيد والمخططات والرسوم التوضيحية (19)</summary>

| الأداة | وظيفتها |
| --- | --- |
| [HTML/CSS](../../catalog/references/html-css.md) | إخراج الملصقات والصفحات بنصوص حيّة وأصول صور متعددة الطبقات. |
| [Typst](../../catalog/references/typst.md) | تنضيد المعادلات والأشكال والتعليقات عبر صفحات متعددة. |
| [TikZ/PGF](../../catalog/references/tikz.md) | رسم مخططات متجهية مُرسّاة داخل مستندات TeX. |
| [Asymptote](../../catalog/references/asymptote.md) | رسم المنحنيات الرياضية والمخططات الهندسية وتسميات الصيغ من إحداثيات دقيقة. |
| [Matplotlib](../../catalog/references/matplotlib.md) | إنشاء أشكال علمية ثابتة بمحاور وشروح محكومة في Python. |
| [Seaborn](../../catalog/references/seaborn.md) | عرض التوزيعات ومقارنة المجموعات بمخططات إحصائية ولوحات فرعية. |
| [R](../../catalog/references/r.md) | حساب الإحصاءات ورسم الأشكال برسوميات R الأساسية. |
| [ggplot2](../../catalog/references/ggplot2.md) | تأليف مخططات R بعلامات وسلالم ولوحات فرعية متراكبة. |
| [Gnuplot](../../catalog/references/gnuplot.md) | رسم الدوال والقياسات بمحاور ونطاقات مُبرمَجة. |
| [D3](../../catalog/references/d3.md) | ربط البيانات بالعلامات لإنشاء رسوميات وشروح مخصصة في المتصفح. |
| [ECharts](../../catalog/references/echarts.md) | بناء مخططات ولوحات بيانات في المتصفح بمفاتيح وخطوط زمنية منسّقة. |
| [Plotly](../../catalog/references/plotly.md) | إنشاء مخططات تفاعلية بالتكبير وقيم التمرير واللوحات المتعددة. |
| [Bokeh](../../catalog/references/bokeh.md) | ربط التحديدات بين مخططات المتصفح التي تتشارك مصدر بيانات واحدًا. |
| [Observable Plot](../../catalog/references/observable-plot.md) | تأليف مخططات شارحة من العلامات واللوحات الفرعية وطبقات الشرح. |
| [Vega](../../catalog/references/vega.md) | تحديد تدفق بيانات المخطط وعلاماته وسلالمه وتفاعلاته. |
| [Vega-Lite](../../catalog/references/vega-lite.md) | وصف طبقات المخطط ومقارناته ولوحاته الفرعية بمواصفة موجزة. |
| [Mermaid](../../catalog/references/mermaid.md) | وصف التدفقات والتسلسلات وانتقالات الحالة نصيًا. |
| [Graphviz](../../catalog/references/graphviz.md) | إخراج الرسوم البيانية تلقائيًا من العقد والحواف والقيود. |
| [D2](../../catalog/references/d2.md) | وصف مخططات البنية بحاويات ووصلات مسمّاة. |

</details>

<details>
<summary>التركيب والتنقيط والتصدير (5)</summary>

| الأداة | وظيفتها |
| --- | --- |
| [resvg](../../catalog/references/resvg.md) | تصيير ملفات SVG المُعدّة إلى PNG بالأبعاد المطلوبة. |
| [ImageMagick](../../catalog/references/imagemagick.md) | قصّ الصور النقطية وقنوات الشفافية ودمجها ومعالجتها من سطر الأوامر. |
| [Cairo](../../catalog/references/cairo.md) | إعادة استخدام المسارات والقصّات وأوامر التركيب عبر PNG وSVG وPDF. |
| [Skia](../../catalog/references/skia.md) | تركيب المسارات وطبقات الصور بمرشّحات، أو تسجيل الأوامر لإعادة تشغيلها. |
| [GIMP](../../catalog/references/gimp.md) | تركيب المناطق المحددة بطبقات نقطية وأقنعة قابلة للتحرير. |

</details>

[اختيار الأدوات والتقنيات](../../references/tool-selection.md)

## الخطوط والتنضيد

**31 مورد خطوط، و25 عائلة، وثماني لغات.** يسرد الفهرس التغطية اللغوية وأدوار النص ووسوم الأسلوب والاقترانات المقترحة.

<p align="center">
  <a href="../../assets/font-specimens.png"><img src="../../assets/font-specimens.png" width="1120" alt="ثلاثة خطوط لكل لغة من ثماني لغات: الصينية المبسّطة واليابانية والكورية والعربية والإنجليزية والفرنسية والإسبانية والروسية"></a>
</p>

[دليل الخطوط](../../fonts/README.md)

## الموارد

| المسار | المحتويات |
| --- | --- |
| [الوثائق](../../docs/README.md) | التثبيت، وشروح أعمال المعرض، ودليل طاولة العمل، والعقود التقنية |
| [مدخل الـ Skill](../../SKILL.md) | سير عمل الرسم ومراجع الأساليب |
| [سير عمل الرسم](../../references/workflow.md) | من الموجز ودراسات التكوين إلى المراجعة المستقلة والتنقيح النهائي |
| [فهرس معرض الأعمال](../../examples/README.md) | صور 2K، وموجّهات، ومصدر قابل للتحرير، وتعليمات إعادة التشغيل |
| [أمثلة التنفيذ](../../docs/execution-examples.md) | أوامر لإعادة تشغيل أعمال المعرض وفتح صورة مكتملة في طاولة العمل |
| [دليل طاولة العمل](../../docs/workbench-guide.md) | تحرير الطبقات والمعاملات، والملاحظات، ومقارنة النسخ، والتصدير |
| [مكتبة الأساليب](../../references/style-library.md) | بطاقات الأساليب وملاحظات التقنيات |
| [مرجع الأدوات](../../catalog/references/) | أدوات الرسم وأدلة التقنيات |
| [دليل الخطوط](../../fonts/README.md) | فهرس الخطوط وخطوط طاولة العمل |
| [أوامر التشغيل](../../runtime/README.md) | المشغّل المحلي، وإعداد الاعتماديات، وأدوات التصدير |

[رخصة Apache 2.0](../../LICENSE) · [إشعارات الأطراف الثالثة](../../THIRD_PARTY_NOTICES.md)

</div>
