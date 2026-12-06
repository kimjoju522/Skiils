---
deck_id: kr-class-presentation
kind: deck
category: scenario
summary: 학교 수업·조별과제·연구 발표를 교수님과 학우 앞에서 연구질문→방법→결과→결론으로 단정하게 전달하는 한국어 발표 덱. 화이트그레이와 딥 네이비의 공적인 톤.
keywords: [수업발표, 조별과제, 팀플, 학교, 연구발표]
primary_color: "#1E3A6B"
canvas_format: ppt169
canvas_width: 1280
canvas_height: 720
canvas_viewbox: "0 0 1280 720"
replication_mode: standard
native_structure_mode: structured
page_count: 8
---

# 학교 수업 발표 — Design Specification

## I. Template Overview

| Application context | Definition |
| --- | --- |
| Recurring presentation family | 대학 수업 발표, 조별과제·팀플 발표, 리포트·연구 발표, 세미나, 졸업작품 중간발표 |
| Intended audiences and outcomes | 교수님과 학우가 무엇을 왜 조사했고, 어떻게 했으며, 무엇을 알게 됐는지 빠짐없이 이해하고 평가할 수 있게 한다 |
| Delivery and reading assumptions | 강의실 화면에서 발표하고, 발표 뒤 자료로 제출·공유된다. 혼자 읽어도 흐름이 이어지도록 페이지 제목과 핵심 문장을 남긴다 |
| Representative narrative/page roles | 표지, 발표 순서, 챕터, 결과(숫자 + 차트), 연구 질문과 가설, 단계 카드, 출처, 마무리. 실제로 어떤 페이지를 몇 번 쓸지는 생성 단계에서 정한다 |

- 사용자 제공 레퍼런스 4번(흐린 그라데이션 연구 발표)과 5번(Student Project)의 구성을 따르고, 색은 사용자가 고른 공적인 네이비 톤으로 바꿨다(2026-12-06).
- Master는 하나(`kr_class_master`, 화이트그레이 바탕)이고, 페이지 종류마다 Layout 하나를 둔다.

## II. Color Scheme

| Role | Color | Application |
| --- | --- | --- |
| Primary navy | #1E3A6B | 제목 아래 강조선, 번호, 차트 선, 강조 카드 하나 |
| Background | #F1F3F6 | 모든 페이지 바탕 |
| Card | #FFFFFF | 본문 카드, 차트 카드 |
| Ink | #16202F | 제목과 본문 글자 |
| Muted | #5C6575 | 보조 글자, 수업 정보, 페이지 번호 |
| Line | #DFE3EA | 차트 격자, 구분선 |
| Soft navy | #AFC2E3 | 강조 카드 위 번호 |

## III. Typography

| Role | Font stack | Application |
| --- | --- | --- |
| 한글 제목·본문 | `'Malgun Gothic', 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif` | 제목, 본문, 목차, 출처 |
| 숫자·영문 | `Arial, 'Malgun Gothic', sans-serif` | 큰 숫자, 번호, 페이지 번호 |

PPTX에 맑은 고딕이 들어가서 윈도우 PC에서도 그대로 열린다. 맥에서는 애플 SD 산돌고딕 Neo로 보인다. 제목 40~72px 굵게, 본문 17~24px.

## IV. Signature Design Elements

- 표지 제목은 2줄이다. 줄당 10자까지는 62px, 제목이 20자를 넘으면(30자 안팎) 42px·줄 간격 58로 줄여 2줄에 맞춘다(샘플 검증 2026-12-06).
- 모든 본문 페이지는 왼쪽 위 제목 + 그 아래 64×4px 딥 네이비 강조선을 같은 자리에 둔다.
- 흰 둥근 카드(`rx` 14)를 격자로 놓고, 한 페이지에서 강조 카드는 하나만 딥 네이비로 채운다.
- 오른쪽 위나 아래에 아주 옅은 네이비 흐린 렌즈 장식(`images/lens_cover.png`, `images/lens_corner.png`, `templates/local/tools/make_assets.py`로 다시 만들 수 있음). PPTX는 실시간 블러를 지원하지 않아 미리 렌더링한 PNG로 둔다.
- 본문 페이지 아래에 과목·조 이름 꼬리말과 페이지 번호를 둔다.

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Visual character | Reusable slots |
| --- | --- | --- | --- | --- | --- |
| `01_cover.svg` | KR Class | cover | Cover | 왼쪽 큰 두 줄 제목, 강조선, 오른쪽 흐린 렌즈 | 제목(2줄), 부제, 수업 정보(3줄) |
| `02_toc.svg` | KR Class | agenda | Agenda | 왼쪽 제목, 오른쪽 7줄 목차와 네이비 번호 | 제목, 목차 항목, 번호 |
| `03_chapter.svg` | KR Class | section | Section Header | 큰 네이비 번호와 챕터 제목 | 번호, 챕터 제목, 설명 |
| `04_content.svg` | KR Class | content | Title and Content | 왼쪽 큰 숫자와 설명, 오른쪽 흰 차트 카드 | 제목, 큰 숫자, 설명(4줄), 차트·이미지 객체, 꼬리말, 페이지 번호 |
| `05_research_question.svg` | KR Class | question | Research Question | 큰 질문 문장과 가설 카드 2개 | 제목, 질문(2줄), 가설 2개, 꼬리말, 페이지 번호 |
| `06_process_steps.svg` | KR Class | process | Process Steps | 4단 카드, 마지막 카드만 네이비 | 제목, 단계 4개(번호·이름·설명 2줄), 꼬리말, 페이지 번호 |
| `07_sources.svg` | KR Class | sources | Sources | 흰 카드 안 번호 매긴 출처 목록 | 제목, 출처 목록(최대 7줄), 꼬리말, 페이지 번호 |
| `08_ending.svg` | KR Class | closing | Closing | 큰 감사 문장, 강조선, 흐린 렌즈 | 감사 문장, 질문 안내, 조 정보 |

## VI. Assets

| File | Intended usage |
| --- | --- |
| `images/lens_cover.png` | 표지·챕터·마무리 오른쪽 흐린 네이비 렌즈 |
| `images/lens_corner.png` | 본문 페이지 모서리의 작은 흐린 렌즈 |
