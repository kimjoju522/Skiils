---
style_id: kr-activity-report
kind: style
summary: 대외활동·서포터즈 결과를 운영진과 기업 담당자에게 숫자와 근거로 보고하는 한국어 성과 발표 방법과 화이트 유리·로열 블루 기본값.
keywords: [대외활동, 성과보고, 서포터즈, KPI, 결과발표]
---

# 대외활동 성과 발표 — Style Specification

> Method and design defaults only. No project communication contract, brand identity, page structure, or SVG prototypes.

## I. Style Overview

| Property | Value |
|---|---|
| Style Name | 대외활동 성과 발표 |
| Best Fit | 대외활동, 서포터즈, 기자단, 인턴십, 캠페인의 중간·최종 결과 보고. 보는 사람은 운영진, 기업 담당자, 심사자 |
| Reusable Intent | 활동 목표 대비 무엇을 얼마나 해냈는지 숫자로 먼저 보여 주고, 그 숫자를 만든 과정과 다음 제안으로 이어지게 한다 |
| Sources | 사용자 제공 레퍼런스 2번(블루 글래스 캠페인 성과 보고서)과 사용자 제공 팔레트 이미지(Ink·Navy·Royal·Lime), 2026-12-05~06 |

## II. Communication Method

- **Preferred Mode**: pyramid
- **Argument Flow**: 표지 → 목차 → 활동 개요(목표·기간·팀) → 핵심 성과(목표 대비 숫자) → 대표 콘텐츠·사례 → 인사이트(잘된 점·아쉬운 점) → 다음 계획·제안 → 마무리. 결론 숫자를 앞에 두고 근거를 뒤에 붙인다.
- **Page Message Discipline**: 한 장에 메시지 하나. 제목은 "목표 대비 127% 달성했습니다"처럼 결과를 문장으로 쓴다. 숫자 카드는 한 줄에 3~4개, 그중 가장 중요한 하나만 채운 색으로 강조한다.
- **Claim Discipline**: 숫자에는 기준(목표치, 기간, 집계 방법)을 붙인다. 추정치와 실측치를 구분하고, 대외비 수치나 기업 내부 자료는 넣지 않는다.

## III. Page Role Vocabulary

| Role | Communication Job | Evidence Obligation | Composition Tendency |
|---|---|---|---|
| 표지 | 활동명과 보고 성격을 알린다 | 활동명, 기수, 날짜, 발표자 | 가운데 정렬 제목 + 유리 패널 + 작은 아이콘 블록 |
| 목차 | 발표 흐름을 한눈에 보인다 | 본문 섹션 이름과 순서 | 4단 유리 카드, 현재 섹션 하나 채움 |
| 챕터 | 섹션 전환을 알린다 | 섹션 번호와 이름 | 큰 번호 + 짧은 설명 |
| KPI 숫자 | 핵심 성과를 숫자로 보인다 | 목표치와 실제치, 단위 | 3단 숫자 카드, 최고 기록 하나 채움 + 라임 배지 |
| 차트 + 해설 | 추이와 이유를 함께 보인다 | 기간별 수치와 출처 | 왼쪽 차트 패널 + 오른쪽 인사이트 카드 3개 |
| 사례 | 대표 콘텐츠를 보여 준다 | 캡처·사진과 반응 수치 | 큰 이미지 카드 + 수치 라벨 |
| 다음 계획 | 개선과 제안을 정리한다 | 구체 행동과 일정 | 번호 행 또는 3단 카드 |
| 마무리 | 감사와 연락처를 남긴다 | 팀명, 연락 방법 | 가운데 정렬 + 유리 패널 |

## IV. Evidence & Data Expression

- **Argument Trace**: 모든 본문 페이지는 표지에서 밝힌 주제와 이어지고, 마무리 페이지의 요약으로 돌아온다.
- **Charts**: 막대·선 차트는 하나의 메시지만 보이게 마지막 값이나 최고값만 진하게 칠하고 값 라벨을 직접 단다. 단위와 기간을 축이나 제목에 적는다.
- **Tables**: 표는 기간·채널별 비교에만 쓰고 행 모양을 통일한다. 강조 행 하나만 색을 넣는다.
- **Sources**: 인용한 수치와 자료는 출처(기관·저자, 연도)를 같은 페이지 아래나 출처 페이지에 적는다.
- **Native Editability**: 제목, 본문, 숫자, 표는 모두 편집 가능한 텍스트와 네이티브 표로 둔다. 장식만 이미지로 둔다.

## V. Visual System Defaults

- **Preferred Visual Style**: glassmorphism
- **Composition**: 유리 패널 위에 내용을 가운데 또는 3·4단 격자로 놓는다. 상단에 팀명과 섹션 탭을 둔다.
- **Density**: 숫자 페이지는 숫자 3~4개, 해설 페이지는 짧은 문장 3개 이내.
- **Decoration**: 반투명 흰 유리 패널, 부드러운 흐린 빛 번짐(미리 렌더링한 PNG), 둥근 사각 아이콘 블록. 실시간 블러는 쓰지 않는다.
- **Color Behavior**: 밝은 라벤더 블루 바탕에 로열 블루가 일을 하고, 라임은 배지처럼 아주 작게만 쓴다.
- **Typography Character**: 굵고 큰 한글 산세리프 제목과 가벼운 본문. 모든 글자에 맑은 고딕 대체 글꼴을 붙여 윈도우에서도 깨지지 않게 한다.

### Fallback Color Scheme

| Role | HEX | Purpose |
|---|---|---|
| Background | #F3F4FD | 라벤더 화이트 바탕 |
| Ink | #0B0F14 | 제목·본문 글자 |
| Navy | #0B1A5C | 그라데이션 깊이 |
| Primary | #2F5BFF | 숫자, 강조 카드, 탭 |
| Accent | #D4F53C | 작은 배지·라벨 |
| Muted | #4A5068 | 보조 글자 |

### Fallback Typography

| Role | Primary | Fallback Tail | Character |
|---|---|---|---|
| Heading | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 굵은 한글 산세리프 |
| Body | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 읽기 쉬운 본문 |
| Number | Montserrat | Pretendard, 'Malgun Gothic', sans-serif | 큰 숫자와 영문 |

## VI. Image & Icon Direction

- **Preferred Image Rendering**: glassmorphism
- **Image Usage**: 활동 사진, 콘텐츠 캡처, 반응 지표 캡처를 근거로 쓴다. 장식용 스톡 사진은 쓰지 않는다.
- **Image Treatment**: 둥근 모서리 카드 안에 넣고, 캡처는 읽을 수 있는 크기로 자른다.
- **Icon Treatment**: 둥근 사각 블록 안에 단색 아이콘 하나. 한 덱에서 같은 계열만 쓴다.

## VII. Review Focus
<!-- visual-review-trigger: explicit-user-only -->
> Apply only after the user explicitly activates visual review. It never triggers that stage.

- 숫자 옆에 기준(목표, 기간)이 붙어 있다
- 강조 색 카드는 한 줄에 하나뿐이다
- 라임은 작은 배지에만 쓰였다
