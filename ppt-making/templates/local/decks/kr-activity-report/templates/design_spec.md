---
deck_id: kr-activity-report
kind: deck
category: scenario
summary: 대외활동·서포터즈·캠페인 결과를 운영진과 기업 담당자에게 숫자와 근거로 보고하는 한국어 성과 발표 덱. 화이트 유리 카드와 로열 블루, 라임 포인트.
keywords: [대외활동, 성과보고, 서포터즈, KPI, 결과발표]
primary_color: "#2F5BFF"
canvas_format: ppt169
canvas_width: 1280
canvas_height: 720
canvas_viewbox: "0 0 1280 720"
replication_mode: standard
native_structure_mode: structured
page_count: 7
---

# 대외활동 성과 발표 — Design Specification

## I. Template Overview

| Application context | Definition |
| --- | --- |
| Recurring presentation family | 대외활동·서포터즈·기자단·인턴십·캠페인의 중간·최종 결과 보고 |
| Intended audiences and outcomes | 운영진과 기업 담당자가 목표 대비 성과, 그 이유, 다음 계획을 빠르게 이해하고 평가한다 |
| Delivery and reading assumptions | 보고회 화면 발표가 기본이고, 발표 뒤 보고서로 전달된다 |
| Representative narrative/page roles | 표지, 목차, 챕터, KPI 숫자 카드, 차트 + 인사이트, 본문, 마무리 |

- 사용자 제공 레퍼런스 2번(블루 글래스 캠페인 성과 보고서)의 구성과 사용자 제공 팔레트(Ink·Navy·Royal·Lime)를 따른다(2026-12-05~06).
- Master 하나(`kr_activity_master`), 페이지 종류마다 Layout 하나.

## II. Color Scheme

| Role | Color | Application |
| --- | --- | --- |
| Royal blue | #2F5BFF | 숫자, 강조 카드, 활성 탭, 목차 제목 |
| Navy | #0B1A5C | 강조 카드 그라데이션 끝 |
| Ink | #0B0F14 | 제목과 본문 |
| Lime | #D4F53C | 발표자 배지, 최고 기록 배지, 차트 값 라벨 |
| Background | #EEF0FC | 바탕 |
| Muted | #4A5068 | 보조 글자 |
| Glass | #FFFFFF | 반투명 유리 카드(불투명도 0.78, 흰 테두리) |

## III. Typography

| Role | Font stack | Application |
| --- | --- | --- |
| 한글 제목·본문 | `'Malgun Gothic', Arial, sans-serif` | 제목, 본문, 라벨 |
| 숫자·영문 | `Arial, 'Malgun Gothic', sans-serif` | KPI 숫자, Contents, 팀명, 날짜 |

## IV. Signature Design Elements

- 반투명 흰 유리 카드(둥근 모서리 24)와 왼쪽 위 흰 빛, 오른쪽 아래 블루 빛 번짐(미리 렌더링한 PNG `images/glow_tl.png`, `images/glow_br.png`).
- 한 줄 카드 가운데 하나만 로열→네이비 그라데이션으로 채운다.
- 라임은 작은 배지에만 쓴다.
- 본문 페이지 오른쪽 위 섹션 탭(활성 탭 로열 블루), 왼쪽 위 팀 로고 마크와 팀명.
- 표지에 둥근 사각 아이콘 블록 2개(막대 그래프, 사람).

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Visual character | Reusable slots |
| --- | --- | --- | --- | --- | --- |
| `01_cover.svg` | KR Activity | cover | Cover | 큰 유리 패널, 가운데 제목, 아이콘 블록, 라임 발표자 배지 | 팀명, 날짜, 보고회명, 제목, 설명, 발표자 |
| `02_toc.svg` | KR Activity | agenda | Agenda | Contents 제목, 4단 유리 카드(하나 채움) | 제목, 부제, 카드 4개(번호·이름·설명) |
| `03_chapter.svg` | KR Activity | section | Section Header | 유리 패널 가운데 큰 번호와 챕터 제목 | 팀명, 번호, 챕터 제목, 설명 |
| `04_kpi_cards.svg` | KR Activity | kpi | KPI Cards | 섹션 탭, 결과 문장, 3단 숫자 카드(가운데 채움) | 팀명, 라벨, 결과 문장, 카드 3개(배지·숫자·설명) |
| `05_chart_insight.svg` | KR Activity | chart | Chart and Insight | 왼쪽 막대 차트 패널, 오른쪽 인사이트 카드 3개 | 팀명, 제목, 차트 객체, 인사이트 3개 |
| `06_content.svg` | KR Activity | content | Title and Content | 큰 유리 패널 안 본문 | 팀명, 제목, 본문(6줄 안팎) |
| `07_ending.svg` | KR Activity | closing | Closing | 유리 패널 가운데 감사 문장, 라임 Q&A 배지 | 팀명, 감사 문장, 팀 정보, Q&A |

## VI. Assets

| File | Intended usage |
| --- | --- |
| `images/glow_tl.png` | 왼쪽 위 흰 빛 번짐 |
| `images/glow_br.png` | 오른쪽 아래 블루 빛 번짐 |
