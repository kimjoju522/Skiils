---
deck_id: kr-club-intro
kind: deck
category: scenario
summary: 동아리·모임을 신입 회원 앞에서 소개하는 한국어 덱. 오프화이트와 블랙의 클린 미니멀, 포인트는 체리 레드 하나. 소개→운영진→활동→기록→모집 안내→마무리.
keywords: [동아리, 모임, 소모임, 신입, 모집, 설명회, 리크루팅, 학회]
primary_color: "#E03A2F"
canvas_format: ppt169
canvas_width: 1280
canvas_height: 720
canvas_viewbox: "0 0 1280 720"
replication_mode: standard
native_structure_mode: structured
page_count: 7
---

# 동아리·모임 소개 — Design Specification

## I. Template Overview

| Application context | Definition |
| --- | --- |
| Recurring presentation family | 동아리 신입 설명회, 학회·소모임 리크루팅, 모임 소개, 동아리 박람회 발표 |
| Intended audiences and outcomes | 처음 온 신입생이 어떤 모임인지, 누가 운영하는지, 무엇을 하는지, 어떻게 지원하는지 한 번에 안다 |
| Delivery and reading assumptions | 강의실·동아리방 화면 발표가 기본이고, 단톡방·인스타에 이미지로도 공유된다 |
| Representative narrative/page roles | 표지, 소개(숫자 3개), 운영진 카드, 활동 3단, 활동 사진, 모집 안내+QR, 마무리(검정) |

- 사용자가 고른 "클린 미니멀, 포인트 색 하나" 방향(2026-12-05 확정 미리보기 `.K`)을 따른다. 레퍼런스의 문구·사진·로고는 쓰지 않았고 사진 자리는 회색 그라데이션 자리표시 이미지다.
- Master 하나(`kr_club_master`, 오프화이트). 마무리 페이지만 Layout 배경을 검정으로 바꾼다.

## II. Color Scheme

| Role | Color | Application |
| --- | --- | --- |
| Off-white | #F7F7F4 | 페이지 바탕 |
| Ink | #141414 | 제목, 상단 메타 선, 버튼, 마무리 바탕 |
| Cherry red | #E03A2F | 유일한 포인트: 제목 한 단어, 배지, 역할 라벨, 강조 숫자·선 하나 |
| Muted | #77776F | 보조 설명 |
| Rule gray | #DADAD5 | 표 구분선 |
| Card line | #E2E2DE | 흰 카드 테두리 |

## III. Typography

| Role | Font stack | Application |
| --- | --- | --- |
| 한글 제목·본문 | `'Malgun Gothic', Arial, sans-serif` | 굵은 제목(좁은 자간), 본문 |
| 숫자·영문 | `Arial, 'Malgun Gothic', sans-serif` | 큰 숫자, 상단 메타, 라벨 |

## IV. Signature Design Elements

- 모든 페이지 위쪽에 동아리 이름(왼쪽)과 페이지 라벨(오른쪽), 그 아래 얇은 검정 선.
- 빨강은 한 페이지에 한두 군데만 쓴다. 나머지는 흑백.
- 둥근 모서리 18의 사진 자리(`images/photo_*.png`), 얇은 회색 테두리의 흰 운영진 카드, 번호+가는 선 3단, 정보 표+QR+검정 버튼.
- 사진·QR 자리는 Layout 이미지다. 실제 사진과 QR로 바꿔 쓴다(`make_assets.py kr-club-intro`로 자리표시를 다시 만든다).

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Visual character | Reusable slots |
| --- | --- | --- | --- | --- | --- |
| `01_cover.svg` | KR Club | cover | Cover | 왼쪽 큰 제목(한 단어 빨강), 오른쪽 사진 2장, 빨강 원형 배지 | 메타 2개, 제목(2줄), 부제, 배지 문구 |
| `02_about.svg` | KR Club | about | About | 왼쪽 소개 문장, 오른쪽 선으로 나눈 숫자 3개 | 메타, 제목, 설명, 숫자·라벨 3쌍 |
| `03_members.svg` | KR Club | members | Members | 흰 카드 4장, 원형 프로필 자리 | 메타, 제목, 카드 4개(역할·이름·설명) |
| `04_activities.svg` | KR Club | activities | Three Activities | 번호+가는 선 3단, 가운데만 빨강 | 메타, 제목, 단 3개(번호·이름·설명) |
| `05_photos.svg` | KR Club | photos | Photo Gallery | 사진 3장 + 점 캡션 | 메타, 제목, 캡션 3개 |
| `06_recruit.svg` | KR Club | recruit | Recruit and QR | 정보 표 3행, QR 카드, 검정 지원 버튼 | 메타, 제목, 표 3행, 버튼 문구, 안내 |
| `07_ending.svg` | KR Club | closing | Closing | 검정 바탕 큰 문장, 연락처 3단 | 메타, 문장(2줄), 라벨·값 3쌍 |

## VI. Assets

| File | Intended usage |
| --- | --- |
| `images/photo_main.png` | 표지 큰 사진 자리 |
| `images/photo_small.png` | 표지 작은 사진 자리 |
| `images/photo_1.png` ~ `photo_3.png` | 활동 사진 자리 |
| `images/qr_sample.png` | 지원서 QR 자리(장식용 가짜 패턴, 실제 QR로 바꾼다) |
