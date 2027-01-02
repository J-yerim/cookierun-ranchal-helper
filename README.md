<div align="center">

# 랜챌 도우미

**쿠키런: 오븐브레이크 랜덤 챌린지 화면을 캡처해 올리면 카드 셋 중 누구를 고를지 이유와 함께 알려 줍니다.**

<sub>An unofficial, fan-made pick helper for Random Challenge in Cookie Run: OvenBreak.<br/>비공식 팬 프로젝트입니다. 이 콘텐츠는 데브시스터즈의 제휴, 후원 또는 승인을 받지 않은 콘텐츠입니다.</sub>

[사이트 열기](https://cookierun-ranchal-helper.vercel.app) &nbsp;|&nbsp; [추천 기준](#추천-기준) &nbsp;|&nbsp; [저작권과 이용 범위](#저작권과-이용-범위) &nbsp;|&nbsp; [업데이트하기](#업데이트하기) &nbsp;|&nbsp; [개발](#개발)

![HTML](https://img.shields.io/badge/HTML-한_파일-e34f26?logo=html5&logoColor=fff)
![JavaScript](https://img.shields.io/badge/JavaScript-라이브러리_없음-f7df1e?logo=javascript&logoColor=000)
![Python](https://img.shields.io/badge/Python-데이터_정리-3776ab?logo=python&logoColor=fff)
![Vercel](https://img.shields.io/badge/Vercel-자동_배포-000?logo=vercel&logoColor=fff)

<img src="docs/preview.webp" alt="카드 고르기 화면" width="900" />

</div>

## 주요 기능

- **카드 고르기**: 캡처를 올리면 카드의 쿠키, 펫, 보물, 버프를 읽고 1순위 카드에 왕관을 씌웁니다. 끌어 놓기와 붙여넣기도 되고, 캡처 없이 직접 적을 수도 있습니다.
- **다시 뽑기**: 세 카드가 모두 아쉽고 다시 뽑기가 남아 있으면 다시 뽑기를 권합니다.
- **이름 고치기**: 쿠키, 보물, 버프를 잘못 읽었으면 고칠 수 있고 추천이 바로 바뀝니다.
- **추천 쿠키**: 떼탈출에서 키워 두면 좋은 쿠키를 신쿠키와 1~3순위로 나눠 보여 줍니다.
- **도감**: 쿠키 253개, 펫 268개, 보물 146개, 스킨 약 730개의 그림과 정보를 이름, 종류, 등급으로 찾습니다. 쿠키에 스킨을 입히면 짝이 되는 펫 스킨도 함께 바뀝니다.
- **시즌 정보**: 시즌 12개의 규칙, 챌린지, 이벤트, 퀘스트를 나눠 보고 이벤트 제목으로 선택지를 바로 찾습니다.
- **게임 업데이트**: 새로 나온 것과 최근 한 달 동안 바뀐 쿠키, 펫, 보물을 날짜순으로 모아 봅니다.
- **휴대폰**: 화면을 옆으로 밀어 탭을 넘깁니다.

| 도감 | 시즌 정보 |
|---|---|
| <img src="docs/dex.webp" alt="도감 화면" /> | <img src="docs/season.webp" alt="시즌 정보 화면" /> |

> [!NOTE]
> 로그인 없이 쓸 수 있고 AI를 쓰지 않습니다. 캡처는 방문자의 브라우저 안에서만 읽고 어디에도 보내지 않습니다.

## 추천 기준

먼저 아래 셋 중 하나라도 있는 카드를 앞에 둡니다. 세 카드 모두 하나도 없고 다시 뽑기가 남아 있으면 다시 뽑기를 권합니다.

- **시즌 가산**: 카드에 BONUS 표시가 붙은 이번 시즌 쿠키이거나, 이번 시즌의 쿠키·보물 조합 이벤트
- **좋은 버프**: 레어 이상이거나, 등급과 상관없이 광속질주
- **좋은 쿠키**: 레전더리이거나 추천 쿠키 탭에 있는 쿠키

그다음은 위에서부터 비교하다가 차이가 나는 곳에서 순위를 정합니다.

1. **카드 버프 등급**: 레전더리, 에픽, 레어, 커먼, 없음 순서. 쿠키 등급이 낮아도 버프 등급이 높으면 앞에 둡니다.
2. **버프와 쿠키의 시너지**: 레몬과 광속질주 버프처럼 버프가 쿠키 능력을 더 살려 주는 경우
3. **쿠키 등급**
4. **시즌 가산**: 이번 시즌 이벤트로 가산을 받는 쿠키
5. **쿠키 능력**: 추천 쿠키 순위와, 능력이 버프와 잘 맞는지를 봅니다.

여기까지 비슷하면 보물을 비교합니다. 레전더리 보물이 먼저이고, 그다음은 최근에 나오거나 상향된 보물입니다. 규칙은 `tools/web/judge.js`에 있습니다.

캡처를 잘못 읽으면 추천도 틀릴 수 있습니다. 카드 이름이 맞게 나왔는지 먼저 확인해 주세요.

### 캡처를 읽는 방법

모두 방문자의 브라우저에서 합니다.

1. 보물 칸 아홉 개의 자리를 맞춰 카드 세 장의 위치를 찾습니다.
2. 카드 속 쿠키와 펫을 도감과 스킨 그림에 비교합니다. 작은 그림으로 추린 뒤 큰 그림으로 좁힙니다.
3. 카드 아래 버프 칸의 바탕색으로 등급을, 아이콘 모양으로 효과를 읽습니다.
4. 카드 그림 오른쪽 위에 BONUS 표시가 있으면 이번 시즌 쿠키로 봅니다.
5. 확실하지 않은 이름은 확인해 달라고 표시합니다.

## 저작권과 이용 범위

> 이 콘텐츠는 데브시스터즈의 제휴, 후원 또는 승인을 받지 않은 콘텐츠입니다.<br/>
> This content is not affiliated, sponsored or approved by Devsisters.

랜챌 도우미는 쿠키런: 오븐브레이크 팬이 비상업 목적으로 만든 비공식 도구입니다. 게임 이미지와 "쿠키런" 명칭의 권리는 데브시스터즈에 있습니다. 데브시스터즈 [유저 콘텐츠 규정](https://policy.devsisters.com/ko/content-policy/)에 맞춰 아래처럼 운영합니다.

- 광고, 유료 기능, 후원 링크를 두지 않습니다.
- 위 면책 문구를 사이트 하단과 이 README에 그대로 둡니다.
- 게임 이미지는 쿠키, 펫, 보물, 스킨, 버프를 보여 주는 데만 씁니다.
- 데브시스터즈가 요청하면 해당 자료나 사이트를 바로 내립니다.

| 그 밖의 자료 | 출처와 조건 |
|---|---|
| 쿠키런 글꼴 | 데브시스터즈에서 제작한 [쿠키런 글꼴](https://www.cookierunfont.com). 글꼴 라이선스를 따릅니다. |
| 나눔스퀘어 네오 | 네이버에서 제작한 글꼴. SIL Open Font License 1.1 |
| 추천 쿠키와 시즌 정보 | 공식 카페 이용자들이 정리한 글을 참고했습니다. 추천 쿠키는 '뉴비를 위한 육성 추천 에픽 쿠키들'(아쉬움 님, 2026.07.30)에서 시작해 웹 버전에서 따로 고쳤습니다. |

## 업데이트하기

사이트는 원본과 웹 버전 두 벌입니다. 원본은 운영자만 쓰는 관리용 사이트이고, 웹 버전은 원본에서 만든 읽기 전용 사이트입니다.

```mermaid
flowchart LR
  A[원본 original/<br/>메모, 시즌, 추천 수정] --> B[tools/web/build_web.py<br/>수정 기능과 AI 제거]
  B --> C[웹 버전 web/<br/>읽기 전용]
  C --> D[main에 커밋]
  D --> E[Vercel이 자동 배포]
```

> [!IMPORTANT]
> 자동인 것은 마지막 배포뿐입니다. 원본을 고쳐도 `build_web.py`를 돌려 커밋하기 전까지 웹 버전은 그대로입니다.

어느 것을 고쳤든 마지막에 `python3 tools/web/build_web.py`를 돌려야 웹 버전에 들어갑니다.

| 바뀐 것 | 고칠 곳 |
|---|---|
| 새 쿠키, 펫, 보물 | `original/data.json` 맨 끝에 추가하고 그림판을 다시 만든 뒤 `tools/build_cut.py` 실행 |
| 능력, 출시일, 버프와 너프 | `original/ability.json` |
| 새 스킨 | `ALL/`의 스킨 폴더에 그림을 넣고 `tools/build_skin.py` 실행. 출시일은 `data/skin_dates.json`, 파일 이름에 없는 펫 스킨의 한정 표시는 `data/pet_limited.json`. 끝나면 `tools/build_cut.py` 실행 |
| 웹 버전의 화면, 인식, 추천 규칙 | `tools/web/`을 고친 뒤 `python3 tools/web/build_web.py` 실행. 시즌이 바뀌면 `tools/web/judge.js`의 `EVENTS`도 새로 적음 |
| 추천 쿠키 | `tools/web/picks.json`을 고친 뒤 `python3 tools/web/build_web.py` 실행. `"sort": "date"`인 순위는 최근 상향·출시 순으로 저절로 정렬됨 |
| 시즌 정보, 보물 팁 | 원본 사이트에서 수정하고 저장소를 내보낸 뒤 `python3 tools/web/build_web.py <내보낸 폴더>` 실행. `web/guide.json`으로 들어감 |

패치노트를 반영하는 자세한 순서는 [`data/ability/업데이트_절차.md`](data/ability/업데이트_절차.md)에 있습니다.

> [!TIP]
> `data.json`의 순서는 그림판의 칸 번호와 같습니다. 중간에 끼워 넣으면 그림이 밀리므로 새 항목은 맨 끝에 추가합니다.

## 개발

설치하거나 빌드할 것은 없습니다. 폴더를 웹 서버로 띄우면 바로 열립니다.

```bash
cd web
python3 -m http.server 8000   # http://localhost:8000
```

웹 버전은 내 컴퓨터에서도 모든 기능이 작동합니다. 원본의 질문하기와 메모 저장은 Claude 아티팩트로 열었을 때만 작동합니다.

`tools/`의 스크립트는 Python과 Pillow, NumPy를 쓰며(`cut_bg.py`는 SciPy도 필요) 경로는 원래 작업 폴더(`/mnt/project-files`)에 맞춰져 있습니다. 다른 곳에서 돌리려면 경로를 바꿔야 합니다.

### 저장소에 없는 것

- 원본 그림 폴더 `ALL/`
- 큰 그림판 `big/`, `skinb/`와 `candy.webp`. 사이트는 이것을 자른 `cut/`만 씁니다.
- 원본 사이트의 저장소 자체. 시즌 글 12개, 추천 목록, 보물 팁은 웹 버전용으로 정리한 `web/guide.json`에 있고, 시즌 글은 `data/season/`에도 있습니다.

### 프로젝트 구조

```
original/              원본 사이트 (메모와 시즌 정보를 고칠 수 있음)
web/                   웹 버전 (읽기 전용, build_web.py가 만드는 폴더라 직접 고치지 않음)
  index.html           화면, 캡처 인식, 추천 기준이 모두 든 파일
  data.json            쿠키, 펫, 보물 목록 (순서 = 그림판 칸 번호)
  ability.json         능력, 출시일, 버프와 너프 날짜
  skin.json            쿠키 스킨과 펫 스킨 목록
  guide.json           시즌 정보, 추천 쿠키, 보물 팁 (웹 버전에만 있음)
  season_short.json    시즌 글을 화면용으로 줄인 말
  hue.json             상세 창 배경색
  version.json         지금 버전 표시 (옛 화면을 열어 둔 사람에게 새로고침 안내를 띄울 때 씀)
  cut/                 화면에 보이는 그림을 나눠 담은 조각 (보이는 것만 불러옴)
  *.webp               캡처를 읽을 때 쓰는 그림판, 등급 문양, 이벤트 쿠키 그림
  bufficon.webp        버프 아이콘 그림
  bonus.webp           시즌 쿠키의 BONUS 표시 그림
  fonts/, cursor/      글꼴, 마우스 커서
vercel.json            web/을 Vercel에 올리는 설정
data/                  능력, 출시일, 시즌 정리 자료와 업데이트 절차
tools/                 그림판, 스킨, 배경색을 만드는 스크립트
  web/                 웹 버전의 캡처 인식, 추천 규칙, 만드는 스크립트
docs/                  README에 쓰는 화면 사진
```

## 함께 보면 좋은 사이트

- [쿠오븐 조합표 생성기](https://github.com/kgyujin/cookie-run-ovenbreak-combination-generator): 아레나 조합표를 만들어 이미지나 링크로 공유하는 사이트
