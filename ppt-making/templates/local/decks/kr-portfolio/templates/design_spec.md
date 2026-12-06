---
deck_id: kr-portfolio
kind: deck
category: scenario
summary: 취업·인턴·대외활동 지원용 자기소개 포트폴리오 한국어 덱. 라이트그레이 바탕, 코발트 블루 포인트, 큰 영문 제목과 광택 3D 도형.
keywords: [포트폴리오, 자기소개, 취업, 면접, 인턴, 지원, 경력]
primary_color: "#1846C7"
canvas_format: ppt169
canvas_width: 1280
canvas_height: 720
canvas_viewbox: "0 0 1280 720"
replication_mode: standard
native_structure_mode: structured
page_count: 6
---

# 자기소개·포트폴리오 — Design Specification

## I. Template Overview

| Application context | Definition |
| --- | --- |
| Recurring presentation family | 취업·인턴 포트폴리오, 면접 자기소개 발표, 대외활동 지원 포트폴리오 |
| Intended audiences and outcomes | 면접관·심사위원이 지원자의 역할과 성과를 숫자와 작업물로 빠르게 확인한다 |
| Delivery and reading assumptions | PDF로 제출해 혼자 읽히는 경우가 많고, 면접장 화면 발표도 한다 |
| Representative narrative/page roles | 표지, 목차, 자기소개+경력, 프로젝트 상세, 프로젝트 모음, 마무리(코발트) |

- 사용자가 고른 코발트 팔레트와 확정 미리보기 `.E`(2026-12-05)를 따른다. 레퍼런스의 문구·사진은 쓰지 않았고 작업물 자리는 새로 만든 그라데이션 이미지다.
- Master 하나(`kr_portfolio_master`, 라이트그레이). 마무리만 Layout 배경을 코발트로 바꾼다.

## II. Color Scheme

| Role | Color | Application |
| --- | --- | --- |
| Light gray | #E9E9EB | 페이지 바탕 |
| Ink | #121318 | 제목, 본문 강조 |
| Cobalt | #1846C7 | 유일한 포인트: 목차 블록, 프로젝트 태그, 큰 성과 숫자, 마무리 바탕 |
| Muted | #55585F | 보조 글자 |
| Muted 2 | #6E7079 | 목차 설명, 바닥글 |
| Rule | #B5B6BA | 얇은 구분선 |

## III. Typography

| Role | Font stack | Application |
| --- | --- | --- |
| 한글 제목·본문 | `'Malgun Gothic', Arial, sans-serif` | 프로젝트 제목, 본문 |
| 영문·숫자 | `Arial, 'Malgun Gothic', sans-serif` | 큰 영문 제목(PORTFOLIO, Contents), 번호, 성과 숫자 |

## IV. Signature Design Elements

- 큰 영문 제목 옆에 `／ 한글 부제`, 아래로 화면 끝까지 닿는 얇은 회색 선.
- 표지와 마무리의 광택 3D 도형(링·쐐기·구)은 그라데이션 도형이라 PowerPoint에서 그대로 편집된다.
- 목차는 첫 항목만 코발트 블록으로 뒤집는다.
- 작업물 이미지(`images/pf_*.png`)는 자리표시다. 실제 작업 캡처로 바꾼다(`make_assets.py kr-portfolio`로 다시 만든다).

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Visual character | Reusable slots |
| --- | --- | --- | --- | --- | --- |
| `01_cover.svg` | KR Portfolio | cover | Cover | 왼쪽 3D 도형, 오른쪽 큰 PORTFOLIO, 선 아래 연락처·직무 | 연도, 제목, 연락처, 직무 |
| `02_contents.svg` | KR Portfolio | contents | Contents | 영문 제목+선, 코발트 블록 1개와 3단 목차 | 제목, 부제, 항목 3개(번호·이름·영문·설명), 바닥글 |
| `03_about.svg` | KR Portfolio | about | About Me | 사진 자리, 이름·직무·소개, 경력 4행 | 제목, 부제, 이름, 직무, 소개, 경력 4행, 바닥글 |
| `04_project_detail.svg` | KR Portfolio | project | Project Detail | 왼쪽 큰 작업 이미지, 오른쪽 정보 표와 큰 성과 숫자 | 태그, 제목(2줄), 표 3행, 성과 숫자, 설명 |
| `05_project_grid.svg` | KR Portfolio | projects | Project Grid | 3단 작업 카드 | 제목, 부제, 카드 3개(번호·이름·영문·설명), 바닥글 |
| `06_ending.svg` | KR Portfolio | closing | Closing | 코발트 바탕 THANK YOU, 연락처 3단, 광택 구 | 제목, 라벨·값 3쌍 |

## VI. Assets

| File | Intended usage |
| --- | --- |
| `images/pf_hero.png` | 프로젝트 상세 큰 이미지 자리 |
| `images/pf_tile1.png` ~ `pf_tile3.png` | 프로젝트 모음 작업 이미지 자리 |
| `images/pf_portrait.png` | 자기소개 사진 자리 |
