---
style_id: kr-cardnews
kind: style
summary: 네이버 블로그(가끔 인스타)에 올리는 1:1 정보 카드뉴스를 훅→정보→요약→행동 유도로 구성하는 한국어 방법과 클린 미니멀 기본값.
keywords: [카드뉴스, 네이버블로그, 인스타, 정보공유, 꿀팁]
---

# 정보 전달형 카드뉴스 — Style Specification

> Method and design defaults only. No project communication contract, brand identity, page structure, or SVG prototypes.

## I. Style Overview

| Property | Value |
|---|---|
| Style Name | 정보 전달형 카드뉴스 |
| Best Fit | 네이버 블로그 포스팅용 정보 이미지, 인스타그램 피드 캐러셀, 꿀팁·정리 콘텐츠. 보는 사람은 블로그 독자와 팔로워 |
| Reusable Intent | 첫 장에서 멈추게 하고, 한 장에 정보 하나씩 쉽게 읽히게 한 뒤, 공감·이웃 추가(인스타는 저장·팔로우)로 이어지게 한다 |
| Sources | 2026 트렌드 리서치(클린 미니멀, 포인트 색 하나)와 사용자 요청 "더 깔끔하고 포인트 색상만", 네이버 블로그 우선 사용, 2026-12-06 |

## II. Communication Method

- **Preferred Mode**: instructional
- **Argument Flow**: 1장 훅 표지 → 2~N장 정보 하나씩(큰 번호) → 요약 체크리스트 → 마지막 장 행동 유도. 보통 5~8장.
- **Page Message Discipline**: 한 장에 정보 하나, 본문은 3줄 이내. 훅 제목은 3줄 이내에서 핵심 단어 하나만 포인트색.
- **Claim Discipline**: 수치·제도·일정 정보는 출처와 기준일을 마지막 장이나 블로그 본문에 적는다.

## III. Page Role Vocabulary

| Role | Communication Job | Evidence Obligation | Composition Tendency |
|---|---|---|---|
| 훅 표지 | 스크롤을 멈추게 한다 | 주제, 개수 약속 | 큰 제목 3줄 + 포인트색 원 배지 + 하단 KEEP READING ↓(인스타는 SWIPE →) |
| 정보 카드 | 정보 하나를 전달한다 | 핵심 문장과 이유 | 큰 포인트색 번호 + 제목 + 본문 3줄 + TIP 라벨 |
| 요약 체크리스트 | 저장하게 만든다 | 앞 장 요점 | 원형 체크 3~4행, 마지막 하나만 채움 |
| 행동 유도 | 다음 행동을 이끈다 | 다음 글 예고, 계정 | 검정 반전 + 공감·이웃 추가 버튼(인스타는 저장·팔로우) |

## IV. Evidence & Data Expression

- **Argument Trace**: 모든 본문 페이지는 표지에서 밝힌 주제와 이어지고, 마무리 페이지의 요약으로 돌아온다.
- **Charts**: 차트는 꼭 필요할 때만, 막대 하나에 포인트색.
- **Tables**: 표 대신 체크리스트나 번호 행을 쓴다.
- **Sources**: 인용한 수치와 자료는 출처(기관·저자, 연도)를 같은 페이지 아래나 출처 페이지에 적는다.
- **Native Editability**: 제목, 본문, 숫자, 표는 모두 편집 가능한 텍스트와 네이티브 표로 둔다. 장식만 이미지로 둔다.

## V. Visual System Defaults

- **Preferred Visual Style**: swiss-minimal
- **Composition**: 상단에 페이지 번호와 주제 줄, 넓은 여백, 왼쪽 정렬 큰 글씨. 1:1(1080×1080)이라 블로그 본문과 인스타 피드에 그대로 올린다.
- **Density**: 한 장에 문장 3줄 이내. 글자는 휴대폰에서도 읽히게 크게.
- **Decoration**: 장식을 최소로 한다. 그레인, 도트 패턴, 스티커 그림자는 쓰지 않는다. 원형 배지와 테두리 라벨만.
- **Color Behavior**: 오프화이트와 블랙이 전부이고 포인트 색은 하나만 쓴다. 마지막 장만 검정으로 반전한다. 포인트 색은 계정 색으로 바꿀 수 있다.
- **Typography Character**: 굵고 큰 한글 산세리프 제목과 가벼운 본문. 모든 글자에 맑은 고딕 대체 글꼴을 붙여 윈도우에서도 깨지지 않게 한다.

### Fallback Color Scheme

| Role | HEX | Purpose |
|---|---|---|
| Background | #F6F6F3 | 오프화이트 바탕 |
| Ink | #121212 | 글자, 마지막 장 바탕 |
| Point | #2F5BFF | 핵심 단어, 번호, 배지, 버튼 |
| Muted | #6B6B66 | 본문 보조 글자 |

### Fallback Typography

| Role | Primary | Fallback Tail | Character |
|---|---|---|---|
| Heading | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 굵은 한글 산세리프 |
| Body | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 읽기 쉬운 본문 |
| Number | Montserrat | Pretendard, 'Malgun Gothic', sans-serif | 큰 숫자와 영문 |

## VI. Image & Icon Direction

- **Preferred Image Rendering**: minimalist-swiss
- **Image Usage**: 정보를 증명하는 캡처나 사진만 쓴다. 대부분의 장은 글자만으로 충분하다.
- **Image Treatment**: 둥근 모서리 카드, 글자를 가리지 않게 배치.
- **Icon Treatment**: 체크 원과 화살표 정도만.

## VII. Review Focus
<!-- visual-review-trigger: explicit-user-only -->
> Apply only after the user explicitly activates visual review. It never triggers that stage.

- 포인트 색이 한 가지뿐이다
- 한 장 본문이 3줄 이내다
- 블로그용과 인스타용 행동 유도 문구가 맞게 쓰였다
