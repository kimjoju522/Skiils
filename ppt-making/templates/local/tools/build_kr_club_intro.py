# Source generator for the kr-club-intro SVG roster. Run from repo root.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Page, write, KR, NUM

ID = "kr-club-intro"
BG, INK, RED, MUT, LINE, CARD_LINE = "#F7F7F4", "#141414", "#E03A2F", "#77776F", "#DADAD5", "#E2E2DE"
AV = '<linearGradient id="g-av" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="#E4E4E0"/><stop offset="1" stop-color="#C9C9C4"/></linearGradient>'


def page(layout, name, label, dark=False):
    p = Page("kr_club_master", "KR Club", layout, name, BG)
    if dark:
        p.layout_background(INK)
    c = "#F7F7F4" if dark else INK
    p.line("meta-rule", 64, 76, 1216, 76, c, 1.5)
    p.slot("meta-club", "footer", "64 44 560 26", 64, 62, "PHOTO CLUB 빛담", 16, c, weight=700, font=NUM, ls="1.5")
    p.slot("meta-page", "body", "656 44 560 26", 1216, 62, label, 16, c, weight=700, anchor="end", font=NUM, ls="1.5")
    return p


pages = {}

# 01 cover
p = page("cover", "Cover", "2026 SPRING RECRUITING")
p.image("cover-photo-main", "photo_main.png", 934, 141, 282, 384)
p.image("cover-photo-small", "photo_small.png", 743, 282, 166, 243)
p.circle("cover-badge", 940, 160, 58, RED)
p.slot("cover-badge-text", "body", "890 128 100 64", 940, 156, ["신입", "모집 중"], 19, "#FFFFFF", weight=700, anchor="middle", lh=24)
p.slot("cover-title", "title", "60 190 660 240", 60, 282,
       ["같이 찍자,", ("빛담", {"fill": RED}), ("에서.", {}, "inline")], 104, INK, weight=700, lh=116, ls=-5)
p.slot("cover-sub", "subtitle", "64 450 640 32", 66, 474, "사진 동아리 빛담 · 신입 회원 모집 설명회", 20, MUT, weight=700)
pages["01_cover.svg"] = p

# 02 about
p = page("about", "About", "01 — 소개")
p.slot("about-title", "title", "60 128 640 150", 64, 196, ["사진을 좋아하는", ("사람들의 ", {}), ("작은 모임", {"fill": RED}, "inline")], 54, INK, weight=700, lh=70, ls=-2.5)
p.slot("about-desc", "body", "64 316 560 120", 64, 340,
       ["2019년 학내 사진 소모임으로 시작해", "지금은 매 학기 40명이 함께 찍고, 배우고, 전시해요.", "카메라가 없어도 휴대폰 하나면 충분해요."], 19, MUT, lh=32)
for k, (num, lab) in enumerate([("2019", "처음 시작한 해"), ("42명", "이번 학기 회원"), ("월 2회", "정기 출사·스터디")]):
    y = 150 + k * 140
    p.line(f"about-rule-{k+1}", 720, y, 1216, y, INK if k == 0 else LINE, 1.5)
    p.slot(f"about-num-{k+1}", "body", f"720 {y+18} 300 80", 720, y + 84, num, 64, RED if k == 1 else INK, weight=700, font=NUM, ls=-2)
    p.slot(f"about-lab-{k+1}", "body", f"1016 {y+52} 200 32", 1216, y + 76, lab, 17, MUT, anchor="end")
pages["02_about.svg"] = p

# 03 members
p = page("members", "Members", "02 — 운영진")
p.gradient(AV)
p.slot("mem-title", "title", "60 128 900 80", 64, 186, "우리를 소개해요", 56, INK, weight=700, ls=-2.5)
members = [("회장", "김OO", "출사 기획 · 전체 운영"), ("부회장", "이OO", "신입 교육 · 장비"),
           ("콘텐츠", "박OO", "인스타 · 전시 홍보"), ("총무", "최OO", "회비 · 행사 예산")]
for k, (role, name, desc) in enumerate(members):
    x = 64 + k * 293
    p.rect(f"mem-card-{k+1}", x, 256, 273, 320, "#FFFFFF", rx=18, stroke=CARD_LINE, stroke_width="1.5")
    p.circle(f"mem-av-{k+1}", x + 67, 323, 41, "url(#g-av)")
    p.slot(f"mem-role-{k+1}", "body", f"{x+26} 392 220 26", x + 26, 412, role, 15, RED, weight=700, ls="0.6")
    p.slot(f"mem-name-{k+1}", "body", f"{x+26} 424 220 40", x + 26, 456, name, 28, INK, weight=700, ls=-1)
    p.slot(f"mem-desc-{k+1}", "body", f"{x+26} 476 230 30", x + 26, 498, desc, 15, MUT)
pages["03_members.svg"] = p

# 04 activities
p = page("activities", "Three Activities", "03 — 활동")
p.slot("act-title", "title", "60 128 1000 80", 64, 186, ["한 학기 동안 ", ("이런 걸", {"fill": RED}, "inline"), (" 해요", {}, "inline")], 56, INK, weight=700, ls=-2.5)
acts = [("01", "정기 출사", ["매달 한 번 서울 곳곳으로", "함께 사진 찍으러 가요."]),
        ("02", "사진 스터디", ["구도·보정 기초부터", "필름까지 같이 배워요."]),
        ("03", "연말 전시", ["한 해 동안 찍은 사진으로", "작은 전시를 열어요."])]
for k, (n, h, d) in enumerate(acts):
    x = 64 + k * 397
    hot = k == 1
    p.line(f"act-rule-{k+1}", x, 282, x + 358, 282, RED if hot else INK, 2 if hot else 1.5)
    p.slot(f"act-num-{k+1}", "body", f"{x} 300 200 66", x, 356, n, 54, RED if hot else INK, weight=700, font=NUM, ls=-1.5)
    p.slot(f"act-head-{k+1}", "body", f"{x} 400 340 42", x, 434, h, 28, INK, weight=700, ls=-1)
    p.slot(f"act-desc-{k+1}", "body", f"{x} 456 340 70", x, 478, d, 17, MUT, lh=28)
pages["04_activities.svg"] = p

# 05 photos
p = page("photos", "Photo Gallery", "04 — 기록")
p.slot("photo-title", "title", "60 128 900 80", 64, 186, "지난 학기의 기록", 56, INK, weight=700, ls=-2.5)
for k, (img, cap) in enumerate([("photo_1.png", "3월 · 성수동 출사"), ("photo_2.png", "6월 · 필름 스터디"), ("photo_3.png", "12월 · 연말 전시")]):
    x = 64 + k * 392
    p.image(f"photo-{k+1}", img, x, 236, 368, 360)
    p.circle(f"photo-dot-{k+1}", x + 6, 627, 5, RED if k == 0 else INK)
    p.slot(f"photo-cap-{k+1}", "body", f"{x+18} 612 340 30", x + 20, 633, cap, 17, INK, weight=700)
pages["05_photos.svg"] = p

# 06 recruit
p = page("recruit", "Recruit and QR", "05 — 모집 안내")
p.slot("rec-title", "title", "60 128 620 170", 64, 196, ["지금 바로", ("지원하세요.", {"fill": RED})], 68, INK, weight=700, lh=82, ls=-3)
p.line("rec-top", 64, 358, 653, 358, INK, 1.5)
rows = [("모집 기간", "3.02 – 3.15"), ("대상", "사진에 관심 있는 누구나"), ("회비", "학기당 2만 원")]
for k, (lab, val) in enumerate(rows):
    y = 358 + k * 58
    if k < 2:
        p.line(f"rec-rule-{k+1}", 64, y + 58, 653, y + 58, LINE, 1.5)
    p.slot(f"rec-lab-{k+1}", "body", f"64 {y+14} 200 32", 64, y + 37, lab, 20, MUT)
    p.slot(f"rec-val-{k+1}", "body", f"300 {y+14} 353 32", 653, y + 37, val, 20, INK, weight=700, anchor="end")
p.rect("rec-qr-card", 934, 128, 282, 282, "#FFFFFF", rx=18, stroke=CARD_LINE, stroke_width="1.5")
p.image("rec-qr", "qr_sample.png", 985, 179, 180, 180)
p.rect("rec-btn", 934, 446, 282, 90, INK, rx=45)
p.circle("rec-btn-dot", 1006, 491, 8, RED)
p.slot("rec-btn-text", "body", "1024 472 170 40", 1026, 500, "지원하기 →", 24, "#FFFFFF", weight=700)
p.slot("rec-note", "body", "934 552 282 26", 1075, 572, "QR을 찍으면 지원서로 이동해요", 14, MUT, anchor="middle")
pages["06_recruit.svg"] = p

# 07 ending (dark)
p = page("closing", "Closing", "THANK YOU", dark=True)
p.slot("end-title", "title", "60 170 800 250", 64, 282, ["같이 찍어요,", ("우리 빛담에서.", {"fill": RED})], 92, "#F7F7F4", weight=700, lh=110, ls=-4)
p.line("end-rule", 64, 492, 1216, 492, "#3A3A38", 1.5)
for k, (lab, val) in enumerate([("INSTAGRAM", "@photo.bitdam"), ("CONTACT", "회장 김OO · 010-0000-0000"), ("ROOM", "학생회관 3층 312호")]):
    x = 64 + k * 400
    p.slot(f"end-lab-{k+1}", "body", f"{x} 520 360 24", x, 538, lab, 14, "#9A9A92", weight=700, font=NUM, ls="1.5")
    p.slot(f"end-val-{k+1}", "body", f"{x} 552 380 32", x, 578, val, 20, "#F7F7F4", weight=700)
p.circle("end-dot", 1204, 640, 12, RED)
pages["07_ending.svg"] = p

write(ID, pages)
