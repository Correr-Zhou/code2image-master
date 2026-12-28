<h1 align="center">🖼️ Code2Image Master</h1>

<p align="center">
  <strong>코딩 에이전트가 당신의 아이디어를 편집 가능한 작품으로 바꿔 주는, Skill로 패키징된 강력한 툴킷.</strong>
</p>

<p align="center">
  <a href="#주요-기능">주요 기능</a> ·
  <a href="#커뮤니티">커뮤니티</a> ·
  <a href="#설치">설치</a> ·
  <a href="#빠른-시작">빠른 시작</a> ·
  <a href="#워크벤치">워크벤치</a> ·
  <a href="#갤러리">갤러리</a> ·
  <a href="#스타일">스타일</a> ·
  <a href="#도구와-기법">도구와 기법</a> ·
  <a href="#타이포그래피">타이포그래피</a> ·
  <a href="../../docs/README.md">문서</a>
</p>

<p align="center">
  <a href="../../README.md"><kbd>English</kbd></a>
  <a href="README.zh-CN.md"><kbd>简体中文</kbd></a>
  <a href="README.zh-Hant.md"><kbd>繁體中文</kbd></a>
  <a href="README.ja.md"><kbd>日本語</kbd></a>
  <kbd><strong>한국어</strong></kbd>
  <a href="README.fr.md"><kbd>Français</kbd></a>
  <a href="README.es.md"><kbd>Español</kbd></a>
  <a href="README.ru.md"><kbd>Русский</kbd></a>
  <a href="README.ar.md"><kbd>العربية</kbd></a>
</p>

https://github.com/user-attachments/assets/aabeb587-8191-41e6-9623-937db554781c

## 주요 기능

- **101가지 스타일, 61가지 도구와 기법, 8개 언어를 아우르는 31가지 폰트를 지원한다.** 순수미술, 그래픽 디자인, 과학적 시각화, 3D 장면을 하나의 툴킷에서 다룬다.
- **초안을 먼저, 완성은 여러 차례에 걸쳐.** 독립적인 리뷰 에이전트가 렌더링된 작품의 문제를 짚어내면, 작화 에이전트가 수정하고 다시 렌더링해 재제출한다.
- **계산으로 그림을 빚는다.** 3D에서 카메라 앵글을 시험하고, 역운동학으로 포즈를 풀며, 가림, 조명, 지지, 변형, 굴절, 액체의 형태를 계산한다.
- **브라우저에서 작품을 편집한다.** 텍스트를 고치고, 레이어를 옮기고, 파라미터를 조정하고, 캔버스 위에 바로 메모를 붙인다.



## 커뮤니티

커뮤니티가 Code2Image Master로 만든 것들:

<table>
<tr>
<td width="18%" align="center">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606"><img src="../../assets/community/easya-bloom-where-you-are-planted.jpg" width="135" alt="흰 담장 위로 넘쳐나는 코스모스와 데이지 사진과, 그 아래 같은 장면을 오일 파스텔로 다시 그리고 Bloom where you are planted라는 손글씨를 더한 이미지"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://x.com/Callmeeasya/status/2134255420453892606">Easya의 X 소개 글</a>: 사진을 오일 파스텔 엽서로 다시 그리고, 각각에 손글씨 한 줄과 붉은 낙관을 더했다. 이 글은 <b>45K+</b> 조회와 <b>1K+</b> 좋아요를 기록했다.
</td>
</tr>
<tr>
<td width="18%" align="center">
  <a href="https://tools.sharedinventions.com/styles/"><img src="../../assets/community/sharedinventions-style-gallery.jpg" width="135" alt="Code2Image 스타일 갤러리 페이지. Marks, lines and grain 계열의 스타일 샘플 이미지가 격자로 나열되어 있다"></a>
</td>
<td width="82%" valign="middle">
  <a href="https://tools.sharedinventions.com/styles/">Code2Image 스타일 갤러리</a>: Shared Inventions가 스타일 라이브러리 전체를 한 페이지에 펼쳐 놓았다. 101가지 스타일마다 샘플 이미지가 있고, 각각 그 그림이 따른 스타일 카드로 이어진다.
</td>
</tr>
</table>

무언가 그렸다면 풀 리퀘스트를 보내 여기에 추가해 보자!

## 설치

### 에이전트로 설치

아래 내용을 Codex나 Claude Code에 붙여 넣는다. 설치가 확인되면 바로 [빠른 시작](#빠른-시작)으로 넘어간다.

```text
Install Code2Image Master from https://github.com/Correr-Zhou/code2image-master by following its README.
```

<details>
<summary><strong>NPX Skills로 설치</strong></summary>

Code2Image Master를 직접 설치할 때 가장 권장되는 방법이다. Node.js 22 이상과 npm이 필요하다.

```sh
npx skills add https://github.com/correr-zhou/code2image-master --skill code2image-master
```

The Skill lands in `.agents/skills/code2image-master`. Install its runtime dependencies from there.

```sh
npm --prefix .agents/skills/code2image-master/runtime ci --omit=dev
```

</details>

<details>
<summary><strong>수동 설치</strong></summary>

아래 명령을 실행해 저장소를 내려받고 의존성을 설치한다. Git, Node.js 22 이상, npm이 필요하다.

```sh
git clone --depth 1 https://github.com/Correr-Zhou/code2image-master.git
cd code2image-master
npm --prefix runtime ci --omit=dev
```

저장소 루트에서 사용 중인 호스트에 맞는 명령으로 Skill을 등록한다.

```sh
# Codex
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/code2image-master

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/code2image-master
```

graphite 스타일을 조회해 설치 상태를 확인한다.

```sh
node scripts/c2i.mjs styles show graphite
```

[설치 가이드](../../docs/installation.md)

</details>

## 빠른 시작

### 이미지 만들기

아래 프롬프트를 붙여 넣어 코딩 에이전트에게 첫 장면을 그리게 한다.

```text
Use Code2Image Master to draw a watercolor of a red mailbox in the snow.
```

### 쇼케이스 재실행

모든 쇼케이스에는 소스와 자체 재실행 안내가 들어 있다. [빌려온 손](../../examples/borrowed-hands/README.md)을 재실행하려면 저장소 루트에서 아래 명령을 실행한다.

```sh
cd examples/borrowed-hands/source
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py --output final.png
```

[쇼케이스 전체 보기](../../examples/README.md)

## 워크벤치

에이전트에게 완성된 작품을 워크벤치에서 열어 달라고 요청한다. 브라우저에서는 Layers에서 편집 가능한 텍스트를 선택하고, 점이나 사각형 메모를 남기며, 등록된 작화 파라미터를 조정할 수 있다. Update를 누르면 미리보기가 다시 생성된다. 완성된 버전들을 비교하고 최신 버전을 PNG나 소스 번들로 내보낼 수 있다.

<p align="center">
  <a href="../../assets/workbench-scientific-results.png"><img src="../../assets/workbench-scientific-results.png" width="1120" alt="영문 Code2Image Master 워크벤치. 과학 결과 도표의 제목이 선택되어 있고 Layers에 해당 텍스트 속성이 열려 있다"></a>
</p>

[쇼케이스 예시 열기](../../docs/execution-examples.md#how-much-evidence-fits--%E5%A4%9A%E5%B0%91%E8%AF%81%E6%8D%AE%E6%89%8D%E5%A4%9F) · [워크벤치 가이드](../../docs/workbench-guide.md)

## 갤러리

**열 개 스타일 계열에 걸친 101점의 오리지널 작품.** 이미지를 클릭하면 2K JPEG를, 제목을 클릭하면 원래 브리프와 편집 가능한 소스, 재실행 명령을 볼 수 있다.

[쇼케이스 목록](../../examples/README.md) · [스타일 라이브러리](../../references/style-library.md)

### 필치, 선, 결

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/borrowed-hands/showcase.jpg"><img src="../../assets/showcase-thumbs/borrowed-hands.jpg" width="368" alt="매달린 고래 골격 아래에서 뼈 하나를 주고받는 두 박물관 복원가"></a><br><sub><b>흑연 스케치</b><br><a href="../../examples/borrowed-hands/README.md">빌려온 손</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/after-the-curtain/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-curtain.jpg" width="368" alt="텅 빈 극장에서 꽃 한 송이를 집어 드는 무대 담당자"></a><br><sub><b>목탄화</b><br><a href="../../examples/after-the-curtain/README.md">막이 조용히 내렸을 때</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-blue-the-sea-sent/showcase.jpg"><img src="../../assets/showcase-thumbs/a-blue-the-sea-sent.jpg" width="176" alt="조수 웅덩이의 두 바위 사이에 놓인 코발트색 바다 유리"></a><br><sub><b>색연필</b><br><a href="../../examples/a-blue-the-sea-sent/README.md">바다가 보내온 푸름</a></sub></td>
    <td align="center"><a href="../../examples/spring-beneath-the-bridge/showcase.jpg"><img src="../../assets/showcase-thumbs/spring-beneath-the-bridge.jpg" width="176" alt="리벳으로 이어 붙인 철교 아래의 제비들"></a><br><sub><b>펜 드로잉</b><br><a href="../../examples/spring-beneath-the-bridge/README.md">다리 아래의 봄</a></sub></td>
    <td align="center"><a href="../../examples/the-wind-through-the-coats/showcase.jpg"><img src="../../assets/showcase-thumbs/the-wind-through-the-coats.jpg" width="176" alt="바람 속에서 주황색 작업복을 건네는 두 도로 작업자"></a><br><sub><b>마커</b><br><a href="../../examples/the-wind-through-the-coats/README.md">작업복을 지나는 바람</a></sub></td>
    <td align="center"><a href="../../examples/night-beneath-the-surface/showcase.jpg"><img src="../../assets/showcase-thumbs/night-beneath-the-surface.jpg" width="176" alt="이끼 덮인 돌에서 날아오르는 나방"></a><br><sub><b>점묘법</b><br><a href="../../examples/night-beneath-the-surface/README.md">표면 아래의 밤</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-greenhouse-after-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-greenhouse-after-the-snow.jpg" width="176" alt="문간에서 바라본 텅 빈 온실. 왼쪽 위 유리 한 장이 빠진 자리 둘레로 박공지붕에 눈이 쌓여 있다. 옅은 금빛 사선이 작업대 위의 테라코타 화분 셋과 초록 모종 둘을 가로지르고, 유리 너머에는 푸른 회색 눈더미가 보인다."></a><br><sub><b>크레용</b><br><a href="../../examples/the-greenhouse-after-the-snow/README.md">눈이 그친 온실</a></sub></td>
    <td align="center"><a href="../../examples/a-constellation-in-cold-storage/showcase.jpg"><img src="../../assets/showcase-thumbs/a-constellation-in-cold-storage.jpg" width="176" alt="어두운 냉장실에서 손전등이 흰 월하향을 비춘다"></a><br><sub><b>초크 드로잉</b><br><a href="../../examples/a-constellation-in-cold-storage/README.md">냉장실의 별자리</a></sub></td>
    <td align="center"><a href="../../examples/tides-in-a-trace-of-salt/showcase.jpg"><img src="../../assets/showcase-thumbs/tides-in-a-trace-of-salt.jpg" width="176" alt="두루마리에 기대어 세운 단면 앵무조개 껍데기와 종이 위로 흘러내린 마른 해초"></a><br><sub><b>실버포인트</b><br><a href="../../examples/tides-in-a-trace-of-salt/README.md">소금 자국에 남은 조수</a></sub></td>
    <td align="center"><a href="../../examples/a-belated-embrace/showcase.jpg"><img src="../../assets/showcase-thumbs/a-belated-embrace.jpg" width="176" alt="끊기지 않은 하나의 선으로 그린, 여행 가방과 역 개찰구 옆에서 포옹하는 두 사람"></a><br><sub><b>연속선 드로잉</b><br><a href="../../examples/a-belated-embrace/README.md">뒤늦은 포옹</a></sub></td>
  </tr>
</table>

### 안료, 겹칠, 입체 표현

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-rice-fields-hold-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/the-rice-fields-hold-the-sky.jpg" width="368" alt="아침 안개 속 물을 댄 계단식 논에서 날아오르는 백로"></a><br><sub><b>수채화</b><br><a href="../../examples/the-rice-fields-hold-the-sky/README.md">논이 하늘을 담다</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/before-the-whiteout/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-whiteout.jpg" width="368" alt="오른쪽에는 가느다란 바위섬 위에 짙은 가문비나무들이 서서 잔잔한 회색 물에 비친다. 왼쪽으로는 옅은 푸른빛의 좁은 띠 위로, 비껴 내리는 눈 사이에 희미한 능선이 드러난다."></a><br><sub><b>과슈</b><br><a href="../../examples/before-the-whiteout/README.md">화이트아웃이 오기 전</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-pool-in-winter/showcase.jpg"><img src="../../assets/showcase-thumbs/the-pool-in-winter.jpg" width="176" alt="텅 빈 수영장에서 빨간 레인 로프를 걷어 올리는 두 관리인"></a><br><sub><b>아크릴화</b><br><a href="../../examples/the-pool-in-winter/README.md">겨울의 수영장</a></sub></td>
    <td align="center"><a href="../../examples/a-bell-full-of-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/a-bell-full-of-rain.jpg" width="176" alt="새벽, 나무 받침에 걸린 채 빗물을 담고 있는 낡은 청동 종"></a><br><sub><b>유화 / 임파스토</b><br><a href="../../examples/a-bell-full-of-rain/README.md">빗물이 고인 종</a></sub></td>
    <td align="center"><a href="../../examples/the-windfall/showcase.jpg"><img src="../../assets/showcase-thumbs/the-windfall.jpg" width="176" alt="부서진 상자에서 쏟아져 자갈 비탈을 굴러 내리는 블러드 오렌지"></a><br><sub><b>오일 파스텔</b><br><a href="../../examples/the-windfall/README.md">바람이 떨군 것</a></sub></td>
    <td align="center"><a href="../../examples/where-the-dunes-keep-the-day/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-dunes-keep-the-day.jpg" width="176" alt="해 질 녘, 모래언덕 풀이 마지막 온기를 머금은 모래와 만나는 자리에 멈춰 선 여우"></a><br><sub><b>소프트 파스텔</b><br><a href="../../examples/where-the-dunes-keep-the-day/README.md">모래언덕이 낮을 간직한 곳</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-shadow-of-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shadow-of-the-stair.jpg" width="176" alt="돌계단과 그 그림자 아래에서 젖은 꽃잎을 쓸고 있는 관리인"></a><br><sub><b>펜과 담채</b><br><a href="../../examples/the-shadow-of-the-stair/README.md">돌계단의 그림자</a></sub></td>
    <td align="center"><a href="../../examples/the-falcons-hood/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcons-hood.jpg" width="176" alt="횃대의 매가 지켜보는 가운데 가죽 두건을 손보는 견습생"></a><br><sub><b>에그 템페라</b><br><a href="../../examples/the-falcons-hood/README.md">매의 두건</a></sub></td>
    <td align="center"><a href="../../examples/the-orchard-on-the-stair/showcase.jpg"><img src="../../assets/showcase-thumbs/the-orchard-on-the-stair.jpg" width="176" alt="테라코타색 옷을 입은 일꾼이 한 손으로 열매 달린 가지를 붙잡고 다른 손으로 모과를 내린다. 아래에 앉은 푸른 옷의 일꾼이 버들 바구니 위에서 그것을 받는다. 먼 언덕에는 과수원 고랑과 마을들이 늘어서 있다."></a><br><sub><b>프레스코</b><br><a href="../../examples/the-orchard-on-the-stair/README.md">계단 위의 과수원</a></sub></td>
    <td align="center"><a href="../../examples/the-last-turn-of-the-carousel/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-turn-of-the-carousel.jpg" width="176" alt="어둠 속으로 사라지는 전구 줄 아래 윤기 나는 회전목마 말"></a><br><sub><b>에어브러시 일러스트레이션</b><br><a href="../../examples/the-last-turn-of-the-carousel/README.md">회전목마의 마지막 한 바퀴</a></sub></td>
  </tr>
</table>

### 분판, 판, 압인

<table>
  <tr>
    <td align="center"><a href="../../examples/the-velodrome-holds-its-breath/showcase.jpg"><img src="../../assets/showcase-thumbs/the-velodrome-holds-its-breath.jpg" width="240" alt="단색 하프톤으로 인쇄된, 실내 경사 주로를 도는 트랙 사이클 선수 세 명"></a><br><sub><b>하프톤 인쇄</b><br><a href="../../examples/the-velodrome-holds-its-breath/README.md">숨을 멈춘 벨로드롬</a></sub></td>
    <td align="center"><a href="../../examples/the-winter-conservatory/showcase.jpg"><img src="../../assets/showcase-thumbs/the-winter-conservatory.jpg" width="240" alt="겨울 철골 유리 온실의 통로를 가로질러 뻗은 야자나무"></a><br><sub><b>에칭</b><br><a href="../../examples/the-winter-conservatory/README.md">겨울 온실</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-in-negative/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-in-negative.jpg" width="240" alt="푸른색과 종이 흰색으로 겹쳐진 반투명한 잎이 달린, 부러진 은행나무 가지"></a><br><sub><b>시아노타이프</b><br><a href="../../examples/the-garden-in-negative/README.md">음화로 남은 정원</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-sail-comes-down/showcase.jpg"><img src="../../assets/showcase-thumbs/the-sail-comes-down.jpg" width="240" alt="정박한 어선에서 바람을 머금은 돛을 내리는 두 선원"></a><br><sub><b>목판화</b><br><a href="../../examples/the-sail-comes-down/README.md">돛을 내리다</a></sub></td>
    <td align="center"><a href="../../examples/night-garden/showcase.jpg"><img src="../../assets/showcase-thumbs/night-garden.jpg" width="240" alt="남색과 주홍으로 인쇄된 '밤의 정원' 포스터. 나방 한 마리가 꽃에서 꿀을 빨고 있다"></a><br><sub><b>리소</b><br><a href="../../examples/night-garden/README.md">밤의 정원</a></sub></td>
    <td align="center"><a href="../../examples/the-umbrella-crossing/showcase.jpg"><img src="../../assets/showcase-thumbs/the-umbrella-crossing.jpg" width="240" alt="비에 젖은 횡단보도의 보행자들 사이로 보이는 빨강과 노랑 우산"></a><br><sub><b>스크린 인쇄</b><br><a href="../../examples/the-umbrella-crossing/README.md">우산의 횡단보도</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-field-before-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-field-before-snow.jpg" width="240" alt="눈이 오기 전, 돌담의 트인 곳으로 몸을 돌리는 말 세 마리"></a><br><sub><b>석판화</b><br><a href="../../examples/the-field-before-snow/README.md">눈 내리기 전의 들판</a></sub></td>
    <td align="center"><a href="../../examples/the-watchmakers-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-watchmakers-midnight.jpg" width="240" alt="은은한 빛 속의 열린 회중시계, 빠져나온 톱니바퀴, 검은 천"></a><br><sub><b>동판 메조틴트</b><br><a href="../../examples/the-watchmakers-midnight/README.md">시계공의 자정</a></sub></td>
    <td align="center"><a href="../../examples/the-tide-erases-the-path/showcase.jpg"><img src="../../assets/showcase-thumbs/the-tide-erases-the-path.jpg" width="240" alt="밀려드는 물마루 아래로 사라져 가는 발자국"></a><br><sub><b>모노타이프</b><br><a href="../../examples/the-tide-erases-the-path/README.md">밀물이 길을 지우다</a></sub></td>
  </tr>
</table>

### 접기, 조립, 공예 표면

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-hares-between-the-rows/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hares-between-the-rows.jpg" width="368" alt="옅은 겨울 이랑 사이에서 하나는 웅크리고 하나는 뛰어오르는, 검게 오려낸 산토끼 두 마리"></a><br><sub><b>페이퍼 커팅</b><br><a href="../../examples/the-hares-between-the-rows/README.md">이랑 사이의 산토끼</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lost-mitten/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lost-mitten.jpg" width="368" alt="비에 젖은 빨래방에서 밝은색 벙어리장갑으로 손을 뻗는 아이"></a><br><sub><b>종이 콜라주</b><br><a href="../../examples/the-lost-mitten/README.md">잃어버린 벙어리장갑</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-gorge-opens/showcase.jpg"><img src="../../assets/showcase-thumbs/the-gorge-opens.jpg" width="176" alt="접은 종이 강둑 사이, 강을 가로지르는 빨간 종이 구름다리"></a><br><sub><b>종이 조형</b><br><a href="../../examples/the-gorge-opens/README.md">협곡이 열리다</a></sub></td>
    <td align="center"><a href="../../examples/the-kingfishers-wake/showcase.jpg"><img src="../../assets/showcase-thumbs/the-kingfishers-wake.jpg" width="176" alt="은빛 물고기를 물고 물결에서 솟아오르는, 파랑과 주황 실로 수놓은 물총새"></a><br><sub><b>자수</b><br><a href="../../examples/the-kingfishers-wake/README.md">물총새가 남긴 물결</a></sub></td>
    <td align="center"><a href="../../examples/where-the-current-splits/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-current-splits.jpg" width="176" alt="화면을 가득 채운 모자이크. 꼬리가 갈라진 두 마리 물고기가 몸을 휘며 회색과 자두색 돌 양옆으로 갈라지고, 그 둘레를 초록과 파랑 타일 줄이 길게 감싼다."></a><br><sub><b>모자이크</b><br><a href="../../examples/where-the-current-splits/README.md">물살이 갈라지는 곳</a></sub></td>
    <td align="center"><a href="../../examples/a-window-for-returning/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-for-returning.jpg" width="176" alt="역광을 받은 스테인드글라스 바다 풍경이 화면을 채운다. 중앙 왼쪽의 붉은 선체 돛단배가 청록빛 파도 사이를 지나 오른쪽으로 향하고, 그 끝에는 호박색과 보라색 유리로 둘러싸인 작은 등대가 있다."></a><br><sub><b>스테인드글라스</b><br><a href="../../examples/a-window-for-returning/README.md">돌아오기 위한 창</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-flock-through-the-pass/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-through-the-pass.jpg" width="176" alt="사이프러스 사이 트인 곳에서 퍼져 나오는 양떼를 짜 넣은 벽걸이 태피스트리"></a><br><sub><b>씨실 중심 태피스트리</b><br><a href="../../examples/the-flock-through-the-pass/README.md">고갯길을 지나는 양떼</a></sub></td>
    <td align="center"><a href="../../examples/the-first-blossom/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-blossom.jpg" width="176" alt="화면을 가득 채운 청자 부조. 굵고 마디진 가지가 왼쪽 아래에서 들어와 부러진 끝에서 멈춘다. 더 가는 가지 하나가 그 아래로 휘어 작은 꽃봉오리들을 지나 오른쪽 위의 옅은 다섯 잎 꽃으로 이어진다."></a><br><sub><b>유약 도자 부조</b><br><a href="../../examples/the-first-blossom/README.md">첫 꽃</a></sub></td>
    <td align="center"><a href="../../examples/the-house-above-the-ravine/showcase.jpg"><img src="../../assets/showcase-thumbs/the-house-above-the-ravine.jpg" width="176" alt="목재 마케트리 풍경의 왼쪽 위에 작은 집과 전나무 무리가 자리한다. 밝은 디딤돌이 어두운 절벽 위 턱까지 내려간다. 비스듬히 자른 붉은빛과 옅은 빛 나뭇결 조각들이 건너편 비탈과 먼 능선을 이룬다."></a><br><sub><b>목재 마케트리</b><br><a href="../../examples/the-house-above-the-ravine/README.md">골짜기 위의 집</a></sub></td>
    <td align="center"><a href="../../examples/magnolia-at-midnight/showcase.jpg"><img src="../../assets/showcase-thumbs/magnolia-at-midnight.jpg" width="176" alt="검은 바탕 위로 왼쪽 아래에서 휘어 들어온 가지가 작은 꽃 하나를 지나 진주빛 목련 꽃잎이 크게 펼쳐진 곳에 닿는다. 금빛 꽃술과 점점 작아지는 낱 꽃잎 세 장이 오른쪽으로 이어진다."></a><br><sub><b>나전칠기</b><br><a href="../../examples/magnolia-at-midnight/README.md">자정의 목련</a></sub></td>
  </tr>
</table>

### 지역별 시각 전통

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-clouds-leave-a-passage/showcase.jpg"><img src="../../assets/showcase-thumbs/the-clouds-leave-a-passage.jpg" width="368" alt="안개 가득한 산 사이 좁은 다리를 홀로 건너는 사람이 있는 수묵 산수"></a><br><sub><b>중국 수묵화</b><br><a href="../../examples/the-clouds-leave-a-passage/README.md">구름이 길을 내어주다</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/the-lotus-leaf-lets-go/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lotus-leaf-lets-go.jpg" width="368" alt="청록빛 연잎의 접힌 가장자리에 맺힌 맑은 물방울 위의 붉은 잠자리"></a><br><sub><b>공필 중채화</b><br><a href="../../examples/the-lotus-leaf-lets-go/README.md">연잎이 놓아주다</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/before-the-deer-crosses/showcase.jpg"><img src="../../assets/showcase-thumbs/before-the-deer-crosses.jpg" width="176" alt="왼쪽의 좁은 황토빛 기슭에 흰 점박이 사슴이 옆모습으로 서 있다. 굽힌 앞다리가 차오르는 푸른 물살 위에 떠 있다. 작고 뾰족한 바위들이 닳은 붉은 화면을 끊어 놓는다."></a><br><sub><b>둔황 벽화</b><br><a href="../../examples/before-the-deer-crosses/README.md">사슴이 건너기 전</a></sub></td>
    <td align="center"><a href="../../examples/the-first-ripe-berry/showcase.jpg"><img src="../../assets/showcase-thumbs/the-first-ripe-berry.jpg" width="176" alt="따뜻한 아이보리 바탕 위의 평면적인 우크라이나 페트리키우카 그림. 청록빛 새가 왼쪽 아래에서 오른쪽 위로 뻗은 가지에 앉아 있고, 길게 뻗은 꼬리가 분홍 꽃 아래로 드리운다. 부리는 굽은 줄기에 달린 붉은 열매 바로 앞에서 멈춘다."></a><br><sub><b>페트리키우카 장식화</b><br><a href="../../examples/the-first-ripe-berry/README.md">처음 익은 열매</a></sub></td>
    <td align="center"><a href="../../examples/the-vase-holds-the-spring/showcase.jpg"><img src="../../assets/showcase-thumbs/the-vase-holds-the-spring.jpg" width="176" alt="분홍, 주홍, 연한 파랑, 황토색 모란을 청화백자 화병에 꽂아 그린 병풍. 청록빛 괴석 위에서 작은 새 두 마리가 마주 보고, 떨어진 꽃잎들이 위쪽 폭을 가로지른다."></a><br><sub><b>한국 민화</b><br><a href="../../examples/the-vase-holds-the-spring/README.md">꽃병에 담긴 봄</a></sub></td>
    <td align="center"><a href="../../examples/the-falcon-crosses-the-court/showcase.jpg"><img src="../../assets/showcase-thumbs/the-falcon-crosses-the-court.jpg" width="176" alt="매잡이와 회랑 사이, 비스듬히 그려진 연못 위를 가로지르는 매를 담은 페르시아 세밀화"></a><br><sub><b>페르시아 세밀화</b><br><a href="../../examples/the-falcon-crosses-the-court/README.md">매가 뜰을 가로지르다</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-river-remembers-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/the-river-remembers-the-rain.jpg" width="176" alt="작은 물고기 떼와 함께 갈색 물살 쪽으로 몸을 트는, 무늬로 가득 채워진 커다란 곤드 물고기"></a><br><sub><b>인도 곤드 회화</b><br><a href="../../examples/the-river-remembers-the-rain/README.md">강은 비를 기억한다</a></sub></td>
    <td align="center"><a href="../../examples/when-the-balsas-bends/showcase.jpg"><img src="../../assets/showcase-thumbs/when-the-balsas-bends.jpg" width="176" alt="청록빛 강이 왼쪽 아래에서 들어와 황갈색 단구와 바위를 휘감고, 적갈색과 올리브빛 언덕 사이로 멀어진다. 섬유질이 드러난 황토색 종이 위로 가지를 뻗은 작은 나무들과 갈대가 강기슭에 늘어서 있다."></a><br><sub><b>멕시코 아마테 수피지 회화</b><br><a href="../../examples/when-the-balsas-bends/README.md">발사스강이 굽이칠 때</a></sub></td>
    <td align="center"><a href="../../examples/the-hare-that-stole-the-moon/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hare-that-stole-the-moon.jpg" width="176" alt="붉고 푸른 담쟁이 테두리를 두른, 마주 놓인 두 장의 양피지. 왼쪽에는 라틴어 루브릭 아래 별빛 어린 마을이 있다. 오른쪽에서는 산토끼가 휘어진 줄기에 앞발을 디디고, 파란 이니셜 판에 O 모양으로 비어 있는 자리에서 기울어진 금빛 O를 끌어내고 있다."></a><br><sub><b>서양 중세 필사본 채식</b><br><a href="../../examples/the-hare-that-stole-the-moon/README.md">달을 훔친 산토끼</a></sub></td>
    <td align="center"><a href="../../examples/the-garden-of-green-tara/showcase.jpg"><img src="../../assets/showcase-thumbs/the-garden-of-green-tara.jpg" width="176" alt="연못과 산중 정원 위에 모신 녹색 타라를 그린 티베트 탕카풍 그림"></a><br><sub><b>티베트 탕카</b><br><a href="../../examples/the-garden-of-green-tara/README.md">녹색 타라의 정원</a></sub></td>
  </tr>
</table>

### 그래픽 구성과 레이아웃

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/after-the-factory/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-factory.jpg" width="368" alt="커다란 글자와 뚝 잘린 파형이 있는 빨강과 검정의 브루탈리즘 공장 포스터"></a><br><sub><b>브루탈리즘 포스터</b><br><a href="../../examples/after-the-factory/README.md">공장이 멈춘 뒤</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/at-the-edge-of-the-sky/showcase.jpg"><img src="../../assets/showcase-thumbs/at-the-edge-of-the-sky.jpg" width="368" alt="부채꼴 천문도 아래 계단식 정면이 놓인 아르 데코 천문관 포스터"></a><br><sub><b>아르 데코</b><br><a href="../../examples/at-the-edge-of-the-sky/README.md">하늘의 가장자리에서</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/sound-in-space/showcase.jpg"><img src="../../assets/showcase-thumbs/sound-in-space.jpg" width="176" alt="퍼져 나가는 빨간 음파와 그보다 작은 검은 반사파를 담은 바우하우스 음향 포스터"></a><br><sub><b>바우하우스</b><br><a href="../../examples/sound-in-space/README.md">공간 속의 소리</a></sub></td>
    <td align="center"><a href="../../examples/read-the-city/showcase.jpg"><img src="../../assets/showcase-thumbs/read-the-city.jpg" width="176" alt="커다란 검은 헤드라인과 네 개의 빨간 노선 띠로 구성된 스위스 타이포그래피 포스터"></a><br><sub><b>스위스 타이포그래피</b><br><a href="../../examples/read-the-city/README.md">도시를 읽다</a></sub></td>
    <td align="center"><a href="../../examples/the-open-interval/showcase.jpg"><img src="../../assets/showcase-thumbs/the-open-interval.jpg" width="176" alt="점점 넓어지는 흰 간격이 있는 빨강, 파랑, 노랑, 하양, 검정의 데 스테일 구성"></a><br><sub><b>데 스테일</b><br><a href="../../examples/the-open-interval/README.md">열린 간격</a></sub></td>
    <td align="center"><a href="../../examples/side-b/showcase.jpg"><img src="../../assets/showcase-thumbs/side-b.jpg" width="176" alt="회전하는 레코드와 보라색 바탕, B면 라벨, 산호빛 지그재그가 있는 멤피스 포스터"></a><br><sub><b>멤피스 디자인</b><br><a href="../../examples/side-b/README.md">B면</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-night-orchard/showcase.jpg"><img src="../../assets/showcase-thumbs/the-night-orchard.jpg" width="176" alt="휘어지는 선인장 줄기와 빛나는 꽃이 아이보리색 글자 옆에 놓인 아르 누보 식물 포스터"></a><br><sub><b>아르 누보</b><br><a href="../../examples/the-night-orchard/README.md">밤의 과수원</a></sub></td>
    <td align="center"><a href="../../examples/breath-between-bells/showcase.jpg"><img src="../../assets/showcase-thumbs/breath-between-bells.jpg" width="176" alt="길게 벌어진 간격을 사이에 둔 두 개의 커다란 대문자 B에서 점점 작아지는 울트라마린 글자"></a><br><sub><b>타이포그래피 포스터</b><br><a href="../../examples/breath-between-bells/README.md">종과 종 사이의 숨</a></sub></td>
    <td align="center"><a href="../../examples/room-for-a-pause/showcase.jpg"><img src="../../assets/showcase-thumbs/room-for-a-pause.jpg" width="176" alt="크림색 바탕 위의 간결한 파란 일시정지 기호. 가운데에 사람의 옆얼굴이 오려져 있다"></a><br><sub><b>미니멀리즘 그래픽 디자인</b><br><a href="../../examples/room-for-a-pause/README.md">쉼을 위한 자리</a></sub></td>
    <td align="center"><a href="../../examples/the-still-point/showcase.jpg"><img src="../../assets/showcase-thumbs/the-still-point.jpg" width="176" alt="가는 파랑과 주황 줄무늬가 물결치는 화면에 뚫린 크림색 공백"></a><br><sub><b>옵 아트</b><br><a href="../../examples/the-still-point/README.md">고요한 중심</a></sub></td>
  </tr>
</table>

### 캐릭터 연기와 서사 일러스트레이션

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-weight-of-the-bell/showcase.jpg"><img src="../../assets/showcase-thumbs/the-weight-of-the-bell.jpg" width="368" alt="크게 흔들리는 종의 줄을 온몸으로 버티는 타종수를 그린 잉킹 종탑 장면"></a><br><sub><b>만화 잉킹</b><br><a href="../../examples/the-weight-of-the-bell/README.md">종의 무게</a></sub></td>
    <td align="center"><a href="../../examples/the-third-dancer/showcase.jpg"><img src="../../assets/showcase-thumbs/the-third-dancer.jpg" width="176" alt="두 무용수가 손을 맞잡아 연습실 벽에 더 큰 무용수 하나의 실루엣을 드리운다"></a><br><sub><b>내러티브 실루엣 일러스트레이션</b><br><a href="../../examples/the-third-dancer/README.md">세 번째 무용수</a></sub></td>
    <td align="center"><a href="../../examples/an-island-for-two/showcase.jpg"><img src="../../assets/showcase-thumbs/an-island-for-two.jpg" width="176" alt="주황색 비옷을 입은 사람이 머뭇거리는 작은 개에게 마른 디딤돌을 내어 준다"></a><br><sub><b>플랫 벡터 일러스트레이션</b><br><a href="../../examples/an-island-for-two/README.md">둘만의 섬</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/someone-left-the-light-running/showcase.jpg"><img src="../../assets/showcase-thumbs/someone-left-the-light-running.jpg" width="176" alt="대사 없는 흑백 차고 내부. 챙 모자를 쓴 검차원이 창이 텅 빈 어두운 전차 왼쪽에 서 있다. 점검등이 전차 앞면 아래쪽과 바퀴 하나, 오른쪽 아래에서 다가오는 젖은 신발 자국을 비춘다."></a><br><sub><b>필름 누아르 만화</b><br><a href="../../examples/someone-left-the-light-running/README.md">누군가 불을 켜두고 갔다</a></sub></td>
    <td align="center"><a href="../../examples/one-floor-too-high/showcase.jpg"><img src="../../assets/showcase-thumbs/one-floor-too-high.jpg" width="176" alt="위층 문 앞에서 빨간 소포를 든 배달원이 아래층에서 손짓하는 주민을 알아챈다"></a><br><sub><b>리뉴 클레르 만화</b><br><a href="../../examples/one-floor-too-high/README.md">한 층 위</a></sub></td>
    <td align="center"><a href="../../examples/the-last-seat-on-the-branch/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-seat-on-the-branch.jpg" width="176" alt="둥글고 따뜻한 색의 올빼미가 휘어진 가지 위에 작은 파랑새의 자리를 내어 준다"></a><br><sub><b>기하학적 그림책 일러스트레이션</b><br><a href="../../examples/the-last-seat-on-the-branch/README.md">가지 위 마지막 자리</a></sub></td>
    <td align="center"><a href="../../examples/the-city-on-mute/showcase.jpg"><img src="../../assets/showcase-thumbs/the-city-on-mute.jpg" width="176" alt="스피커와 가위표가 그려진 거대한 빨간 키가 금빛 종을 내리누른다. 왼쪽 받침 아래로 어두운 지붕의 균열이 벌어지며, 청록색 건물의 두 부분 사이에 옅고 들쭉날쭉한 틈이 생긴다."></a><br><sub><b>에디토리얼 메타포 일러스트레이션</b><br><a href="../../examples/the-city-on-mute/README.md">음소거된 도시</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/public-consultation/showcase.jpg"><img src="../../assets/showcase-thumbs/public-consultation.jpg" width="176" alt="은발의 의장이 나무 단상 뒤에서 웃고 있다. 봉투 하나가 놋쇠 투입구로 들어가고, 다른 봉투들은 투명한 활송로를 미끄러져 내려가며, 또 하나는 휴지통으로 떨어진다."></a><br><sub><b>풍자 만화</b><br><a href="../../examples/public-consultation/README.md">공청회</a></sub></td>
    <td align="center"><a href="../../examples/the-dandelion-takes-off/showcase.jpg"><img src="../../assets/showcase-thumbs/the-dandelion-takes-off.jpg" width="176" alt="라벤더색 자락을 끌며 떠 있는 크림색 유령이 바람에 눕는 풀 위로 휘어진 초록 줄기를 붙잡고 있다. 민들레 씨앗 뭉치가 오른쪽 위로 떠오르며 옅은 씨앗 몇 개를 보랏빛 하늘에 흩뿌린다."></a><br><sub><b>치비 셀 셰이딩</b><br><a href="../../examples/the-dandelion-takes-off/README.md">민들레가 떠오르다</a></sub></td>
    <td align="center"><a href="../../examples/the-room-that-holds-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/the-room-that-holds-the-tide.jpg" width="176" alt="바닷가 민박집의 평범한 복도 끝 거울 안에 푸른 파도가 솟아오른다"></a><br><sub><b>초현실 일러스트레이션</b><br><a href="../../examples/the-room-that-holds-the-tide/README.md">밀물을 품은 방</a></sub></td>
    <td align="center"><a href="../../examples/a-place-in-the-sun/showcase.jpg"><img src="../../assets/showcase-thumbs/a-place-in-the-sun.jpg" width="176" alt="대사 없는 세 컷으로, 카페 직원이 다시 찾아온 손님을 위해 의자를 햇빛 드는 자리로 옮긴다"></a><br><sub><b>글 없는 연속 만화</b><br><a href="../../examples/a-place-in-the-sun/README.md">햇빛 속의 자리</a></sub></td>
  </tr>
</table>

### 공간 모델링과 조명

<table>
  <tr>
    <td align="center"><a href="../../examples/a-window-in-a-pitcher/showcase.jpg"><img src="../../assets/showcase-thumbs/a-window-in-a-pitcher.jpg" width="240" alt="물이 반쯤 담긴 투명한 물병이 파란 창살을 휘고 햇빛을 돌 표면에 모은다"></a><br><sub><b>투명 재질의 굴절 렌더링</b><br><a href="../../examples/a-window-in-a-pitcher/README.md">물병 속의 창</a></sub></td>
    <td align="center"><a href="../../examples/shelter-at-three-ten/showcase.jpg"><img src="../../assets/showcase-thumbs/shelter-at-three-ten.jpg" width="240" alt="비에 젖은 보도와 따뜻한 가로등 불빛 옆, 파란 상점 차양 아래로 몸을 피한 작은 바퀴 달린 로봇"></a><br><sub><b>부드러운 조명의 3D 일러스트레이션</b><br><a href="../../examples/shelter-at-three-ten/README.md">03:10의 피난처</a></sub></td>
    <td align="center"><a href="../../examples/the-after-hours-radio/showcase.jpg"><img src="../../assets/showcase-thumbs/the-after-hours-radio.jpg" width="240" alt="타공 금속 스피커 그릴과 널링 처리된 은색 튜닝 다이얼이 달린 짙은 에나멜 탁상 라디오"></a><br><sub><b>사실적 제품 정물</b><br><a href="../../examples/the-after-hours-radio/README.md">영업이 끝난 뒤의 라디오</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/the-jar-wont-budge/showcase.jpg"><img src="../../assets/showcase-thumbs/the-jar-wont-budge.jpg" width="240" alt="부엌 작업대 위의 빨간 잼 병을 두 앞발로 힘껏 붙잡은 점토 너구리 인형"></a><br><sub><b>클레이 스톱모션 룩</b><br><a href="../../examples/the-jar-wont-budge/README.md">꿈쩍 않는 잼 병</a></sub></td>
    <td align="center"><a href="../../examples/the-glaciers-blue-door/showcase.jpg"><img src="../../assets/showcase-thumbs/the-glaciers-blue-door.jpg" width="240" alt="커다란 자연 아치 아래, 융빙수 하천을 가로지르는 각진 푸른 빙하"></a><br><sub><b>로우폴리</b><br><a href="../../examples/the-glaciers-blue-door/README.md">빙하의 푸른 문</a></sub></td>
    <td align="center"><a href="../../examples/a-garden-on-three-levels/showcase.jpg"><img src="../../assets/showcase-thumbs/a-garden-on-three-levels.jpg" width="240" alt="중앙의 물탱크와 계단, 수로, 정원사들이 있는 3단 구조의 아이소메트릭 옥상 정원"></a><br><sub><b>아이소메트릭 일러스트레이션</b><br><a href="../../examples/a-garden-on-three-levels/README.md">세 층의 정원</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/last-stop-in-miniature/showcase.jpg"><img src="../../assets/showcase-thumbs/last-stop-in-miniature.jpg" width="240" alt="해 질 녘, 나무 테두리를 두른 모형 철도 받침 위에서 텅 빈 정류장 옆에 불을 밝힌 미니어처 전차"></a><br><sub><b>미니어처 모형 렌더링</b><br><a href="../../examples/last-stop-in-miniature/README.md">미니어처의 종착역</a></sub></td>
    <td align="center"><a href="../../examples/the-shape-of-a-note/showcase.jpg"><img src="../../assets/showcase-thumbs/the-shape-of-a-note.jpg" width="240" alt="구릿빛 곡면 판과 파란 측판, 강조된 브리지와 현으로 이루어진 와이어프레임 첼로"></a><br><sub><b>와이어프레임 렌더링</b><br><a href="../../examples/the-shape-of-a-note/README.md">음의 형태</a></sub></td>
    <td align="center"><a href="../../examples/the-waystation-above-the-cloudline/showcase.jpg"><img src="../../assets/showcase-thumbs/the-waystation-above-the-cloudline.jpg" width="240" alt="두 가닥의 삭도가 지는 해를 가로질러 골이 진 구리 지붕 쪽으로 뻗는다. 매달린 초록색 차량이 계단을 따라 불 밝힌 출입구로 올라가는 승강장을 마주하고, 트인 철제 가구대가 구름 속으로 내려간다."></a><br><sub><b>모듈형 게임 환경 렌더링</b><br><a href="../../examples/the-waystation-above-the-cloudline/README.md">구름 위의 중간역</a></sub></td>
  </tr>
</table>

### 과학 일러스트레이션과 시각적 설명

<table>
  <tr>
    <td align="center"><a href="../../examples/the-lamp-that-folds-flat/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lamp-that-folds-flat.jpg" width="176" alt="정렬된 정투상도와 치수가 기입된 세 가지 위치를 담은, 접이식 독서등 패널 두 개의 엔지니어링 도면"></a><br><sub><b>엔지니어링 도면</b><br><a href="../../examples/the-lamp-that-folds-flat/README.md">침상 도면집</a></sub></td>
    <td align="center"><a href="../../examples/inside-the-last-lifeboat/showcase.jpg"><img src="../../assets/showcase-thumbs/inside-the-last-lifeboat.jpg" width="176" alt="푸른 너울 위로 뱃머리를 치켜든 주황색 극지용 구명정. 단면을 잘라 승선 계단과 좌석, 조타석을 드러낸다"></a><br><sub><b>단면 투시도</b><br><a href="../../examples/inside-the-last-lifeboat/README.md">마지막 구명정의 안쪽</a></sub></td>
    <td align="center"><a href="../../examples/how-much-evidence-fits/showcase.jpg"><img src="../../assets/showcase-thumbs/how-much-evidence-fits.jpg" width="176" alt="키워드 검색과 리랭킹을 더한 경우를 구절 1, 2, 4, 8개 예산에서 비교한 곡선. 구절 4개일 때 적중 수는 240건 중 각각 144건과 192건이다. 짝지은 막대는 적중률이 사실 조회에서 80%에서 85%로, 패러프레이즈에서 55%에서 80%로, 비교 질문에서 45%에서 75%로 오르는 것을 보여준다. 고리형 그래프는 리랭킹 후 남은 48건의 실패를 이름 충돌 24건, 잘못된 판본 14건, 후보 집합 밖의 정답 구절 10건으로 나눈다."></a><br><sub><b>과학 결과 도표</b><br><a href="../../examples/how-much-evidence-fits/README.md">근거는 얼마나 담기는가?</a></sub></td>
    <td align="center"><a href="../../examples/the-cold-ledger/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cold-ledger.jpg" width="176" alt="'차가운 장부'라는 제목의 산호색 재무 그래픽. 온전한 배와 잘린 배 그림 아래에 여섯 행짜리 차트가 있다. 예산상 8만 파운드 손실이 현물 과일 판매 +9만 파운드, 계약 보관 +5만 5천 파운드, 전기료 −3만 파운드, 부패 감소 +2만 5천 파운드를 거쳐 실제 영업이익 6만 파운드가 된다. 크림색 막대는 0을 처음 넘어 1만 파운드에 이르는 지점을 표시한다. 겨울 분기, 예시 수치."></a><br><sub><b>재무·비즈니스 차트</b><br><a href="../../examples/the-cold-ledger/README.md">차가운 장부</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/a-watershed-in-morning-light/showcase.jpg"><img src="../../assets/showcase-thumbs/a-watershed-in-morning-light.jpg" width="176" alt="두 고산 빙하와 융빙수의 합류 지점, 하류의 협곡을 담은 음영 기복 지형도"></a><br><sub><b>음영기복도</b><br><a href="../../examples/a-watershed-in-morning-light/README.md">세랭 분수계</a></sub></td>
    <td align="center"><a href="../../examples/last-trains-through-the-bay/showcase.jpg"><img src="../../assets/showcase-thumbs/last-trains-through-the-bay.jpg" width="176" alt="네 개 노선과 양안을 잇는 복선 공용 구간이 있는, 가상의 만을 위한 심야 철도 노선도"></a><br><sub><b>노선도</b><br><a href="../../examples/last-trains-through-the-bay/README.md">래치워터 심야 철도</a></sub></td>
    <td align="center"><a href="../../examples/the-lens-comes-apart/showcase.jpg"><img src="../../assets/showcase-thumbs/the-lens-comes-apart.jpg" width="176" alt="흰 바탕 위의 항만 신호등 분해도. 빨간 손잡이가 달린 크랭크가 왼쪽 아래에서 청록색 몸체로 다가간다. 셔터 휠과 옅은 유리 렌즈, 나사 세 개가 점선 안내선을 따라 오른쪽으로 분리되어 있다."></a><br><sub><b>분해 조립도</b><br><a href="../../examples/the-lens-comes-apart/README.md">렌즈가 분해되다</a></sub></td>
    <td align="center"><a href="../../examples/the-cistern-knows-when/showcase.jpg"><img src="../../assets/showcase-thumbs/the-cistern-knows-when.jpg" width="176" alt="연두색 바탕 위의 물탱크 단면 두 개. 수위가 낮을 때는 구리 부구가 아래로 처지고, 지렛대 반대쪽 끝의 검은 패드가 유입구 위에 떠 있어 물이 호를 그리며 쏟아진다. 수위가 가득 차면 부구가 떠오르고 지렛대가 고정된 받침점을 중심으로 돌면서 패드가 유입구를 막는다."></a><br><sub><b>메커니즘·원리 다이어그램</b><br><a href="../../examples/the-cistern-knows-when/README.md">물탱크는 때를 안다</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/who-gets-the-night-back/showcase.jpg"><img src="../../assets/showcase-thumbs/who-gets-the-night-back.jpg" width="176" alt="짙은 보라색 바탕의 그림 통계 포스터. 기호 하나는 가로등 열 개를 나타낸다. 민트색 가로등은 줄무늬 빛을 아래로 내리비추고, 주황색 가로등은 빛을 위로 내보낸다. 동네마다 가로등 120개 가운데 노스힐은 100개, 이스트웍스는 60개, 로우키는 80개를 교체했다. 수치는 예시다."></a><br><sub><b>ISOTYPE 그림 통계</b><br><a href="../../examples/who-gets-the-night-back/README.md">누가 밤을 돌려받는가?</a></sub></td>
    <td align="center"><a href="../../examples/the-hour-the-city-cooled/showcase.jpg"><img src="../../assets/showcase-thumbs/the-hour-the-city-cooled.jpg" width="176" alt="가상의 두 도심 지점을 비교한 주석 달린 냉각 차트. 두 지점이 처음으로 30°C 아래를 기록한 시각의 세 시간 차이를 강조한다"></a><br><sub><b>내러티브 데이터 그래픽</b><br><a href="../../examples/the-hour-the-city-cooled/README.md">도시가 식은 시각</a></sub></td>
    <td align="center"><a href="../../examples/a-boat-from-one-sheet/showcase.jpg"><img src="../../assets/showcase-thumbs/a-boat-from-one-sheet.jpg" width="176" alt="어두운 바탕 위에 짝지은 모서리 표시와 완성된 선체를 함께 보여주는, 종이배 접기 단계별 설명"></a><br><sub><b>단계별 설명도</b><br><a href="../../examples/a-boat-from-one-sheet/README.md">종이배</a></sub></td>
    <td align="center"><a href="../../examples/river-watch/showcase.jpg"><img src="../../assets/showcase-thumbs/river-watch.jpg" width="176" alt="상류와 하류의 수위, 경보 구간, 시간별 관측값을 비교하는 '하천 감시' 대시보드"></a><br><sub><b>데이터 대시보드 디자인</b><br><a href="../../examples/river-watch/README.md">하천 감시</a></sub></td>
  </tr>
</table>

### 픽셀 제약과 프로시저럴 그래픽

<table>
  <tr>
    <td align="center" colspan="2"><a href="../../examples/the-last-tram-beneath-the-snow/showcase.jpg"><img src="../../assets/showcase-thumbs/the-last-tram-beneath-the-snow.jpg" width="368" alt="눈 쌓인 픽셀 아트 조차장에 선, 호박색 창과 접힌 크레인을 갖춘 녹슨 붉은색 보수 전차"></a><br><sub><b>픽셀 아트</b><br><a href="../../examples/the-last-tram-beneath-the-snow/README.md">첫 교대 전</a></sub></td>
    <td align="center" colspan="2"><a href="../../examples/a-light-beyond-the-breakers/showcase.jpg"><img src="../../assets/showcase-thumbs/a-light-beyond-the-breakers.jpg" width="368" alt="부서지는 파도가 부채꼴 불빛을 가로막는, 두 가지 색으로 디더링한 등대와 바다"></a><br><sub><b>1비트 디더링</b><br><a href="../../examples/a-light-beyond-the-breakers/README.md">파도 너머의 불빛</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/signal-through-the-rain/showcase.jpg"><img src="../../assets/showcase-thumbs/signal-through-the-rain.jpg" width="176" alt="비스듬히 내리는 비를 뚫고 밤 스카이라인 위로 솟은 송신탑을 그린 고정폭 ASCII 아트"></a><br><sub><b>ASCII 아트</b><br><a href="../../examples/signal-through-the-rain/README.md">빗속의 신호</a></sub></td>
    <td align="center"><a href="../../examples/the-flock-opens-around-the-tower/showcase.jpg"><img src="../../assets/showcase-thumbs/the-flock-opens-around-the-tower.jpg" width="176" alt="해 질 녘 시계탑을 양쪽으로 비껴간 두 갈래 새 떼가 분홍빛 하늘에서 다시 합쳐진다"></a><br><sub><b>파티클 시스템과 군집 그래픽</b><br><a href="../../examples/the-flock-opens-around-the-tower/README.md">새떼가 탑을 비껴가다</a></sub></td>
    <td align="center"><a href="../../examples/where-the-currents-almost-meet/showcase.jpg"><img src="../../assets/showcase-thumbs/where-the-currents-almost-meet.jpg" width="176" alt="가느다란 구리색과 청록색 플로 필드 선들이 가운데의 좁고 어두운 여백을 휘감고 지나간다"></a><br><sub><b>제너러티브 플로 필드 아트</b><br><a href="../../examples/where-the-currents-almost-meet/README.md">잔잔한 물목</a></sub></td>
    <td align="center"><a href="../../examples/the-coast-at-every-scale/showcase.jpg"><img src="../../assets/showcase-thumbs/the-coast-at-every-scale.jpg" width="176" alt="넓은 곶과 갈고리 모양의 작은 사취, 갇힌 조수 웅덩이, 잔잔하고 어두운 바다가 있는 프랙털 황토색 해안"></a><br><sub><b>프랙털 그래픽</b><br><a href="../../examples/the-coast-at-every-scale/README.md">되돌아오는 해안</a></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="../../examples/every-landing-is-higher/showcase.jpg"><img src="../../assets/showcase-thumbs/every-landing-is-higher.jpg" width="176" alt="네 번을 올라가도 같은 호박색 열람실로 되돌아오는 불가능한 도서관 계단"></a><br><sub><b>불가능한 기하학</b><br><a href="../../examples/every-landing-is-higher/README.md">폐관 이후</a></sub></td>
    <td align="center"><a href="../../examples/on-either-side-of-the-tide/showcase.jpg"><img src="../../assets/showcase-thumbs/on-either-side-of-the-tide.jpg" width="176" alt="모래와 물이 사선으로 바뀌는 경계를 가로지르며 맞물리는 물새와 물고기의 테셀레이션"></a><br><sub><b>프로시저럴 테셀레이션</b><br><a href="../../examples/on-either-side-of-the-tide/README.md">조수선</a></sub></td>
    <td align="center"><a href="../../examples/after-the-salt-lake-withdrew/showcase.jpg"><img src="../../assets/showcase-thumbs/after-the-salt-lake-withdrew.jpg" width="176" alt="성긴 광물 섬들과 빽빽한 청록색 습윤 가장자리를 지닌, 물러나는 염호를 담은 오리지널 반응–확산 이미지"></a><br><sub><b>반응–확산 패턴</b><br><a href="../../examples/after-the-salt-lake-withdrew/README.md">마지막 젖은 가장자리</a></sub></td>
    <td align="center"><a href="../../examples/the-bridge-under-moonlight/showcase.jpg"><img src="../../assets/showcase-thumbs/the-bridge-under-moonlight.jpg" width="176" alt="달빛 아래 석조 다리를 핀과 핀 사이 옅은 실로 엮은 스트링 아트. 성글게 비친 실들이 거의 원에 가까운 어둠을 감싼다"></a><br><sub><b>스트링 아트</b><br><a href="../../examples/the-bridge-under-moonlight/README.md">달빛 아래의 다리</a></sub></td>
  </tr>
</table>

## 스타일

**10개 계열에 걸친 101장의 스타일 카드와 기법 가이드.** 각 스타일은 어떤 시각적 특징을 세워야 하는지, 그것을 어떻게 그리는지, 렌더링된 이미지에서 무엇을 확인해야 하는지 설명한다. 스타일 카드는 서로 조합할 수 있다.

<details>
<summary>필치, 선, 결 (10)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [흑연 스케치](../../styles/graphite/STYLE.md) | 부드러운 흑연 톤과 섬세한 해칭이 형태의 완만한 변화를 그려낸다. |
| 2 | [목탄화](../../styles/charcoal/STYLE.md) | 가루 같은 검은색이 넓은 그림자 덩어리를 이루고, 목탄을 걷어내 밝은 획을 만든다. |
| 3 | [색연필](../../styles/colored-pencil/STYLE.md) | 겹쳐 올린 색 획이 형태를 따라가며 종이의 결을 드러낸다. |
| 4 | [펜 드로잉](../../styles/pen-drawing/STYLE.md) | 굵기가 변하는 선이 윤곽을 잡고, 방향성 있는 해칭이 표면에 부피를 준다. |
| 5 | [마커](../../styles/marker/STYLE.md) | 넓은 치즐 팁 띠가 면을 그리고, 획이 겹친 부분은 더 짙어진다. |
| 6 | [점묘법](../../styles/stippling/STYLE.md) | 낱낱의 점 간격을 달리해 그림자와 하이라이트를 만든다. |
| 7 | [크레용](../../styles/crayon/STYLE.md) | 왁스질 획이 종이의 도드라진 결에 걸리고, 힘을 준 곳일수록 색이 짙어진다. |
| 8 | [초크 드로잉](../../styles/chalk-drawing/STYLE.md) | 색지가 중간 톤을 맡고, 흰 초크가 빛 받는 면을 집어낸다. |
| 9 | [실버포인트](../../styles/silverpoint/STYLE.md) | 밑칠한 바탕 위의 가느다란 은선이 섬세한 톤 변화를 쌓는다. |
| 10 | [연속선 드로잉](../../styles/continuous-line/STYLE.md) | 끊기지 않는 하나의 선이 동세를 그리고, 되돌아 감기며 겹침을 보여준다. |

</details>

<details>
<summary>안료, 겹칠, 입체 표현 (10)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [수채화](../../styles/watercolor/STYLE.md) | 투명한 담채와 종이의 흰 하이라이트, 또렷한 가장자리와 번진 가장자리의 혼재. |
| 2 | [과슈](../../styles/gouache/STYLE.md) | 불투명한 무광 색이 빛과 그림자를 묶고, 어두운 부분 위에 옅은 강조색을 올린다. |
| 3 | [아크릴화](../../styles/acrylic/STYLE.md) | 빨리 마르는 층이 투명한 글레이즈와 또렷한 불투명 수정을 모두 가능하게 한다. |
| 4 | [유화 / 임파스토](../../styles/oil-impasto/STYLE.md) | 물감을 듬뿍 머금은 획이 형태를 따르고, 솟아오른 물감 마루가 빛을 받는다. |
| 5 | [오일 파스텔](../../styles/oil-pastel/STYLE.md) | 기름진 두꺼운 색들이 서로 끌려 섞이고, 표면을 긁어 날카로운 자국을 낸다. |
| 6 | [소프트 파스텔](../../styles/soft-pastel/STYLE.md) | 가루 같은 따뜻한 획과 차가운 획이 나란히 놓이고, 형태가 꺾이는 곳에서 섞인다. |
| 7 | [펜과 담채](../../styles/pen-wash/STYLE.md) | 잉크 선이 구조를 잡고, 반투명한 담채가 그 위로 빛과 그림자를 실어 나른다. |
| 8 | [에그 템페라](../../styles/egg-tempera/STYLE.md) | 빨리 마르는 가는 획을 밝은 바탕 위에 겹쳐 미묘한 형태를 쌓는다. |
| 9 | [프레스코](../../styles/fresco/STYLE.md) | 큰 형태가 벽 규모에서 읽히고, 칠한 회반죽 구획들이 윤곽선을 따라 맞물린다. |
| 10 | [에어브러시 일러스트레이션](../../styles/airbrush/STYLE.md) | 흩뿌린 스프레이가 매끄러운 그러데이션을 만들고, 마스크가 지정한 가장자리를 또렷하게 지킨다. |

</details>

<details>
<summary>분판, 판, 압인 (9)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [하프톤 인쇄](../../styles/halftone/STYLE.md) | 점들이 일정한 격자에 놓이고 크기를 달리해 빛과 그림자를 만든다. |
| 2 | [에칭](../../styles/etching/STYLE.md) | 부식된 홈에서 찍혀 나온 가는 선들이 교차하고 두꺼워지며 그림자를 이룬다. |
| 3 | [시아노타이프](../../styles/cyanotype/STYLE.md) | 프러시안블루 바탕 위에 옅은 실루엣이 놓이고, 사물이 종이에서 떠 있던 자리는 가장자리가 부드럽다. |
| 4 | [목판화](../../styles/woodcut/STYLE.md) | 파낸 흰 골이 검은 잉크 덩어리를 가르며 형태를 따라간다. |
| 5 | [리소](../../styles/riso/STYLE.md) | 별색 잉크들이 겹쳐 또 다른 색을 만들고 인쇄의 질감을 남긴다. |
| 6 | [스크린 인쇄](../../styles/screenprint/STYLE.md) | 평평한 별색들이 스텐실로 정해진 깔끔한 경계에서 만난다. |
| 7 | [석판화](../../styles/lithography/STYLE.md) | 거친 크레용 자국과 유동적인 터시 담채가 같은 인쇄면을 함께 쓴다. |
| 8 | [동판 메조틴트](../../styles/mezzotint/STYLE.md) | 벨벳 같은 검은 바탕이 동판을 긁고 문지른 자리에서 매끄러운 빛으로 바뀐다. |
| 9 | [모노타이프](../../styles/monotype/STYLE.md) | 닦아내고 밀어낸 잉크가 단 한 번의 압인에 넓고 방향성 있는 자국을 남긴다. |

</details>

<details>
<summary>접기, 조립, 공예 표면 (10)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [페이퍼 커팅](../../styles/papercut/STYLE.md) | 오려낸 부분과 남겨 둔 종이 다리가 서로 맞물린 하나의 실루엣을 이룬다. |
| 2 | [종이 콜라주](../../styles/paper-collage/STYLE.md) | 겹쳐진 종이 조각들이 자른 면과 찢은 면, 겹친 면의 대비를 드러낸다. |
| 3 | [종이 조형](../../styles/paper-sculpture/STYLE.md) | 접힌 자국과 드러난 종이 단면, 드리운 그림자가 겹쳐진 종이의 깊이를 보여준다. |
| 4 | [자수](../../styles/embroidery/STYLE.md) | 땀의 줄이 형태를 따라가고, 겹쳐진 실이 표면 위로 솟는다. |
| 5 | [모자이크](../../styles/mosaic/STYLE.md) | 테세라의 줄이 형태를 따라 꺾이고, 그 사이로 줄눈이 드러난다. |
| 6 | [스테인드글라스](../../styles/stained-glass/STYLE.md) | 납 테가 반투명한 색유리 조각들 사이의 윤곽을 따라간다. |
| 7 | [씨실 중심 태피스트리](../../styles/brocade-tapestry/STYLE.md) | 보조 실이 브로케이드 문양을 반복하고, 따로 넣은 씨실이 태피스트리의 색면을 이룬다. |
| 8 | [유약 도자 부조](../../styles/ceramic-glaze-relief/STYLE.md) | 유약이 파인 홈에 고이고 솟은 가장자리에서 빛을 받는다. |
| 9 | [목재 마케트리](../../styles/wood-marquetry/STYLE.md) | 같은 높이로 맞붙인 베니어 조각들이 결의 방향과 색조 대비로 면을 그린다. |
| 10 | [나전칠기](../../styles/mother-of-pearl-lacquer/STYLE.md) | 영롱한 자개가 광택 나는 옻칠 위에서 빛나며 작은 형태와 윤곽을 집어낸다. |

</details>

<details>
<summary>지역별 시각 전통 (10)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [중국 수묵화](../../styles/chinese-ink/STYLE.md) | 먹의 농담과 윤필·갈필, 남겨 둔 여백이 깊이를 만든다. |
| 2 | [공필 중채화](../../styles/gongbi/STYLE.md) | 가는 윤곽선이 형태와 겹침을 정하고, 여러 번 올린 담채로 짙은 색을 쌓는다. |
| 3 | [둔황 벽화](../../styles/dunhuang-mural/STYLE.md) | 벽 규모의 구성과 광물 안료가 시대를 드러내고, 낡은 표면에는 마모와 드러난 회벽이 보인다. |
| 4 | [페트리키우카 장식화](../../styles/petrykivka/STYLE.md) | 붓 압력으로 모양을 낸 획들이 가지를 뻗은 꽃과 잎, 열매 다발을 이룬다. |
| 5 | [한국 민화](../../styles/korean-minhwa/STYLE.md) | 뚜렷한 윤곽선과 상징적인 모티프, 문양적인 배치가 민화 소재에 특유의 리듬을 준다. |
| 6 | [페르시아 세밀화](../../styles/persian-miniature/STYLE.md) | 기울어진 안뜰과 층층이 쌓인 건축, 가는 윤곽선이 이야기의 여러 장면을 한 화면에 보여준다. |
| 7 | [인도 곤드 회화](../../styles/gond-painting/STYLE.md) | 점과 선의 줄이 생명체의 형태를 채우며 시선을 몸을 따라 이끈다. |
| 8 | [멕시코 아마테 수피지 회화](../../styles/amate-painting/STYLE.md) | 강한 윤곽의 인물과 붓으로 올린 색, 드러난 수피지가 게레로의 풍경과 이야기를 빚는다. |
| 9 | [서양 중세 필사본 채식](../../styles/medieval-manuscript-illumination/STYLE.md) | 괘선 위의 본문과 장식 이니셜, 금박, 삽화를 넣은 여백이 필사본 한 면을 나눠 쓴다. |
| 10 | [티베트 탕카](../../styles/tibetan-thangka/STYLE.md) | 천 위에 그린 성스러운 존상이 정해진 비례와 지물, 배치를 따른다. |

</details>

<details>
<summary>그래픽 구성과 레이아웃 (10)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [브루탈리즘 포스터](../../styles/brutalist-poster/STYLE.md) | 과장되게 큰 글자와 드러난 그리드, 거칠게 잘라낸 구성이 포스터에 직설적인 시각 위계를 준다. |
| 2 | [아르 데코](../../styles/art-deco/STYLE.md) | 계단식·방사형 패턴이 실루엣과 테두리, 글자에 걸쳐 되울린다. |
| 3 | [바우하우스](../../styles/bauhaus/STYLE.md) | 활자와 기하 도형, 사진이 크기와 위치의 변화를 통해 레이아웃을 나눠 쓴다. |
| 4 | [스위스 타이포그래피](../../styles/swiss-typography/STYLE.md) | 비대칭 레이아웃이 공통 단과 베이스라인으로 정보를 정렬한다. |
| 5 | [데 스테일](../../styles/de-stijl/STYLE.md) | 수평선과 수직선이 크기가 다른 색면 사각형과 빈 공간을 둘러싼다. |
| 6 | [멤피스 디자인](../../styles/memphis-design/STYLE.md) | 중심에서 벗어난 형태와 대비되는 색, 장난스러운 패턴이 레이아웃에 경쾌한 리듬을 준다. |
| 7 | [아르 누보](../../styles/art-nouveau/STYLE.md) | 유기적인 곡선이 주제에서 테두리와 글자로까지 이어진다. |
| 8 | [타이포그래피 포스터](../../styles/typographic-poster/STYLE.md) | 글자꼴과 줄바꿈, 자간이 글 자체를 주된 이미지로 만든다. |
| 9 | [미니멀리즘 그래픽 디자인](../../styles/minimalist-graphic-design/STYLE.md) | 단 하나의 시각적 대비와 넉넉한 여백이 하나의 메시지에 주의를 모은다. |
| 10 | [옵 아트](../../styles/op-art/STYLE.md) | 반복되는 격자에 국소적인 변화를 주어 평면이 부풀거나 들어가거나 움직이는 듯 보이게 한다. |

</details>

<details>
<summary>캐릭터 연기와 서사 일러스트레이션 (11)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [만화 잉킹](../../styles/comic-inking/STYLE.md) | 점점 가늘어지는 잉크 선과 꽉 찬 검정, 의도적인 흰 여백이 무게와 움직임을 보여준다. |
| 2 | [내러티브 실루엣 일러스트레이션](../../styles/silhouette-narrative/STYLE.md) | 뚜렷한 외곽선과 접점, 팔다리 사이의 빈 공간이 동작을 읽히게 한다. |
| 3 | [플랫 벡터 일러스트레이션](../../styles/flat-vector-illustration/STYLE.md) | 겹쳐진 평면 색 도형과 분명한 여백이 동세와 깊이를 그려낸다. |
| 4 | [필름 누아르 만화](../../styles/noir-comics/STYLE.md) | 짙은 단색 그림자와 선택적인 빛이 꼭 필요한 만큼만 드러내 긴장을 쌓는다. |
| 5 | [리뉴 클레르 만화](../../styles/ligne-claire/STYLE.md) | 균일한 윤곽선과 평면적인 색이 인물과 소품, 배경을 똑같이 또렷하게 유지한다. |
| 6 | [기하학적 그림책 일러스트레이션](../../styles/geometric-picture-book/STYLE.md) | 반복되는 소수의 형태군이 포즈와 지면이 바뀌어도 캐릭터를 알아보게 한다. |
| 7 | [에디토리얼 메타포 일러스트레이션](../../styles/editorial-metaphor/STYLE.md) | 익숙한 사물들 사이의 뜻밖의 상호작용이 추상적인 주장을 눈에 보이게 한다. |
| 8 | [풍자 만화](../../styles/caricature/STYLE.md) | 특징이나 표정, 자세를 골라 과장해 인물과 풍자를 분명하게 읽히게 한다. |
| 9 | [치비 셀 셰이딩](../../styles/cel-shading/STYLE.md) | 큰 머리와 작은 몸, 또렷한 그림자 덩어리가 캐릭터에 치비다운 인상을 준다. |
| 10 | [초현실 일러스트레이션](../../styles/surreal-illustration/STYLE.md) | 크기나 정체, 공간의 불가능한 변화를 일관된 원근과 조명이 붙들어 준다. |
| 11 | [글 없는 연속 만화](../../styles/wordless-sequential-art/STYLE.md) | 반복되는 소품과 시선 방향이 칸에서 칸으로 이야기를 시각적으로 이어 준다. |

</details>

<details>
<summary>공간 모델링과 조명 (9)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [투명 재질의 굴절 렌더링](../../styles/transparent-refraction/STYLE.md) | 어긋난 배경 디테일과 색조 변화가 투명한 사물의 형태와 두께를 드러낸다. |
| 2 | [부드러운 조명의 3D 일러스트레이션](../../styles/soft-3d/STYLE.md) | 넓은 광원과 부드러운 접지 그림자가 입체가 맞닿는 방식을 보여준다. |
| 3 | [사실적 제품 정물](../../styles/product-still-life/STYLE.md) | 통제된 스튜디오 반사가 제품의 마감과 모서리, 외곽선을 규정한다. |
| 4 | [클레이 스톱모션 룩](../../styles/claymation/STYLE.md) | 손으로 빚은 표면과 드러난 이음매, 눌린 접촉면이 점토 인형임을 느끼게 한다. |
| 5 | [로우폴리](../../styles/low-poly/STYLE.md) | 적은 수의 면이 실루엣을 정하고, 빛이 각 면을 구분한다. |
| 6 | [아이소메트릭 일러스트레이션](../../styles/isometric/STYLE.md) | 세 축을 같은 비율로 단축해 평행한 모서리와 모든 깊이에서 일정한 축척을 유지한다. |
| 7 | [미니어처 모형 렌더링](../../styles/miniature-diorama/STYLE.md) | 실제 받침과 축소 소품, 선택적 초점이 장면을 미니어처로 읽히게 한다. |
| 8 | [와이어프레임 렌더링](../../styles/wireframe-rendering/STYLE.md) | 드러난 메시 선이 표면의 곡률과 단면의 변화를 따라간다. |
| 9 | [모듈형 게임 환경 렌더링](../../styles/modular-game-environment/STYLE.md) | 재사용 가능한 3D 조각들이 돌아다닐 수 있는 공간을 이루고, 랜드마크와 조명, 높이 변화가 동선을 안내한다. |

</details>

<details>
<summary>과학 일러스트레이션과 시각적 설명 (12)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [엔지니어링 도면](../../styles/blueprint/STYLE.md) | 정렬된 정투상도와 치수선이 같은 대상을 여러 방향에서 규정한다. |
| 2 | [단면 투시도](../../styles/cutaway-diagram/STYLE.md) | 선택한 단면이 조립된 사물 내부의 통로와 접촉부를 드러낸다. |
| 3 | [과학 결과 도표](../../styles/scientific-results-figures/STYLE.md) | 관측값과 효과 추정치, 불확실성을 비교 가능한 척도에 함께 놓고 분석 단위를 분명히 밝힌다. |
| 4 | [재무·비즈니스 차트](../../styles/financial-business-charts/STYLE.md) | 일관된 지표와 기준선이 실적과 예산, 전망, 변동 요인을 비교할 수 있게 한다. |
| 5 | [음영기복도](../../styles/shaded-relief-map/STYLE.md) | 표고면에 빛을 주어 능선과 계곡, 분수계를 읽히게 한다. |
| 6 | [노선도](../../styles/transit-map/STYLE.md) | 단순화한 노선과 뚜렷한 환승 표시가 역 사이의 운행 경로를 따라가기 쉽게 한다. |
| 7 | [분해 조립도](../../styles/exploded-assembly/STYLE.md) | 부품을 조립 축을 따라 벌려 놓아 위치와 결합 관계가 분명하게 드러난다. |
| 8 | [메커니즘·원리 다이어그램](../../styles/mechanism-principle-diagrams/STYLE.md) | 화살표와 접점, 신호 경로가 입력이 어떻게 반응을 만들어 내는지 보여준다. |
| 9 | [ISOTYPE 그림 통계](../../styles/isotype/STYLE.md) | 반복되는 픽토그램이 단위 범례에 정의된 같은 수량을 각각 나타낸다. |
| 10 | [내러티브 데이터 그래픽](../../styles/data-story/STYLE.md) | 주석을 단 비교를 차례로 배치해 독자를 데이터에서 결론까지 이끈다. |
| 11 | [단계별 설명도](../../styles/step-by-step-diagram/STYLE.md) | 이어지는 그림들이 무엇을 해야 하는지와 각 단계를 마쳤을 때의 모습을 보여준다. |
| 12 | [데이터 대시보드 디자인](../../styles/data-dashboard/STYLE.md) | 현재 값과 기준선, 추세를 한눈에 훑고 비교할 수 있도록 배치한다. |

</details>

<details>
<summary>픽셀 제약과 프로시저럴 그래픽 (10)</summary>

| # | 스타일 카드 | 스타일 특징 |
| ---: | --- | --- |
| 1 | [픽셀 아트](../../styles/pixel-art/STYLE.md) | 고정된 픽셀 격자 위에 의도적으로 모은 색 덩어리가 실루엣과 디테일을 쌓는다. |
| 2 | [1비트 디더링](../../styles/one-bit-dither/STYLE.md) | 두 가지 픽셀 값이 밀도의 규칙적인 변화를 통해 중간 톤을 만든다. |
| 3 | [ASCII 아트](../../styles/ascii-art/STYLE.md) | 고정폭 문자들이 각자의 모양과 잉크 밀도로 명암과 방향을 만든다. |
| 4 | [파티클 시스템과 군집 그래픽](../../styles/particle-flocking/STYLE.md) | 수많은 작은 입자가 정렬하고 모이고 갈라지며 더 큰 움직이는 형태를 이룬다. |
| 5 | [제너러티브 플로 필드 아트](../../styles/flow-field/STYLE.md) | 곡선들이 방향장을 따라가며 일관된 흐름과 소용돌이, 빈틈을 만든다. |
| 6 | [프랙털 그래픽](../../styles/fractal-art/STYLE.md) | 같은 규칙으로 생성된 형태가 서로 다른 축척에서 되풀이된다. |
| 7 | [불가능한 기하학](../../styles/impossible-geometry/STYLE.md) | 부분적으로는 그럴듯한 연결이 전체로는 존재할 수 없는 구조를 만든다. |
| 8 | [프로시저럴 테셀레이션](../../styles/voronoi/STYLE.md) | 맞물리는 윤곽선이나 치환 타일, 보로노이 셀이 빈틈없이 평면을 덮는다. |
| 9 | [반응–확산 패턴](../../styles/reaction-diffusion/STYLE.md) | 결합된 확산 과정이 반점과 가지를 친 띠, 미로 같은 패턴을 만들어 낸다. |
| 10 | [스트링 아트](../../styles/string-art/STYLE.md) | 핀 사이를 잇는 직선 실들이 겹치며 곡선의 포락선과 음영 면을 만든다. |

</details>

[스타일 카드 전체 보기](../../references/style-library.md)

## 도구와 기법

**61가지 도구와 기법.** 에이전트는 작품과 필요한 파일에 맞춰 도구를 조합할 수 있다.

<details>
<summary>장면 구성, 카메라, 조명 (8)</summary>

| 도구 | 기능 |
| --- | --- |
| [Three.js](../../catalog/references/threejs.md) | JavaScript로 브라우저 기반 3D 장면을 만들고 카메라 앵글을 비교한다. |
| [Babylon.js](../../catalog/references/babylonjs.md) | 물리 기반 재질로 인터랙티브 3D 장면을 만들고 지원되는 에셋을 GLB로 내보낸다. |
| [Blender Python](../../catalog/references/blender.md) | 오프라인 렌더링을 위해 지오메트리와 카메라, 재질, 조명을 스크립트로 작성한다. |
| [Mitsuba](../../catalog/references/mitsuba.md) | 유리와 산란 매질을 통과하는 빛의 전달을 렌더링한다. |
| [POV-Ray](../../catalog/references/pov-ray.md) | 해석적 지오메트리와 불리언 솔리드로 정의한 장면을 레이트레이싱한다. |
| [OpenSCAD](../../catalog/references/openscad.md) | 치수가 정의된 솔리드를 코드로 만들고 단면이나 투상용 지오메트리를 내보낸다. |
| [FreeCAD](../../catalog/references/freecad.md) | 치수를 기입한 스케치로 파라메트릭 부품과 어셈블리를 만든다. |
| [Zdog](../../catalog/references/zdog.md) | 두꺼운 패스와 회전 그룹으로 둥근 유사 3D 형태를 만든다. |

</details>

<details>
<summary>필치, 텍스처, 프로시저럴 그래픽 (15)</summary>

| 도구 | 기능 |
| --- | --- |
| [p5.js](../../catalog/references/p5js.md) | JavaScript 스케치로 패턴과 애니메이션을 생성한다. |
| [p5.brush](../../catalog/references/p5-brush.md) | WebGL2 브러시로 수채 담채와 해칭, 연필 같은 획을 그린다. |
| [Rough.js](../../catalog/references/roughjs.md) | 도형에 손그림 같은 윤곽선과 해칭을 입힌다. |
| [Canvas 2D](../../catalog/references/canvas2d.md) | 브라우저 캔버스에 직접 획과 픽셀 아트를 그린다. |
| [canvas-sketch](../../catalog/references/canvas-sketch.md) | JavaScript 스케치의 출력 크기와 난수 시드, 프레임 타이밍을 제어한다. |
| [Pillow](../../catalog/references/pillow.md) | Python으로 픽셀 덩어리를 그리고 마스크를 칠해 래스터 작품을 만든다. |
| [NumPy](../../catalog/references/numpy.md) | 종이 결과 안료 분포, 마스크를 배열로 계산한다. |
| [Processing](../../catalog/references/processing.md) | Java 모드에서 정지 이미지나 프레임 시퀀스를 생성한다. |
| [openFrameworks](../../catalog/references/openframeworks.md) | C++로 폴리라인과 메시, GPU 그래픽을 그린다. |
| [Cinder](../../catalog/references/cinder.md) | 재사용 가능한 OpenGL 지오메트리와 셰이더로 C++ 그래픽을 만든다. |
| [nannou](../../catalog/references/nannou.md) | Rust에서 시뮬레이션 상태를 지오메트리로 바꾸고 프레임을 캡처한다. |
| [GLSL/WebGL](../../catalog/references/glsl-webgl.md) | 버텍스 셰이더와 프래그먼트 셰이더로 텍스처와 거리장, 재질을 생성한다. |
| [WGSL/WebGPU](../../catalog/references/wgsl-webgpu.md) | GPU 필드 연산을 실행하고 여러 패스로 그래픽을 생성한다. |
| [regl](../../catalog/references/regl.md) | 재사용 가능한 JavaScript 드로 명령으로 WebGL 그리기와 텍스처 갱신을 반복한다. |
| [SkSL](../../catalog/references/sksl.md) | Skia 안에서 커스텀 재질과 픽셀 효과를 추가한다. |

</details>

<details>
<summary>패스, 레이어, 편집 가능한 작품 (14)</summary>

| 도구 | 기능 |
| --- | --- |
| [SVG](../../catalog/references/svg.md) | 벡터 패스와 그룹, 라이브 텍스트를 편집 가능한 상태로 유지한다. |
| [SVG.js](../../catalog/references/svgjs.md) | JavaScript로 개별 SVG 요소를 만들고 조정한다. |
| [svgwrite](../../catalog/references/svgwrite.md) | Python 데이터로 SVG 패스와 재사용 가능한 심벌, 텍스트를 생성한다. |
| [drawsvg](../../catalog/references/drawsvg.md) | Python으로 벡터 곡선과 클리핑 영역, 재사용 가능한 정의를 만든다. |
| [Paper.js](../../catalog/references/paperjs.md) | 베지에 핸들을 편집하고 불리언 패스 연산으로 도형을 결합한다. |
| [Fabric.js](../../catalog/references/fabricjs.md) | 드래그할 수 있는 캔버스 오브젝트를 만들고 편집 가능한 장면을 JSON으로 저장한다. |
| [Konva](../../catalog/references/konva.md) | 도형을 캔버스 레이어로 정리하고 선택·크기 조절 핸들을 추가한다. |
| [Two.js](../../catalog/references/twojs.md) | SVG, Canvas, WebGL을 아우르는 하나의 장면 트리에서 2D 도형과 그룹을 관리한다. |
| [PixiJS](../../catalog/references/pixijs.md) | 2D 스프라이트를 컨테이너로 정리하고 아틀라스의 텍스처를 재사용한다. |
| [Luxor.jl](../../catalog/references/luxor.md) | Julia로 정밀한 2D 패스와 변환을 구성한다. |
| [Illustrator](../../catalog/references/illustrator.md) | 네이티브 AI 파일에서 편집 가능한 패스와 텍스트 프레임, 아트보드를 만든다. |
| [Inkscape](../../catalog/references/inkscape.md) | SVG 곡선과 개별 오브젝트, 텍스트를 다듬는다. |
| [Aseprite](../../catalog/references/aseprite.md) | 고정 팔레트와 레이어, 개별 애니메이션 프레임으로 스프라이트 아트를 편집한다. |
| [Krita](../../catalog/references/krita.md) | 디지털 페인팅을 레이어 구조의 래스터 문서로 편집 가능하게 유지한다. |

</details>

<details>
<summary>타이포그래피, 차트, 다이어그램 (19)</summary>

| 도구 | 기능 |
| --- | --- |
| [HTML/CSS](../../catalog/references/html-css.md) | 라이브 텍스트와 레이어로 구성된 이미지 에셋으로 포스터와 지면을 조판한다. |
| [Typst](../../catalog/references/typst.md) | 여러 쪽에 걸쳐 수식과 그림, 캡션을 조판한다. |
| [TikZ/PGF](../../catalog/references/tikz.md) | TeX 문서 안에서 좌표에 고정된 벡터 다이어그램을 그린다. |
| [Asymptote](../../catalog/references/asymptote.md) | 정확한 좌표를 바탕으로 수학 곡선과 기하 도형, 수식 레이블을 그린다. |
| [Matplotlib](../../catalog/references/matplotlib.md) | Python으로 축과 주석을 정밀하게 제어한 정적 과학 그림을 만든다. |
| [Seaborn](../../catalog/references/seaborn.md) | 통계 플롯과 패싯으로 분포를 보여주고 집단을 비교한다. |
| [R](../../catalog/references/r.md) | 기본 R 그래픽으로 통계를 계산하고 그림을 그린다. |
| [ggplot2](../../catalog/references/ggplot2.md) | 레이어 마크와 스케일, 패싯으로 R 차트를 구성한다. |
| [Gnuplot](../../catalog/references/gnuplot.md) | 스크립트로 지정한 축과 범위로 함수와 측정값을 플롯한다. |
| [D3](../../catalog/references/d3.md) | 데이터를 마크에 바인딩해 브라우저용 커스텀 그래픽과 주석을 만든다. |
| [ECharts](../../catalog/references/echarts.md) | 범례와 타임라인이 연동되는 브라우저 차트와 대시보드를 만든다. |
| [Plotly](../../catalog/references/plotly.md) | 확대와 호버 값 표시, 다중 패널을 갖춘 인터랙티브 플롯을 만든다. |
| [Bokeh](../../catalog/references/bokeh.md) | 같은 데이터 소스를 쓰는 브라우저 차트들 사이에서 선택을 연동한다. |
| [Observable Plot](../../catalog/references/observable-plot.md) | 마크와 패싯, 주석 레이어로 설명형 차트를 구성한다. |
| [Vega](../../catalog/references/vega.md) | 차트의 데이터 흐름과 마크, 스케일, 인터랙션을 명세한다. |
| [Vega-Lite](../../catalog/references/vega-lite.md) | 간결한 명세로 차트 레이어와 비교, 패싯을 기술한다. |
| [Mermaid](../../catalog/references/mermaid.md) | 흐름과 시퀀스, 상태 전이를 텍스트로 기술한다. |
| [Graphviz](../../catalog/references/graphviz.md) | 노드와 엣지, 제약 조건으로 그래프를 자동 배치한다. |
| [D2](../../catalog/references/d2.md) | 이름이 붙은 컨테이너와 연결로 아키텍처 다이어그램을 기술한다. |

</details>

<details>
<summary>합성, 래스터화, 내보내기 (5)</summary>

| 도구 | 기능 |
| --- | --- |
| [resvg](../../catalog/references/resvg.md) | 작성한 SVG를 목표 크기의 PNG로 렌더링한다. |
| [ImageMagick](../../catalog/references/imagemagick.md) | 명령줄에서 래스터 이미지와 알파 채널을 자르고 합치고 처리한다. |
| [Cairo](../../catalog/references/cairo.md) | PNG, SVG, PDF에 걸쳐 패스와 클립, 합성 명령을 재사용한다. |
| [Skia](../../catalog/references/skia.md) | 필터로 패스와 이미지 레이어를 합성하거나 명령을 기록해 재생한다. |
| [GIMP](../../catalog/references/gimp.md) | 편집 가능한 래스터 레이어와 마스크로 선택 영역을 합성한다. |

</details>

[도구와 기법 선택](../../references/tool-selection.md)

## 타이포그래피

**31종의 폰트 리소스, 25개 패밀리, 8개 언어.** 카탈로그에는 지원 언어와 텍스트 용도, 스타일 태그, 추천 조합이 정리되어 있다.

<p align="center">
  <a href="../../assets/font-specimens.png"><img src="../../assets/font-specimens.png" width="1120" alt="8개 언어별 서체 세 가지: 간체 중국어, 일본어, 한국어, 아랍어, 영어, 프랑스어, 스페인어, 러시아어"></a>
</p>

[폰트 가이드](../../fonts/README.md)

## 리소스

| 경로 | 내용 |
| --- | --- |
| [문서](../../docs/README.md) | 설치, 쇼케이스 따라 하기, 워크벤치 가이드, 기술 규약 |
| [Skill 진입점](../../SKILL.md) | 작화 워크플로와 방법론 레퍼런스 |
| [작화 워크플로](../../references/workflow.md) | 브리프와 구도 습작부터 독립 리뷰와 최종 수정까지 |
| [쇼케이스 목록](../../examples/README.md) | 2K 이미지, 프롬프트, 편집 가능한 소스, 재실행 안내 |
| [실행 예시](../../docs/execution-examples.md) | 쇼케이스 작품을 재실행하고 완성된 이미지를 워크벤치에서 여는 명령 |
| [워크벤치 가이드](../../docs/workbench-guide.md) | 레이어와 파라미터 편집, 메모, 버전 비교, 내보내기 |
| [스타일 라이브러리](../../references/style-library.md) | 스타일 카드와 기법 노트 |
| [도구 레퍼런스](../../catalog/references/) | 작화 도구와 기술 가이드 |
| [폰트 가이드](../../fonts/README.md) | 폰트 카탈로그와 워크벤치 폰트 |
| [런타임 명령](../../runtime/README.md) | 로컬 러너, 의존성 설정, 내보내기 도구 |

[Apache License 2.0](../../LICENSE) · [서드파티 고지](../../THIRD_PARTY_NOTICES.md)
