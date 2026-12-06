# ppt-making 상황별 디자인 세트 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** ppt-making 스킬에 상황 6개(성과 발표, 공모전, 수업, 동아리, 포트폴리오, 카드뉴스)별 한국어 스타일 + 페이지 디자인 덱을 넣고, PPT를 만들 때 키워드로 상황을 골라 적용하게 한다.

**Architecture:** 원본을 건드리지 않고 `ppt-making/templates/local/`에 스타일 6개와 덱 6개를 ppt-making의 Create Template 계약대로 작성·등록한다. `SITUATIONS.ko.md`가 상황, 키워드, 경로를 묶고, `SKILL.md`의 표시된 한 단락이 한국어 요청 시 이를 먼저 읽게 한다.

**Tech Stack:** SVG(ppt-making 구조 계약), Markdown 스펙, ppt-making 파이썬 스크립트(`svg_quality_checker.py`, `register_template.py`, `template_preview_pptx.py`), PyMuPDF(SVG→PNG), Pillow(비교 이미지).

**Spec:** `docs/superpowers/specs/2026-12-05-ppt-situation-designs-design.md` (방향 미리보기: `docs/superpowers/specs/situation-designs-preview.png`)

## Global Constraints

- 모든 명령은 저장소 루트에서 실행한다. `PY=~/.claude/skills/ppt-making/.venv/bin/python`, `PM=ppt-making`.
- 원본 파일(`ppt-making/templates/{styles,decks,layouts,brands}/`, 기존 workflows·references·scripts)은 수정하지 않는다. 바꾸는 원본 파일은 `ppt-making/SKILL.md`의 표시된 단락 하나뿐이다.
- ID: `kr-activity-report`, `kr-contest-pitch`, `kr-class-presentation`, `kr-club-intro`, `kr-portfolio`, `kr-cardnews` (스타일과 덱이 같은 ID를 쓴다).
- 캔버스: 1~5번 `ppt169` 1280×720, `kr-cardnews`는 `moments` 1080×1080.
- 주색: 성과 `#2F5BFF`(잉크 `#0B0F14`, 네이비 `#0B1A5C`, 포인트 라임 `#D4F53C`), 공모전 `#0E0E0F`(포인트 `#F2462E`·`#D8F24A`), 수업 `#1E3A6B`(바탕 `#F1F3F6`, 글자 `#16202F`, 본문 회색 `#5C6575`, 카드 `#FFFFFF`), 동아리 바탕 `#F7F7F4`(글자 `#141414`, 포인트 `#E03A2F` 하나), 포트폴리오 `#1846C7`, 카드뉴스 포인트 `#2F5BFF`(바탕 `#F6F6F3`, 글자 `#121212`, 마지막 장 `#121212`). 동아리·카드뉴스는 비비드를 작은 포인트에만 쓴다.
- 한글 폰트 스택: `Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif`. 동아리 제목은 Pretendard 900, 포트폴리오 영문 제목은 `Montserrat, Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif`.
- 장식과 구성: 덱별 시안 `docs/superpowers/specs/situation-designs-pages.png`(소스 `situation-designs-pages.html`)의 표지·목차·본문을 그대로 재현하고, 나머지 페이지도 같은 언어로 만든다. 설계서 5.3.1의 본문 공통 구성을 쓴다. 흐린 블롭·그레인·3D 도형은 Pillow로 미리 렌더링한 투명 PNG(`images/`, 덱별 `templates/local/tools/make_assets.py`로 재생성 가능)로, 유리 카드·선·별·아이콘은 SVG 도형으로, 글자·숫자는 편집 가능한 텍스트로 둔다. SVG에 `feGaussianBlur` 등 실시간 블러를 쓰지 않는다.
- 레퍼런스 이미지의 문구, 이름, 연락처, 로고, 사진, 일러스트는 넣지 않는다. 레퍼런스 원본 이미지는 저장소에 커밋하지 않는다.
- 덱당 페이지 7~8장 이하. 스펙 본문은 한국어로 쓴다.

## Review Focus

1. 긴 한국어 제목(30자)이 표지·본문 제목 슬롯을 넘치는 경우 → 줄바꿈되거나 슬롯 안에 머물러야 한다. Task 7 샘플에서 30자 제목으로 확인한다.
2. Pretendard가 없는 윈도우 PC → 모든 텍스트의 `font-family`에 `Malgun Gothic`이 있어야 한다. 각 덱 Task의 폰트 검사로 고정한다.
3. 사용자가 키워드만 말한 경우("팀플 발표 PPT") → 수업 상황이 제안되고, 확정 뒤 덱 경로가 명시적으로 넘어가 실제로 적용돼야 한다. Task 7 샘플로 확인한다.
4. 키워드가 두 상황에 걸리는 경우("학교 동아리 신입 설명회") → 동아리가 제안되고 수업이 다른 후보로 함께 나와야 한다. Task 6의 `SITUATIONS.ko.md` 예시와 Task 7 확인 항목에 넣는다.
5. 원본 업데이트(`scripts/update_repo.py`) 실행 시 `templates/local/`이 지워지거나 덮어써지는 경우 → 그대로 남아야 한다. Task 6에서 `update_repo.py`의 `templates/local` 처리 코드를 읽어 확인하고, 위험하면 `SITUATIONS.ko.md`에 백업 안내를 적는다.

---

### Task 1: 스타일 6개 작성·등록

**Files:**
- Create: `ppt-making/templates/local/styles/<id>/templates/design_spec.md` (6개)
- Create (스크립트 생성): `ppt-making/templates/local/styles/styles_index.json`

**Interfaces:**
- Produces: 등록된 스타일 루트 `ppt-making/templates/local/styles/<id>/`. 덱 Task들은 해당 스타일의 §III 페이지 역할 이름을 덱 roster의 역할 이름으로 그대로 쓴다.

- [ ] **Step 1:** 형식 견본 `ppt-making/templates/styles/workshop-teaching/templates/design_spec.md`와 `ppt-making/workflows/create-template/create-style.md` §2 스키마를 읽는다.
- [ ] **Step 2:** 6개 `design_spec.md`를 쓴다. 프런트매터는 `style_id`, `kind: style`, `summary`(한국어, 상황과 목적), `keywords`(3~5개)만 둔다. 본문 §I~§V는 설계서 5.2의 상황별 흐름을 따르고, §I Sources에는 "사용자 제공 레퍼런스 n번(설명), 2026-12-05"를 적는다. §V 시각 기본값에는 Global Constraints의 주색, 폰트 스택, 장식 규칙을 적는다.
- [ ] **Step 3: 검증** — 각 ID에 대해 실행한다.
  `$PY $PM/scripts/svg_quality_checker.py $PM/templates/local/styles/<id>/templates --template-mode --canonical-authoring`
  `$PY $PM/scripts/register_template.py <id> --kind style --dry-run`
  Expected: 6개 모두 오류 0, dry-run 성공.
- [ ] **Step 4: 등록** — `$PY $PM/scripts/register_template.py <id> --kind style` (6회). Expected: `styles_index.json`에 6개 항목이 생긴다.
- [ ] **Step 5: 커밋** — `git add ppt-making/templates/local/styles && git commit -m "Add six Korean situation styles to ppt-making"`

### Task 2: 미리보기 렌더러와 장식 생성기

**Files:**
- Create: `ppt-making/templates/local/tools/render_deck_preview.py`
- Create: `ppt-making/templates/local/tools/make_assets.py`

**Interfaces:**
- Produces: `render_deck_preview.py <deck_root> <out_png>` — `<deck_root>/templates/*.svg`를 파일명 순서로 PyMuPDF로 렌더링하고, Pillow로 한 장의 격자 이미지(가로 3장, 장당 너비 480px)로 저장한다. 파일 하나를 렌더링할 때마다 SVG 파일명을 stdout에 출력한다. SVG가 0개이면 종료 코드 1을 반환한다.
- Produces: `make_assets.py <deck_id>` — 덱별 장식 PNG(투명 배경, 1280×720 또는 1080×1080 기준 크기)를 Pillow `GaussianBlur`와 노이즈로 생성해 `templates/local/decks/<deck_id>/images/`에 쓴다. 덱별 장식 목록(파일명, 색, 위치, 흐림 반경)은 스크립트 안의 딕셔너리 하나로 관리하고, 수치는 시안 HTML(`docs/superpowers/specs/situation-designs-preview.html`)의 값을 옮긴다. 각 덱 Task가 자기 항목을 추가한다.

- [ ] **Step 1:** 기존 덱으로 실행한다. `$PY $PM/templates/local/tools/render_deck_preview.py $PM/templates/decks/中汽研 /tmp/x.png` → Expected: SVG 파일명 5줄이 출력되고, PNG가 생성된다.
- [ ] **Step 2:** 빈 폴더로 실행하면 종료 코드 1이 나오는지 확인한다.
- [ ] **Step 3: 커밋.**

### Task 3: 파일럿 덱 `kr-class-presentation` (수업 발표)

**Files:**
- Create: `ppt-making/templates/local/decks/kr-class-presentation/templates/design_spec.md`
- Create: 같은 폴더 `01_cover.svg`, `02_toc.svg`, `03_chapter.svg`, `04_content.svg`, `05_research_question.svg`, `06_process_steps.svg`, `07_sources.svg`, `08_ending.svg`

**Interfaces:**
- Consumes: Task 1의 `kr-class-presentation` 스타일 §III 역할 이름, Task 2의 렌더러.
- Produces: 나머지 덱 Task가 따를 기준 구조. Master 하나(`kr_class_master`), 페이지마다 Layout 하나, 표준 placeholder 이름(`title`, `subtitle`, `body`, `footer`, `picture` 등)을 쓴다.

- [ ] **Step 1:** `ppt-making/workflows/create-template/create-deck.md`, `ppt-making/references/pptx-structure-interface.md` §2, 견본 `ppt-making/templates/decks/中汽研/templates/`를 읽는다.
- [ ] **Step 2:** `design_spec.md`를 쓴다. 프런트매터는 `deck_id: kr-class-presentation`, `kind: deck`, `category: scenario`, `primary_color: "#1E3A6B"`, `canvas_format: ppt169`, `canvas_width: 1280`, `canvas_height: 720`, `canvas_viewbox: "0 0 1280 720"`, `replication_mode: standard`, `native_structure_mode: structured`, `page_count: 8`이다. §I~§V를 한국어로 쓰고, §V roster에는 8개 SVG를 모두 적는다.
- [ ] **Step 3:** 장식 PNG를 만들고(`make_assets.py kr-class-presentation`) SVG 8장을 그린다. 디자인 방향은 시안 03(레퍼런스 4+5)이다. 배경 화이트그레이 `#F1F3F6`, 오른쪽 아주 옅은 네이비 렌즈 블롭 PNG(불투명도 약 0.3~0.5, 공식 발표 톤), 제목 아래 2px 딥 네이비 `#1E3A6B` 강조선, 흰 둥근 카드(`rx` 12, 채움 `#FFFFFF`, 강조 카드 하나만 딥 네이비), 단계 번호 01~04.
- [ ] **Step 4: 구조 검증** — `$PY $PM/scripts/svg_quality_checker.py $PM/templates/local/decks/kr-class-presentation/templates --template-mode --canonical-authoring --format ppt169` → Expected: 오류 0.
- [ ] **Step 5: 폰트 검증** — `grep -L "Malgun Gothic"`을 텍스트가 있는 모든 SVG에 실행한다. Expected: 출력 없음. `grep -c "feGaussianBlur"` → Expected: 모두 0.
- [ ] **Step 6: 미리보기** — `template_preview_pptx.py`로 리뷰 PPTX를 만들고, Task 2 렌더러로 PNG를 만든다. Expected: 리뷰 PPTX 장수가 8장이다.
- [ ] **Step 7: 사용자 확인 (멈춤)** — PNG를 사용자에게 보내고, 방향이 맞는지 답을 받는다. 수정 요청이 있으면 반영하고 Step 4~6을 다시 돈다.
- [ ] **Step 8: 등록·커밋** — `register_template.py kr-class-presentation --kind deck --dry-run` → 등록 → 커밋.

### Task 4: 덱 4개 — 성과, 공모전, 동아리, 포트폴리오

각 덱은 Task 3과 같은 단계(스펙 → SVG → 구조·폰트 검증 → 미리보기 → 등록 → 커밋)를 따로 거친다. 덱 하나가 끝날 때마다 커밋한다.

**Files (덱별):** `ppt-making/templates/local/decks/<id>/templates/design_spec.md` + SVG

| ID | 주색 | 페이지 (공통 표지·목차·챕터·본문·마무리 + 아래) | 디자인 방향 |
|---|---|---|---|
| `kr-activity-report` | `#2F5BFF` | KPI 숫자 카드, 차트+해설 | 라벤더 블루 그라데이션 배경, 라임 `#D4F53C` 작은 배지, 반투명 흰 유리 카드, 상단 섹션 탭, 둥근 사각 아이콘 블록 |
| `kr-contest-pitch` | `#0E0E0F` | 숫자 행 + 사진 카드, 3단 카드(가운데 검정), 로드맵, 반원 차트 | 시안 02(레퍼런스 9): 오프화이트·블랙 페이지 교대, 빨강 ▶▶, 라임 원형 화살표, 흑백 추상 사진 카드 PNG |
| `kr-club-intro` | `#E03A2F` | 운영진 카드(흰 카드·가는 회색 테두리), 활동 3단(번호 + 가는 선, 강조 하나만 포인트색), 모집 안내 정보 행 + QR + 검정 지원 버튼 | 시안 04 NEW(클린 미니멀): 오프화이트 `#F7F7F4` + 블랙, 상단 메타 줄과 가는 선, 둥근 사진 카드, 포인트 체리 레드 `#E03A2F` 하나. 굵은 테두리·하드 섀도·테이프·별은 쓰지 않는다 |
| `kr-portfolio` | `#1846C7` | 프로젝트 소개(큰 이미지 슬롯 + 역할·과정·성과) | 배경 `#E9E9EB`, 코발트 구체 그라데이션 도형, 굵은 영문 제목, 가는 구분선, 코발트 직사각 블록 |

- [ ] 덱마다 Task 3 Step 2~6과 Step 8을 실행한다. 캔버스는 `ppt169`이고, 폰트 검증과 블러 검사도 똑같이 한다.
- [ ] 4개가 끝나면 Task 2 렌더러 PNG 4장을 사용자에게 한 번에 보내고 확인을 받는다.

### Task 5: 덱 `kr-cardnews` (1:1)

**Files:** `ppt-making/templates/local/decks/kr-cardnews/templates/design_spec.md`, `01_hook_cover.svg`, `02_info_card.svg`, `03_info_card_numbered.svg`, `04_checklist.svg`, `05_summary_cta.svg` (체크리스트 장은 확정 시안에 있어 추가)

- [ ] Task 3 Step 2~6, 8을 따른다. 프런트매터는 `canvas_format: moments`, `canvas_width: 1080`, `canvas_height: 1080`, `canvas_viewbox: "0 0 1080 1080"`, `primary_color: "#2F5BFF"`, `page_count: 5`이다. 검증 명령은 `--format moments`로 실행한다.
- [ ] 디자인: 시안 06 NEW(클린 미니멀). 오프화이트 `#F6F6F3` + 블랙 `#121212`, 포인트 코발트 `#2F5BFF` 하나. 상단 번호·주제 줄, 큰 훅 문구 슬롯(포인트색 한 단어), 숫자 원 배지, 큰 번호, 원형 체크리스트(마지막만 채움), 테두리 TIP 라벨, 블랙 반전 마지막 장. 그레인·도트·스티커 그림자 없음. 블로그용 기본 문구(`KEEP READING ↓`, `공감`·`이웃 추가`)로 만들고, 인스타용 대체 문구(`SWIPE →`, `저장`·`팔로우`)를 design_spec에 적는다. 본문 슬롯 3줄 용량.
- [ ] 미리보기를 사용자에게 보내고 확인을 받는다.

### Task 6: 상황 선택 단계

**Files:**
- Create: `ppt-making/templates/local/SITUATIONS.ko.md`
- Modify: `ppt-making/SKILL.md` (첫 Hard rule 단락 다음, `<!-- kr-situations:start -->` ~ `<!-- kr-situations:end -->` 단락 하나)

**Interfaces:**
- Consumes: 등록된 스타일 6개와 덱 6개의 루트 경로.

- [ ] **Step 1:** `SITUATIONS.ko.md`를 쓴다. 6행 표(상황, 보는 사람, 예, 인식 키워드, 스타일 루트, 덱 루트, 캔버스)와 판단 규칙을 넣는다. 키워드와 판단 규칙은 설계서 5.4를 그대로 옮긴다. 루트는 `${SKILL_DIR}/templates/local/...` 형식으로 적는다. "학교 동아리 신입 설명회 → 동아리 제안, 수업 후보 병기" 예시를 넣는다.
- [ ] **Step 2:** `SKILL.md` 단락을 쓴다. 내용: 한국어로 PPT·발표자료를 요청받으면 생성 전에 `${SKILL_DIR}/templates/local/SITUATIONS.ko.md`를 읽는다. 키워드와 보는 사람으로 상황을 판단해 제안하고, 일반적인 요청이면 6개 메뉴와 "자유 디자인" 선택지를 보여 준다. 확정되면 그 스타일과 덱 루트를 명시적 템플릿 사용으로 Generate Stage 1에 넘긴다. 새 표현을 쓴 경우 키워드 추가 여부를 묻는다.
- [ ] **Step 3:** `ppt-making/scripts/update_repo.py`에서 `templates/local` 처리를 읽는다. 지우거나 덮어쓰는 동작이 있으면 `SITUATIONS.ko.md` 끝에 업데이트 전 백업 안내를 적는다.
- [ ] **Step 4: 검증** — `grep -c "kr-situations:start" ppt-making/SKILL.md` → 1. `SITUATIONS.ko.md`의 12개 루트가 모두 실제 폴더인지 확인하고, 두 인덱스 JSON에 6개씩 있는지 `$PY -c`로 확인한다.
- [ ] **Step 5: 커밋.**

### Task 7: 끝까지 만들어 보기, 설치본 반영, PR

- [ ] **Step 1:** 설치본에 반영한다. `rsync -a ppt-making/templates/local/ ~/.claude/skills/ppt-making/templates/local/` 하고 `ppt-making/SKILL.md`를 설치본에 복사한다(`.venv`는 건드리지 않음).
- [ ] **Step 2:** 샘플 실행 — "팀플 발표 PPT 만들어줘. 주제: 대학생 SNS 사용 시간과 수면의 관계" (5~6장, 제목 하나는 30자 한국어)를 ppt-making 흐름대로 진행한다. 확인 항목:
  - 수업 상황이 제안됐다.
  - `kr-class-presentation`이 설치됐다.
  - PPTX가 생성됐다.
  - PyMuPDF나 python-pptx로 다시 열었을 때 한글 텍스트가 그대로 있다.
  - 30자 제목이 슬롯을 넘지 않는다.
- [ ] **Step 3:** "학교 동아리 신입 설명회 PPT" 요청에서 동아리가 제안되고 수업이 후보로 나오는지 확인한다(판단 단계까지만).
- [ ] **Step 4:** 6개 덱 표지를 모은 최종 비교 이미지를 사용자에게 보낸다.
- [ ] **Step 5:** 푸시하고 `main` 대상으로 PR을 만든다. 본문에는 추가된 것, 검증 결과, 원본에서 바꾼 곳(`SKILL.md` 단락 하나)을 적는다. `insta-planner` 미커밋 삭제는 포함하지 않는다.
