---
style_id: kr-portfolio
kind: style
summary: 면접·자기소개·포트폴리오 발표에서 나와 대표 프로젝트를 역할·과정·성과로 보여 주는 한국어 방법과 코발트 미니멀 기본값.
keywords: [포트폴리오, 자기소개, 면접, 프로젝트, 이력]
---

# 자기소개·포트폴리오 — Style Specification

> Method and design defaults only. No project communication contract, brand identity, page structure, or SVG prototypes.

## I. Style Overview

| Property | Value |
|---|---|
| Style Name | 자기소개·포트폴리오 |
| Best Fit | 면접 PT, 자기소개 발표, 포트폴리오 제출용 PPT, 대외활동 지원 면접. 보는 사람은 면접관, 채용 담당자 |
| Reusable Intent | 내가 어떤 사람인지 한 줄로 기억되게 하고, 대표 프로젝트로 역량을 증명한다 |
| Sources | 사용자 제공 레퍼런스 1번(블루 일러스트 포트폴리오)과 7번(minimal), 2026-12-05 |

## II. Communication Method

- **Preferred Mode**: showcase
- **Argument Flow**: 표지(PORTFOLIO + 이름·연락처) → 목차 → 나를 한 줄로(소개·키워드) → 역량·툴 → 프로젝트 1~3(이미지 + 역할·과정·성과) → 프로젝트 모음 → 마무리.
- **Page Message Discipline**: 프로젝트 한 장에 하나. 성과 숫자 하나를 가장 크게 둔다.
- **Claim Discipline**: 내 역할과 팀 전체 결과를 구분해서 쓴다. 성과는 기간과 기준을 붙인다.

## III. Page Role Vocabulary

| Role | Communication Job | Evidence Obligation | Composition Tendency |
|---|---|---|---|
| 표지 | 이름과 분야를 각인한다 | 이름, 지원 분야, 연락처 | 큰 영문 제목 + 코발트 3D 도형 |
| 목차 | 구성을 보인다 | 섹션 3~4개 | 가는 선 위 번호, 현재 하나 코발트 블록 |
| 자기소개 | 나를 한 줄로 | 키워드 3개, 이력 요약 | 큰 문장 + 가는 선 목록 |
| 프로젝트 상세 | 역량을 증명한다 | 역할, 기간, 도구, 성과 | 왼쪽 큰 이미지 + 오른쪽 정보 행 + 큰 성과 숫자 |
| 프로젝트 모음 | 작업 폭을 보인다 | 프로젝트 이름과 분류 | 3단 이미지 카드 |
| 마무리 | 연락처를 남긴다 | 이메일, 링크 | 큰 영문 인사 + 연락처 |

## IV. Evidence & Data Expression

- **Argument Trace**: 모든 본문 페이지는 표지에서 밝힌 주제와 이어지고, 마무리 페이지의 요약으로 돌아온다.
- **Charts**: 성과는 차트보다 큰 숫자로 보여 준다.
- **Tables**: 역할·기간·도구는 가는 선 정보 행으로 쓴다.
- **Sources**: 인용한 수치와 자료는 출처(기관·저자, 연도)를 같은 페이지 아래나 출처 페이지에 적는다.
- **Native Editability**: 제목, 본문, 숫자, 표는 모두 편집 가능한 텍스트와 네이티브 표로 둔다. 장식만 이미지로 둔다.

## V. Visual System Defaults

- **Preferred Visual Style**: swiss-minimal
- **Composition**: 밝은 회색 바탕, 큰 영문 제목, 가는 구분선, 넓은 여백. 강조 블록은 코발트 직사각형 하나.
- **Density**: 프로젝트 페이지는 이미지 하나 + 정보 3~4행.
- **Decoration**: 코발트 구체·곡면 3D 도형(미리 렌더링한 PNG), 가는 선. 그 밖의 장식은 쓰지 않는다.
- **Color Behavior**: 회색과 검정 글자에 코발트 한 색으로 강조한다.
- **Typography Character**: 굵고 큰 한글 산세리프 제목과 가벼운 본문. 모든 글자에 맑은 고딕 대체 글꼴을 붙여 윈도우에서도 깨지지 않게 한다.

### Fallback Color Scheme

| Role | HEX | Purpose |
|---|---|---|
| Background | #E9E9EB | 라이트그레이 바탕 |
| Ink | #111111 | 제목·본문 |
| Primary | #1846C7 | 강조 블록, 성과 숫자 |
| Muted | #6B6B70 | 보조 글자 |

### Fallback Typography

| Role | Primary | Fallback Tail | Character |
|---|---|---|---|
| Heading | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 굵은 한글 산세리프 |
| Body | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 읽기 쉬운 본문 |
| Number | Montserrat | Pretendard, 'Malgun Gothic', sans-serif | 큰 숫자와 영문 |

## VI. Image & Icon Direction

- **Preferred Image Rendering**: 3d-isometric
- **Image Usage**: 작업물 이미지가 중심이다. 실제 결과물 캡처나 사진을 크게 쓴다.
- **Image Treatment**: 직각 또는 살짝 둥근 카드, 이미지 위 글자 없음.
- **Icon Treatment**: 툴 로고 대신 텍스트 라벨을 쓴다.

## VII. Review Focus
<!-- visual-review-trigger: explicit-user-only -->
> Apply only after the user explicitly activates visual review. It never triggers that stage.

- 내 역할이 분명히 적혀 있다
- 성과 숫자에 기준이 있다
- 코발트 외 강조색이 없다
