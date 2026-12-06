---
style_id: kr-class-presentation
kind: style
summary: 학교 수업·조별과제·연구 발표를 교수님과 학우 앞에서 연구질문→방법→결과→결론 순서로 정리하는 공적인 한국어 발표 방법과 네이비 기본값.
keywords: [수업발표, 조별과제, 팀플, 학교, 연구발표]
---

# 학교 수업 발표 — Style Specification

> Method and design defaults only. No project communication contract, brand identity, page structure, or SVG prototypes.

## I. Style Overview

| Property | Value |
|---|---|
| Style Name | 학교 수업 발표 |
| Best Fit | 대학 수업 발표, 조별과제·팀플 발표, 리포트 발표, 세미나, 졸업작품 중간발표. 보는 사람은 교수님과 학우 |
| Reusable Intent | 무엇을 왜 조사했고 어떻게 했으며 무엇을 알게 됐는지를 공적이고 단정한 톤으로 빠짐없이 전달한다 |
| Sources | 사용자 제공 레퍼런스 4번(흐린 그라데이션 연구 발표)과 5번(Student Project), 색은 사용자 선택 A 네이비 공식, 2026-12-05~06 |

## II. Communication Method

- **Preferred Mode**: instructional
- **Argument Flow**: 표지(과목·교수·조원) → 발표 순서 → 연구 목적 → 연구 질문과 가설 → 연구 방법 → 조사 과정 → 결과 → 결론과 느낀 점 → 출처 → 마무리.
- **Page Message Discipline**: 한 장에 한 단계. 제목은 "연구 방법", "결과"처럼 단계 이름으로 쓰고, 핵심 문장은 본문 첫 줄에 둔다.
- **Claim Discipline**: 조사 대상 수, 기간, 방법을 밝힌다. 인용한 자료는 출처 페이지에 모두 적고, 본문에는 짧은 출처 표기를 단다. 개인 의견과 조사 결과를 구분한다.

## III. Page Role Vocabulary

| Role | Communication Job | Evidence Obligation | Composition Tendency |
|---|---|---|---|
| 표지 | 발표 주제와 수업 정보를 알린다 | 과목명, 담당 교수, 조·발표자 | 왼쪽 큰 제목 + 네이비 강조선 + 아래쪽 정보 3줄 |
| 발표 순서 | 전체 흐름을 보인다 | 단계 이름과 번호 | 오른쪽 번호 목록, 번호는 네이비 |
| 챕터 | 단계 전환을 알린다 | 단계 번호와 이름 | 큰 번호 + 제목 + 강조선 |
| 본문 | 한 가지 내용을 설명한다 | 핵심 문장 + 근거 2~3개 | 제목 + 강조선 + 본문 카드 |
| 연구 질문 | 무엇을 알고 싶은지 밝힌다 | 질문과 가설 | 큰 질문 문장 + 가설 카드 2개 |
| 연구 방법·과정 | 어떻게 조사했는지 단계로 보인다 | 대상, 기간, 도구 | 4단 카드, 마지막 하나만 네이비 채움 |
| 결과 | 알게 된 것을 숫자로 보인다 | 핵심 수치와 비교 | 왼쪽 큰 숫자 + 오른쪽 차트 카드 |
| 출처 | 근거를 밝힌다 | 저자, 제목, 연도, 링크 | 번호 목록, 작은 글자 |
| 마무리 | 감사와 질의응답 | 조 이름 | 가운데 정렬 감사 문장 |

## IV. Evidence & Data Expression

- **Argument Trace**: 모든 본문 페이지는 표지에서 밝힌 주제와 이어지고, 마무리 페이지의 요약으로 돌아온다.
- **Charts**: 선·막대 차트는 네이비 한 색으로 그리고 비교 대상은 회색으로 둔다. 축 단위와 조사 기간을 적는다.
- **Tables**: 설문 문항, 비교 항목은 흰 표로 정리하고 머리행만 네이비 글자로 강조한다.
- **Sources**: 인용한 수치와 자료는 출처(기관·저자, 연도)를 같은 페이지 아래나 출처 페이지에 적는다.
- **Native Editability**: 제목, 본문, 숫자, 표는 모두 편집 가능한 텍스트와 네이티브 표로 둔다. 장식만 이미지로 둔다.

## V. Visual System Defaults

- **Preferred Visual Style**: soft-rounded
- **Composition**: 왼쪽 정렬 제목과 그 아래 짧은 강조선이 모든 본문 페이지의 기준점이다. 흰 둥근 카드를 격자로 놓는다.
- **Density**: 본문 카드는 3~4개, 카드 안 글은 2줄 이내.
- **Decoration**: 오른쪽 위나 아래에 아주 옅은 네이비 흐린 렌즈 장식(미리 렌더링한 PNG, 불투명도 0.3~0.5). 그 밖의 장식은 쓰지 않는다.
- **Color Behavior**: 화이트그레이 바탕, 흰 카드, 딥 네이비 하나로 강조한다. 공적인 톤을 지키기 위해 다른 강조색을 더하지 않는다.
- **Typography Character**: 굵고 큰 한글 산세리프 제목과 가벼운 본문. 모든 글자에 맑은 고딕 대체 글꼴을 붙여 윈도우에서도 깨지지 않게 한다.

### Fallback Color Scheme

| Role | HEX | Purpose |
|---|---|---|
| Background | #F1F3F6 | 화이트그레이 바탕 |
| Card | #FFFFFF | 본문 카드 |
| Ink | #16202F | 제목·본문 글자 |
| Primary | #1E3A6B | 강조선, 번호, 차트, 강조 카드 |
| Muted | #5C6575 | 보조 글자 |
| Line | #DFE3EA | 구분선, 격자 |

### Fallback Typography

| Role | Primary | Fallback Tail | Character |
|---|---|---|---|
| Heading | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 굵은 한글 산세리프 |
| Body | Pretendard | 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif | 읽기 쉬운 본문 |
| Number | Montserrat | Pretendard, 'Malgun Gothic', sans-serif | 큰 숫자와 영문 |

## VI. Image & Icon Direction

- **Preferred Image Rendering**: flat
- **Image Usage**: 조사 장면, 설문 화면, 자료 캡처 등 근거가 되는 이미지만 쓴다.
- **Image Treatment**: 흰 카드 안에 넣고 캡션에 출처를 단다.
- **Icon Treatment**: 가는 선 아이콘, 네이비 한 색.

## VII. Review Focus
<!-- visual-review-trigger: explicit-user-only -->
> Apply only after the user explicitly activates visual review. It never triggers that stage.

- 모든 본문 제목 아래 강조선 위치가 같다
- 네이비 외 강조색이 없다
- 출처 페이지가 있다
