---
deck_id: kr-contest-pitch
kind: deck
category: scenario
summary: 공모전·아이디어 제안을 심사위원 앞에서 문제→해결→실행→효과로 설득하는 한국어 발표 덱. 오프화이트·블랙 페이지 교대, 빨강 ▶▶와 라임 포인트의 흑백 미니멀.
keywords: [공모전, 제안발표, 피칭, 아이디어, 심사]
primary_color: "#0E0E0F"
canvas_format: ppt169
canvas_width: 1280
canvas_height: 720
canvas_viewbox: "0 0 1280 720"
replication_mode: standard
native_structure_mode: structured
page_count: 7
---

# 공모전·제안 발표 — Design Specification

## I. Template Overview

| Application context | Definition |
| --- | --- |
| Recurring presentation family | 공모전 예선·본선 발표, 아이디어 제안, 창업 피칭, 기획안 발표 |
| Intended audiences and outcomes | 심사위원이 짧은 시간 안에 문제의 크기, 해결 아이디어의 차별점, 실행 가능성을 기억한다 |
| Delivery and reading assumptions | 본선 무대 발표가 기본이고, 심사 자료로 함께 제출된다 |
| Representative narrative/page roles | 표지, 목차(검정), 숫자로 보는 문제, 3단 비교, 로드맵, 기대 효과, 마무리(검정) |

- 사용자 제공 레퍼런스 9번(흑백 미니멀 제안서)의 구성과 장식 언어를 따른다(2026-12-05). 레퍼런스의 문구·사진은 쓰지 않고 흑백 추상 카드는 새로 그렸다.
- Master 하나(`kr_contest_master`, 오프화이트). 검정 페이지는 Layout 배경으로 바꾼다.

## II. Color Scheme

| Role | Color | Application |
| --- | --- | --- |
| Black | #0E0E0F | 검정 페이지, 강조 행·카드, 제목 |
| Off-white | #F7F7F5 | 밝은 페이지 바탕 |
| Row gray | #EEEEEB | 숫자 행, 비교 카드 |
| Red | #F2462E | ▶▶ 방향 표시 |
| Lime | #D8F24A | 원형 화살표, 배지, 차트 끝점 |
| Muted | #76787E | 보조 글자 |
| Footer gray | #8B8D93 | 페이지 번호, 팀명 |

## III. Typography

| Role | Font stack | Application |
| --- | --- | --- |
| 한글 제목·본문 | `'Malgun Gothic', Arial, sans-serif` | 제목(보통 굵기, 좁은 자간), 본문 |
| 숫자·영문 | `Arial, 'Malgun Gothic', sans-serif` | 큰 숫자, 페이지 번호, 팀명 |

## IV. Signature Design Elements

- 밝은 페이지와 검정 페이지를 번갈아 써서 리듬을 만든다(목차·마무리는 검정).
- 빨강 ▶▶ 두 개짜리 화살표, 라임 원형 화살표 배지, 둥근 모서리 28의 흑백 추상 카드(`images/card_*.png`, `make_assets.py kr-contest-pitch`로 다시 만든다).
- 숫자 행과 3단 카드는 하나만 검정으로 뒤집는다.
- 아래 양쪽 끝에 PAGE 번호와 팀명.

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Visual character | Reusable slots |
| --- | --- | --- | --- | --- | --- |
| `01_cover.svg` | KR Contest | cover | Cover | 왼쪽 큰 제목, 오른쪽 검정 물결 카드, 배지 2개 | 공모전·팀 정보, 제목(2줄), 배지 2개, PAGE, 팀명 |
| `02_toc.svg` | KR Contest | agenda | Agenda | 검정 바탕, 추상 카드 2장, 오른쪽 선 목록 | 제목, 목차 4줄, PAGE, 팀명 |
| `03_problem_numbers.svg` | KR Contest | numbers | Numbers and Photo | 큰 숫자 행 3개(가운데 검정), 오른쪽 세로 카드 | 제목(2줄), 행 3개(숫자·라벨·설명), PAGE, 팀명 |
| `04_three_cards.svg` | KR Contest | compare | Three Cards | 3단 카드, 가운데 검정 + 라임 화살표 | 제목, 카드 3개(태그·제목·설명), PAGE, 팀명 |
| `05_roadmap.svg` | KR Contest | roadmap | Roadmap | 가로 선과 원형 마커 4개, 마지막 라임 | 제목, 단계 4개(기간·이름·설명), PAGE, 팀명 |
| `06_effect.svg` | KR Contest | effect | Big Number and Chart | 왼쪽 큰 숫자, 오른쪽 반원 차트 | 제목, 큰 숫자, 설명, 차트 객체, PAGE, 팀명 |
| `07_ending.svg` | KR Contest | closing | Closing | 검정 바탕 큰 감사 문장, 추상 카드 2장, 라임 Q&A | 감사 문장, 연락처, Q&A, PAGE, 팀명 |

## VI. Assets

| File | Intended usage |
| --- | --- |
| `images/card_waves.png` | 표지 검정 물결 카드 |
| `images/card_rings.png` | 목차 동심원 카드 |
| `images/card_mountain.png` | 목차 산 모양 카드 |
| `images/card_person.png` | 숫자 페이지 세로 인물 실루엣 카드 |
| `images/card_stripes.png` | 마무리 사선 줄무늬 카드 |
| `images/card_swirl.png` | 마무리 소용돌이 카드 |
