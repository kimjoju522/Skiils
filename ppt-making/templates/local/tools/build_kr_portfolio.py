# Source generator for the kr-portfolio SVG roster. Run from repo root.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Page, write, KR, NUM

ID = "kr-portfolio"
BG, INK, COB, MUT, MUT2, RULE = "#E9E9EB", "#121318", "#1846C7", "#55585F", "#6E7079", "#B5B6BA"

GRADS = [
    '<linearGradient id="g-cb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6F8CF0"/><stop offset="0.55" stop-color="#2D52D6"/><stop offset="1" stop-color="#1B3FBE"/></linearGradient>',
    '<radialGradient id="g-ci" cx="0.5" cy="0.5" r="0.6"><stop offset="0" stop-color="#F2F4FA"/><stop offset="0.7" stop-color="#D3DBF2"/><stop offset="1" stop-color="#AFBEEB"/></radialGradient>',
    '<radialGradient id="g-cs" cx="0.38" cy="0.32" r="0.7"><stop offset="0" stop-color="#FFFFFF"/><stop offset="0.45" stop-color="#C9D3F6"/><stop offset="1" stop-color="#2346C9"/></radialGradient>',
    '<radialGradient id="g-soft" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#F6F6F8"/><stop offset="1" stop-color="#E9E9EB"/></radialGradient>',
]


def page(layout, name, dark=False):
    p = Page("kr_portfolio_master", "KR Portfolio", layout, name, BG)
    for g in GRADS:
        p.gradient(g)
    if dark:
        p.layout_background(COB)
    return p


def shapes(p, id, tx, ty, s):
    """Glossy cobalt 3D cluster (ring + wedge + sphere) drawn as native gradient shapes."""
    base = f"translate({tx} {ty}) scale({s})"
    rot = base + " rotate(-28 200 200)"
    p.path(f"{id}-wedge", "M60,180 Q200,20 360,120 L250,250 Z", fill="url(#g-cb)", transform=rot)
    p.ellipse(f"{id}-ring", 300, 130, 92, 58, "url(#g-cb)", transform=rot)
    p.ellipse(f"{id}-hole", 305, 128, 74, 44, "url(#g-ci)", transform=rot)
    p.path(f"{id}-block", "M30,250 Q60,190 120,215 L140,330 Q60,350 30,300 Z", fill="url(#g-cb)", transform=base)
    p.circle(f"{id}-sphere", 205, 268, 42, "url(#g-cs)", transform=base)


def head(p, en, kr, size=69, rule_y=256):
    p.slot("head-en", "title", "70 70 700 90", 77, 150, en, size, INK, weight=700, font=NUM, ls=-2)
    kx = round(77 + len(en) * size * 0.56 + 24)
    p.slot("head-kr", "subtitle", f"{kx} 128 300 30", kx, 150, f"／ {kr}", 19, MUT)
    p.line("head-rule", 0, rule_y, 1280, rule_y, RULE, 1.5)


def foot(p, n, c=MUT2):
    p.slot("foot-name", "footer", "77 668 500 22", 77, 684, "KIM OO · PORTFOLIO", 13, c, weight=700, font=NUM, ls="1.5")
    p.slot("foot-page", "slide-number", "1003 668 200 22", 1203, 684, f"{n:02d}", 13, c, weight=700, anchor="end", font=NUM, ls="1.5")


pages = {}

# 01 cover
p = page("cover", "Cover")
shapes(p, "cover-shape", -38, 38, 1.344)
p.slot("cover-years", "body", "1003 120 200 120", 1203, 165, ["2024", ("／", {"font-weight": "400", "fill": "#777777"}), "2026"], 24, INK, weight=700, anchor="end", lh=44, font=NUM)
p.slot("cover-title", "title", "520 320 690 115", 1208, 421, "PORTFOLIO", 113, INK, weight=700, anchor="end", font=NUM, ls=-3)
p.line("cover-rule", 538, 471, 1203, 471, MUT, 1.5)
p.slot("cover-contact", "body", "538 480 330 64", 538, 503, ["연락처 · 010-0000-0000", "이메일 · name@email.com"], 17, "#4C505A", lh=29)
p.slot("cover-role", "subtitle", "873 480 330 64", 1203, 503, ["지원 직무 · 브랜드 마케터", "대외활동 6회 · 공모전 수상 2회"], 17, "#4C505A", anchor="end", lh=29)
pages["01_cover.svg"] = p

# 02 contents
p = page("contents", "Contents")
p.circle("toc-soft", 1235, 590, 218, "url(#g-soft)")
head(p, "Contents", "목차")
p.rect("toc-block", 307, 218, 218, 397, COB)
items = [("01", "브랜드 마케팅", "/ marketing", ["SNS 캠페인 기획", "콘텐츠 제작"]),
         ("02", "공모전·대외활동", "/ activities", ["수상작 2건", "서포터즈 3기"]),
         ("03", "역량과 툴", "/ skills", ["데이터 분석", "디자인 툴"])]
for k, (n, t, en, d) in enumerate(items):
    x = [335, 589, 896][k]
    top = 246 if k == 0 else 282
    on = k == 0
    p.slot(f"toc-num-{k+1}", "body", f"{x} {top} 200 56", x, top + 48, n, 51, "#FFFFFF" if on else INK, weight=700, font=NUM)
    p.slot(f"toc-name-{k+1}", "body", f"{x} {top+86} 230 32", x, top + 110, t, 23, "#FFFFFF" if on else INK, weight=700)
    p.slot(f"toc-en-{k+1}", "body", f"{x} {top+118} 200 20", x, top + 132, en, 13, "#C5D1F5" if on else MUT2, font=NUM)
    p.slot(f"toc-desc-{k+1}", "body", f"{x} {top+150} 200 50", x, top + 168, d, 14, "#E6ECFB" if on else MUT2, lh=24)
foot(p, 2)
pages["02_contents.svg"] = p

# 03 about
p = page("about", "About Me")
head(p, "About", "소개", rule_y=210)
p.image("about-photo", "pf_portrait.png", 77, 250, 300, 400)
p.slot("about-name", "body", "430 250 360 56", 430, 296, "김OO", 44, INK, weight=700, ls=-1.5)
p.slot("about-role", "body", "430 316 360 26", 432, 336, "BRAND MARKETER", 15, COB, weight=700, font=NUM, ls="1.5")
p.slot("about-intro", "body", "430 370 360 140", 432, 392,
       ["숫자로 말하는 마케터가 되고 싶어요.", "대외활동 6번 동안 콘텐츠를 만들고", "반응을 기록하고, 다시 고쳐 왔어요."], 17, MUT, lh=30)
p.slot("exp-label", "body", "840 250 363 24", 840, 268, "EXPERIENCE", 14, COB, weight=700, font=NUM, ls="1.5")
exps = [("2026", "OO기업 대학생 서포터즈 12기"), ("2025", "청년 아이디어 공모전 최우수상"), ("2025", "교내 마케팅 학회 회장"), ("2024", "브랜드 SNS 운영 인턴")]
for k, (y, t) in enumerate(exps):
    yy = 290 + k * 64
    p.line(f"exp-rule-{k+1}", 840, yy, 1203, yy, RULE, 1.5)
    p.slot(f"exp-year-{k+1}", "body", f"840 {yy+16} 80 28", 840, yy + 39, y, 17, INK, weight=700, font=NUM)
    p.slot(f"exp-text-{k+1}", "body", f"920 {yy+16} 283 28", 920, yy + 39, t, 17, INK)
p.line("exp-rule-end", 840, 546, 1203, 546, RULE, 1.5)
foot(p, 3)
pages["03_about.svg"] = p

# 04 project detail
p = page("project", "Project Detail")
p.image("proj-hero", "pf_hero.png", 77, 90, 563, 540)
p.slot("proj-tag", "body", "704 90 400 26", 704, 110, "PROJECT 01", 18, COB, weight=700, font=NUM, ls="1.5")
p.slot("proj-title", "title", "700 130 500 110", 704, 178, ["로컬 카페 리브랜딩", "SNS 캠페인"], 40, INK, weight=700, lh=50, ls=-1.5)
rows = [("역할", "기획 · 카피 · 성과 분석"), ("기간", "2025.03 – 2025.06"), ("도구", "Figma · Canva · GA4")]
for k, (lab, val) in enumerate(rows):
    y = 282 + k * 50
    p.line(f"proj-rule-{k+1}", 704, y, 1203, y, RULE, 1.5)
    p.slot(f"proj-lab-{k+1}", "body", f"704 {y+12} 110 28", 704, y + 32, lab, 16, INK, weight=700)
    p.slot(f"proj-val-{k+1}", "body", f"819 {y+12} 384 28", 819, y + 32, val, 16, MUT)
p.line("proj-rule-end", 704, 432, 1203, 432, RULE, 1.5)
p.slot("proj-big", "body", "700 500 500 84", 704, 576, "+240%", 74, COB, weight=700, font=NUM, ls=-2)
p.slot("proj-cap", "body", "704 596 500 28", 706, 616, "3개월 팔로워 증가율", 16, MUT)
pages["04_project_detail.svg"] = p

# 05 project grid
p = page("projects", "Project Grid")
head(p, "Projects", "주요 작업", size=56, rule_y=218)
grid = [("·01", "카페 리브랜딩", "branding", "pf_tile1.png", "로고·메뉴판·인스타 피드 통일"),
        ("·02", "공모전 수상작", "contest", "pf_tile2.png", "청년 아이디어 공모전 최우수상"),
        ("·03", "서포터즈 콘텐츠", "contents", "pf_tile3.png", "카드뉴스 24편 · 릴스 8편")]
for k, (n, t, en, img, d) in enumerate(grid):
    x = 77 + k * 373
    p.slot(f"grid-num-{k+1}", "body", f"{x} 258 120 32", x, 284, n, 26, INK, font=NUM)
    p.slot(f"grid-name-{k+1}", "body", f"{x} 298 342 30", x, 322, t, 19, INK, weight=700)
    p.slot(f"grid-en-{k+1}", "body", f"{x} 330 342 20", x, 346, en, 13, COB, font=NUM)
    p.image(f"grid-img-{k+1}", img, x, 364, 342, 205)
    p.slot(f"grid-desc-{k+1}", "body", f"{x} 584 342 26", x, 604, d, 15, MUT)
foot(p, 5)
pages["05_project_grid.svg"] = p

# 06 ending (cobalt)
p = page("closing", "Closing", dark=True)
p.circle("end-sphere", 1060, 230, 150, "url(#g-cs)")
p.circle("end-dot", 870, 380, 34, "url(#g-ci)")
p.slot("end-title", "title", "70 300 900 130", 77, 412, "THANK YOU", 120, "#FFFFFF", weight=700, font=NUM, ls=-4)
p.line("end-rule", 77, 470, 1203, 470, "#FFFFFF", 1.5, stroke_opacity="0.5")
for k, (lab, val) in enumerate([("PHONE", "010-0000-0000"), ("EMAIL", "name@email.com"), ("LINK", "notion.site/portfolio")]):
    x = 77 + k * 380
    p.slot(f"end-lab-{k+1}", "body", f"{x} 496 340 22", x, 512, lab, 13, "#C5D1F5", weight=700, font=NUM, ls="1.5")
    p.slot(f"end-val-{k+1}", "body", f"{x} 526 360 30", x, 550, val, 20, "#FFFFFF", weight=700, font=NUM)
pages["06_ending.svg"] = p

write(ID, pages)
