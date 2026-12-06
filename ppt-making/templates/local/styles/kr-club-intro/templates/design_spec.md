---
style_id: kr-club-intro
kind: style
summary: 동아리·학회·소모임을 신입 회원에게 소개하고 지원을 이끄는 한국어 발표 방법과 클린 미니멀·포인트 색 하나 기본값.
keywords: [동아리, 신입모집, 학회, 소모임, 설명회]
---

# 동아리·모임 소개 — Style Specification

> Method and design defaults only. No project communication contract, brand identity, page structure, or SVG prototypes.

## I. Style Overview

| Property | Value |
|---|---|
| Style Name | 동아리·모임 소개 |
| Best Fit | 동아리·학회·소모임 신입 설명회, 리크루팅, OT, 활동 소개. 보는 사람은 신입생, 가입을 고민하는 사람 |
| Reusable Intent | 우리가 누구이고 무엇을 하는지 가볍고 깔끔하게 보여 주고, 마지막에 바로 지원하게 만든다 |
| Sources | 2026 트렌드 리서치(클린 미니멀, 포인트 색 하나)와 사용자 요청 "더 깔끔하고 포인트 색상만", 2026-12-06 |

## II. Communication Method

- **Preferred Mode**: showcase
- **Argument Flow**: 표지 → 우리는 누구(소개·숫자) → 운영진 소개 → 한 학기 활동 → 활동 사진 → 모집 안내(기간·대상·회비) + QR → 마무리.
- **Page Message Discipline**: 한 장에 하나. 제목은 말하듯 짧게("한 학기 동안 이런 걸 해요"). 포인트 색은 제목의 한 단어에만.
- **Claim Discipline**: 회비, 일정, 모집 조건은 정확히 적는다. 과장된 표현 대신 실제 활동 사진과 숫자로 보여 준다.

## III. Page Role Vocabulary

| Role | Communication Job | Evidence Obligation | Composition Tendency |
|---|---|---|---|
| 표지 | 동아리 이름과 모집 메시지 | 동아리명, 학기, 설명회명 | 왼쪽 큰 제목(한 단어 포인트색) + 오른쪽 둥근 사진 카드 2장 + 원형 모집 배지 |
| 소개 | 우리가 누구인지 | 창립 연도, 인원, 한 줄 소개 | 큰 숫자 3개 + 가는 선 |
| 운영진 | 함께할 사람을 보인다 | 이름, 역할, 담당 | 흰 카드 4개, 역할 라벨만 포인트색 |
| 활동 | 무엇을 하는지 | 활동 이름과 설명 | 번호 + 가는 선 3단, 하나만 포인트색 |
| 사진 | 분위기를 보인다 | 실제 활동 사진 | 둥근 사진 격자 |
| 모집 안내 | 지원 방법을 알린다 | 기간, 대상, 회비, 링크 | 가는 선 정보 행 + QR 카드 + 검정 지원 버튼 |
| 마무리 | 인사와 연락처 | 인스타 계정, 문의 | 큰 인사 문장 + 계정 |

## IV. Evidence & Data Expression

- **Argument Trace**: 모든 본문 페이지는 표지에서 밝힌 주제와 이어지고, 마무리 페이지의 요약으로 돌아온다.
- **Charts**: 차트는 거의 쓰지 않는다. 숫자는 큰 글자로 보여 준다.
- **Tables**: 모집 안내는 표 대신 가는 선 정보 행으로 쓴다.
- **Sources**: 인용한 수치와 자료는 출처(기관·저자, 연도)를 같은 페이지 아래나 출처 페이지에 적는다.
- **Native Editability**: 제목, 본문, 숫자, 표는 모두 편집 가능한 텍스트와 네이티브 표로 둔다. 장식만 이미지로 둔다.

## V. Visual System Defaults

- **Preferred Visual Style**: swiss-minimal
- **Composition**: 상단 메타 줄과 가는 검정 선, 넓은 여백, 왼쪽 정렬. 카드는 흰색에 가는 회색 테두리.
- **Density**: 한 장에 카드 3~4개, 문장은 짧게.
- **Decoration**: 장식을 최소로 한다. 굵은 테두리, 딱딱한 그림자, 테이프, 별, 여러 색 면은 쓰지 않는다. 둥근 사진 카드와 원형 배지 하나만.
- **Color Behavior**: 오프화이트와 블랙이 전부이고 포인트 색은 하나만 쓴다. 포인트 색은 동아리 색으로 바꿀 수 있다.
- **Typography Character**: 굵고 큰 한글 산세리프 제목과 가벼운 본문. 모든 글자에 맑은 고딕 대체 글꼴을 붙여 윈도우에서도 깨지지 않게 한다.

### Fallback Color Scheme

| Role | HEX | Purpose |
|---|---|---|
| Background | #F7F7F4 | 오프화이트 바탕 |
| Ink | #141414 | 글자, 선, 버튼 |
| Point | #E03A2F | 제목 한 단어, 배지, 역할 라벨 |
| Muted | #77776F | 보조 글자 |
| Line | #E2E2DE | 카드 테두리 |

### Fallback Typography

| Role | Primary | Fallback Tail | Character |
|---|---|---|---|
| Heading | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 굵은 한글 산세리프 |
| Body | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 읽기 쉬운 본문 |
| Number | Montserrat | Pretendard, 'Malgun Gothic', sans-serif | 큰 숫자와 영문 |

## VI. Image & Icon Direction

- **Preferred Image Rendering**: minimalist-swiss
- **Image Usage**: 실제 활동 사진이 핵심이다. 사진이 없으면 회색 자리 표시 카드로 둔다.
- **Image Treatment**: 둥근 모서리 카드로 자르고 필터를 과하게 넣지 않는다.
- **Icon Treatment**: 거의 쓰지 않는다. 필요하면 가는 선 아이콘 한 계열.

## VII. Review Focus
<!-- visual-review-trigger: explicit-user-only -->
> Apply only after the user explicitly activates visual review. It never triggers that stage.

- 포인트 색이 한 가지뿐이다
- 굵은 테두리나 딱딱한 그림자가 없다
- 모집 안내에 기간·대상·회비·지원 방법이 모두 있다
