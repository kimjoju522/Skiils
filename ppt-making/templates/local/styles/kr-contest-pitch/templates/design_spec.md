---
style_id: kr-contest-pitch
kind: style
summary: 공모전·아이디어 제안을 심사위원 앞에서 문제→해결→실행→효과로 설득하는 한국어 발표 방법과 흑백 미니멀 기본값.
keywords: [공모전, 제안발표, 피칭, 아이디어, 심사]
---

# 공모전·제안 발표 — Style Specification

> Method and design defaults only. No project communication contract, brand identity, page structure, or SVG prototypes.

## I. Style Overview

| Property | Value |
|---|---|
| Style Name | 공모전·제안 발표 |
| Best Fit | 공모전 본선·예선 발표, 아이디어 제안, 창업 피칭, 기획안 발표. 보는 사람은 심사위원 |
| Reusable Intent | 심사위원이 짧은 시간 안에 문제의 크기, 해결 아이디어의 차별점, 실행 가능성을 기억하게 한다 |
| Sources | 사용자 제공 레퍼런스 9번(흑백 미니멀 제안서, 빨강 화살표·라임 포인트), 2026-12-05 |

## II. Communication Method

- **Preferred Mode**: narrative
- **Argument Flow**: 표지 → 목차 → 문제 정의(숫자로 보는 문제) → 원인·인사이트 → 해결 아이디어 → 차별점(3단 비교) → 실행 로드맵 → 기대 효과(숫자) → 마무리·Q&A.
- **Page Message Discipline**: 한 장에 주장 하나. 제목은 짧고 단정하게. 숫자 행은 3개, 그중 결정적인 하나만 검정 띠로 뒤집는다.
- **Claim Discipline**: 문제 숫자에는 출처와 연도를 단다. 효과는 추정임을 밝히고 계산 근거를 한 줄로 남긴다.

## III. Page Role Vocabulary

| Role | Communication Job | Evidence Obligation | Composition Tendency |
|---|---|---|---|
| 표지 | 제안 이름과 팀을 각인한다 | 공모전명, 제안명, 팀명 | 왼쪽 큰 제목 + 오른쪽 검정 이미지 카드 + 빨강 ▶▶ |
| 목차 | 발표 순서를 보인다 | 섹션 4~5개 | 검정 페이지, 왼쪽 이미지 카드 + 오른쪽 번호 목록 |
| 숫자로 보는 문제 | 문제의 크기를 증명한다 | 출처 있는 수치 3개 | 큰 숫자 행 + 사진 카드, 결정적 행 하나 반전 |
| 3단 비교 | 차별점을 비교한다 | 기존 방식과 우리 방식 | 3단 카드, 가운데 검정 |
| 로드맵 | 실행 가능성을 보인다 | 단계, 기간, 담당 | 가로 단계 선 + 원형 마커 |
| 기대 효과 | 결과를 수치로 약속한다 | 추정 근거 | 반원 차트 또는 큰 숫자 |
| 마무리 | 감사와 Q&A를 연다 | 팀 연락처 | 검정 페이지 + 큰 인사 + 라임 Q&A 배지 |

## IV. Evidence & Data Expression

- **Argument Trace**: 모든 본문 페이지는 표지에서 밝힌 주제와 이어지고, 마무리 페이지의 요약으로 돌아온다.
- **Charts**: 반원·막대 차트는 흑백으로 그리고 핵심 값만 라임이나 빨강으로 표시한다.
- **Tables**: 비교표는 2~3열로 짧게, 우리 방식 열만 반전한다.
- **Sources**: 인용한 수치와 자료는 출처(기관·저자, 연도)를 같은 페이지 아래나 출처 페이지에 적는다.
- **Native Editability**: 제목, 본문, 숫자, 표는 모두 편집 가능한 텍스트와 네이티브 표로 둔다. 장식만 이미지로 둔다.

## V. Visual System Defaults

- **Preferred Visual Style**: swiss-minimal
- **Composition**: 오프화이트 페이지와 검정 페이지를 번갈아 써서 리듬을 만든다. 넓은 여백, 왼쪽 정렬 큰 제목.
- **Density**: 한 장에 숫자 3개 또는 카드 3개까지.
- **Decoration**: 빨강 ▶▶ 화살표, 라임 원형 화살표, 흑백 추상 사진 카드(미리 만든 PNG), 가는 선과 페이지 번호.
- **Color Behavior**: 흑백이 기본이고 빨강은 방향 표시, 라임은 강조 배지에만 쓴다.
- **Typography Character**: 굵고 큰 한글 산세리프 제목과 가벼운 본문. 모든 글자에 맑은 고딕 대체 글꼴을 붙여 윈도우에서도 깨지지 않게 한다.

### Fallback Color Scheme

| Role | HEX | Purpose |
|---|---|---|
| Background | #F7F7F5 | 오프화이트 페이지 |
| Ink | #0E0E0F | 글자, 검정 페이지 |
| Arrow | #F2462E | ▶▶ 방향 표시 |
| Accent | #D8F24A | 배지, 원형 화살표 |
| Muted | #8A8A8A | 보조 글자 |

### Fallback Typography

| Role | Primary | Fallback Tail | Character |
|---|---|---|---|
| Heading | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 굵은 한글 산세리프 |
| Body | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 읽기 쉬운 본문 |
| Number | Montserrat | Pretendard, 'Malgun Gothic', sans-serif | 큰 숫자와 영문 |

## VI. Image & Icon Direction

- **Preferred Image Rendering**: minimalist-swiss
- **Image Usage**: 흑백 추상 사진이나 도형 카드를 분위기용으로, 실제 사례 사진은 근거용으로 쓴다.
- **Image Treatment**: 둥근 모서리 카드, 흑백 처리. 사진 위 글자는 넣지 않는다.
- **Icon Treatment**: 가는 선 아이콘만 쓴다.

## VII. Review Focus
<!-- visual-review-trigger: explicit-user-only -->
> Apply only after the user explicitly activates visual review. It never triggers that stage.

- 오프화이트·검정 페이지 교대가 지켜졌다
- 빨강과 라임이 작은 표시에만 쓰였다
- 문제 숫자에 출처가 있다
