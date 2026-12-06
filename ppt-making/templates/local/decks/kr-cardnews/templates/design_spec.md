---
deck_id: kr-cardnews
kind: deck
category: scenario
summary: 네이버 블로그(가끔 인스타그램)에 올리는 1:1 정보 전달형 카드뉴스. 오프화이트와 블랙의 클린 미니멀, 포인트는 코발트 블루 하나, 마지막 장은 검정.
keywords: [카드뉴스, 블로그, 네이버 블로그, 블로그 포스팅, 블로그 이미지, 인스타, 정보 공유, 꿀팁]
primary_color: "#2F5BFF"
canvas_format: moments
canvas_width: 1080
canvas_height: 1080
canvas_viewbox: "0 0 1080 1080"
replication_mode: standard
native_structure_mode: structured
page_count: 5
---

# 정보 전달형 카드뉴스 — Design Specification

## I. Template Overview

| Application context | Definition |
| --- | --- |
| Recurring presentation family | 네이버 블로그 본문 이미지, 정보·꿀팁 카드뉴스, 가끔 인스타그램 캐러셀 |
| Intended audiences and outcomes | 블로그 독자가 첫 장에서 멈추고, 번호 카드로 핵심을 읽고, 체크리스트를 저장하고, 공감·이웃 추가를 누른다 |
| Delivery and reading assumptions | 휴대폰 화면에서 1:1 이미지로 본다. 글자는 크게, 한 장에 한 메시지 |
| Representative narrative/page roles | 훅 표지, 정보 카드, 큰 번호 카드(필요한 만큼 반복), 체크리스트, 마지막 장(검정, 행동 유도) |

- 사용자가 고른 "클린 미니멀, 포인트 색 하나" 방향(2026-12-05 확정 미리보기 `.Q`)을 따른다. 그레인·도트·스티커 그림자는 쓰지 않는다.
- Master 하나(`kr_cardnews_master`, 오프화이트). 마지막 장만 Layout 배경을 검정으로 바꾼다.
- 번호 카드(`03_info_card_numbered.svg`)는 내용 수만큼 복제해 01, 02, 03…으로 쓴다. 위쪽 `02 / 05` 같은 장 번호도 함께 고친다.

## II. Color Scheme

| Role | Color | Application |
| --- | --- | --- |
| Off-white | #F6F6F3 | 바탕 |
| Ink | #121212 | 글자, 선, 마지막 장 바탕 |
| Cobalt | #2F5BFF | 유일한 포인트: 훅 단어, 숫자 배지, 큰 번호, 마지막 체크, 이웃 추가 버튼 |
| Soft cobalt | #7F9BFF | 검정 바탕 위 강조 단어 |
| Body gray | #6B6B66 | 본문 |
| Muted | #8A8A84 | 아래쪽 안내 문구 |
| Rule | #DCDCD7 | 체크리스트 구분선 |

## III. Typography

| Role | Font stack | Application |
| --- | --- | --- |
| 한글 제목·본문 | `'Malgun Gothic', Arial, sans-serif` | 훅 문구, 제목, 본문(3줄까지) |
| 숫자·영문 | `Arial, 'Malgun Gothic', sans-serif` | 큰 번호, 장 번호, KEEP READING |

## IV. Signature Design Elements

- 위쪽 왼쪽에 장 번호(`02 / 05`, 표지는 `VOL.12`), 오른쪽에 주제.
- 훅 문구는 3줄, 가운데 한 단어만 코발트. 오른쪽에 숫자 원 배지.
- 체크리스트는 빈 원 체크, 마지막 줄만 코발트로 채운다.
- 블로그 기본 문구: 표지 `KEEP READING ↓`, 마지막 장 `공감` · `이웃 추가`.
- 인스타그램용으로 바꿀 때: `KEEP READING ↓` → `SWIPE →`, `공감` → `저장`, `이웃 추가` → `팔로우`, 아래 `@your_id`는 계정명으로.

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Visual character | Reusable slots |
| --- | --- | --- | --- | --- | --- |
| `01_hook_cover.svg` | KR Cardnews | hook | Hook Cover | 큰 3줄 훅(한 단어 코발트), 숫자 원 배지 | 장 번호, 주제, 훅 문구, 배지 숫자·단위, 계정, 넘김 안내 |
| `02_info_card.svg` | KR Cardnews | info | Info Card | 코발트 막대 라벨, 2줄 제목, 선, 3줄 본문 | 장 번호, 주제, 라벨, 제목, 본문, 계정, 넘김 안내 |
| `03_info_card_numbered.svg` | KR Cardnews | numbered | Numbered Card | 코발트 큰 번호, 2줄 제목, 3줄 본문, 테두리 TIP | 장 번호, 주제, 번호, 제목, 본문, TIP |
| `04_checklist.svg` | KR Cardnews | checklist | Checklist | 원형 체크 3줄, 마지막만 채움 | 장 번호, 주제, 제목, 항목 3개, 안내 |
| `05_summary_cta.svg` | KR Cardnews | cta | Summary and CTA | 검정 바탕 큰 문장, 공감·이웃 추가 버튼 | 장 번호, 주제, 문장(2줄), 버튼 2개, 다음 글 안내 |

## VI. Assets

이미지 파일 없음. 모든 장식은 PowerPoint 도형이다.
