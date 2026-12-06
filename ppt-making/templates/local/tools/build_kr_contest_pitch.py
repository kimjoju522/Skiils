# Source generator for the kr-contest-pitch SVG roster. Run from repo root.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Page, write, KR, NUM

ID = "kr-contest-pitch"
LIGHT, DARK, RED, LIME, MUT, MUT2 = "#F7F7F5", "#0E0E0F", "#F2462E", "#D8F24A", "#76787E", "#8B8D93"


def page(layout, name, dark=False, num="1"):
    p = Page("kr_contest_master", "KR Contest", layout, name, LIGHT)
    if dark:
        p.layout_background(DARK)
    p._dark = dark
    return p


def ff(p, id, x, y, s=16):
    for k in range(2):
        ox = x + k * (s + 2)
        p.path(f"{id}-{k}", f"M{ox},{y} L{ox+s},{y+s/2+1} L{ox},{y+s+2} Z", fill=RED)


def lime(p, id, cx, cy, r=24, arrow="↘", white=False):
    if white:
        p.circle(id, cx, cy, r, "#FFFFFF", stroke="#DDDDDD", stroke_width="2")
    else:
        p.circle(id, cx, cy, r, LIME)
    p.label(id + "-a", cx, cy + r * 0.38, arrow, round(r * 1.05), DARK, weight=700, anchor="middle", font=NUM)


def foot(p, page_no, right=1236):
    c = "#6C6E74" if p._dark else MUT2
    p.slot("foot-page", "slide-number", "44 682 200 22", 44, 698, f"PAGE {page_no}", 13, c, font=NUM, ls="1")
    p.slot("foot-team", "footer", f"{right-300} 682 300 22", right, 698, "LOCALIST", 13, c, anchor="end", font=NUM, ls="1")


def pill(p, id, x, y, text, fill, color=DARK, w=None):
    w = w or 30 + len(text) * 15
    p.rect(id, x, y, w, 36, fill, rx=18)
    p.slot(id, "body", f"{x} {y} {w} 36", x + w / 2, y + 24, text, 15, color, weight=700, anchor="middle")
    return w


pages = {}
# 01 cover
p = page("cover", "Cover")
p.image("cover-card", "card_waves.png", 858, 51, 371, 618)
lime(p, "cover-arrow", 873, 138, white=True)
ff(p, "cover-ff", 1150, 600)
p.slot("cover-meta", "subtitle", "58 58 560 50", 58, 76,
       [("2026 청년 아이디어 공모전", {"fill": "#111111", "font-weight": "700"}), "본선 발표 자료 · 팀 로컬리스트"], 15, "#55575D", lh=24)
p.slot("cover-title", "title", "54 250 760 250", 54, 352, ["로컬 브랜딩", "제안."], 110, "#111111", weight=400, lh=118, ls=-6)
w = pill(p, "cover-by", 58, 563, "By. 팀 로컬리스트", "#E6E6E3", w=170)
pill(p, "cover-tag", 58 + w + 10, 563, "본선 진출", LIME, w=110)
foot(p, 1, right=819)
pages["01_cover.svg"] = p

# 02 toc (dark)
p = page("agenda", "Agenda", dark=True)
ff(p, "toc-ff", 51, 58)
p.image("toc-card-1", "card_rings.png", 51, 218, 230, 294)
p.image("toc-card-2", "card_mountain.png", 301, 218, 230, 294)
lime(p, "toc-arrow", 57, 446)
for k in range(4):
    p.line(f"toc-rule-{k}", 640, 262 + k * 66, 1222, 262 + k * 66, "#333333", 1.5)
p.slot("toc-title", "title", "800 50 422 70", 1222, 106, "목차", 56, "#FFFFFF", anchor="end", ls=-2)
for k, item in enumerate(["01. 문제 정의", "02. 해결 아이디어", "03. 실행 로드맵", "04. 기대 효과"]):
    p.slot(f"toc-item-{k+1}", "body", f"640 {214 + k * 66} 582 40", 640, 244 + k * 66, item, 21, "#FFFFFF")
foot(p, 2)
pages["02_toc.svg"] = p

# 03 problem numbers
p = page("numbers", "Numbers and Photo")
p.image("num-card", "card_person.png", 1011, 64, 218, 592)
ff(p, "num-ff", 1238, 90, 13)
rows = [("38%", "공실률", "구도심 상가 10곳 중 4곳이 비어 있음"), ("2.1배", "청년 유출", "5년간 청년 인구 감소 속도"), ("12개", "로컬 브랜드", "온라인에서 검색되는 지역 브랜드 수")]
y = 256
for k, (n, l, d) in enumerate(rows):
    on = k == 1
    h = 85 if on else 77
    p.rect(f"num-row-{k+1}", 58, y, 915, h, DARK if on else "#EEEEEB", rx=20)
    if on:
        lime(p, f"num-arrow", 935, y + h / 2, r=17, arrow="↙")
    c1, c2 = ("#FFFFFF", "#9A9CA2") if on else ("#111111", MUT)
    cy = y + h / 2
    p.slot(f"num-val-{k+1}", "body", f"84 {y+8} 180 {h-16}", 84, cy + 16, n, 46, c1, ls=-2, font=NUM)
    p.slot(f"num-label-{k+1}", "body", f"276 {y+8} 120 {h-16}", 276, cy + 6, l, 17, c2)
    p.slot(f"num-desc-{k+1}", "body", f"404 {y+8} 480 {h-16}", 404, cy + 5, d, 15, "#9A9CA2" if on else MUT2)
    y += h + 15
p.slot("num-title", "title", "58 64 800 120", 58, 108, ["숫자로 보는", "지역 상권의 문제"], 43, "#111111", lh=52, ls=-2)
foot(p, 3)
pages["03_problem_numbers.svg"] = p

# 04 three cards (middle black)
p = page("compare", "Three Cards")
p.slot("cmp-title", "title", "58 64 900 60", 58, 108, "기존 방식과 무엇이 다른가", 43, "#111111", ls=-2)
cards = [("기존 방식", "오프라인 전단", ["동네 안에서만 알려지고", "기록이 남지 않아요"]),
         ("우리 제안", "로컬 브랜드 아카이브", ["가게마다 이야기를 기록하고", "온라인에서 찾게 해요"]),
         ("기대 변화", "청년 창업 연결", ["빈 상가를 청년 창업자와", "연결하는 창구가 돼요"])]
w = (1164 - 2 * 20) / 3
for k, (a, b, c) in enumerate(cards):
    x = round(58 + k * (w + 20), 2)
    on = k == 1
    p.rect(f"cmp-card-{k+1}", x, 190, round(w, 2), 430, DARK if on else "#EEEEEB", rx=28)
    if on:
        lime(p, "cmp-arrow", round(x + w - 50, 2), 240)
    c1, c2, c3 = ("#9A9CA2", "#FFFFFF", "#C9CACE") if on else (MUT, "#111111", MUT)
    p.slot(f"cmp-tag-{k+1}", "body", f"{round(x+34,2)} 224 {round(w-110,2)} 30", round(x + 34, 2), 246, f"0{k+1}  {a}", 16, c1, font=KR)
    p.slot(f"cmp-head-{k+1}", "body", f"{round(x+34,2)} 430 {round(w-68,2)} 50", round(x + 34, 2), 466, b, 30, c2, weight=700, ls=-1)
    p.slot(f"cmp-desc-{k+1}", "body", f"{round(x+34,2)} 494 {round(w-68,2)} 80", round(x + 34, 2), 522, c, 17, c3, lh=28)
foot(p, 4)
pages["04_three_cards.svg"] = p

# 05 roadmap
p = page("roadmap", "Roadmap")
p.slot("road-title", "title", "58 64 900 60", 58, 108, "실행 로드맵", 43, "#111111", ls=-2)
p.line("road-line", 90, 360, 1190, 360, "#111111", 2)
steps = [("1~2개월", "상권 조사", ["상가 40곳 인터뷰", "브랜드 후보 선정"]), ("3~4개월", "아카이브 제작", ["가게별 이야기 기록", "사진·영상 촬영"]),
         ("5~6개월", "온라인 공개", ["웹 아카이브 오픈", "SNS 캠페인"]), ("7개월~", "창업 연결", ["빈 상가 매칭", "청년 창업 지원"])]
for k, (t, h, d) in enumerate(steps):
    x = 90 + k * 330
    last = k == 3
    p.circle(f"road-dot-{k+1}", x + 12, 360, 12, LIME if last else "#111111", stroke="#111111" if last else None, stroke_width="2" if last else None)
    p.slot(f"road-time-{k+1}", "body", f"{x} 290 190 36", x, 316, t, 18, MUT, font=KR)
    p.slot(f"road-head-{k+1}", "body", f"{x} 400 190 46", x, 436, h, 28, "#111111", weight=700, ls=-1)
    p.slot(f"road-desc-{k+1}", "body", f"{x} 456 190 70", x, 484, d, 17, MUT, lh=28)
ff(p, "road-ff", 1196, 352)
foot(p, 5)
pages["05_roadmap.svg"] = p

# 06 effect (big number + half donut)
p = page("effect", "Big Number and Chart")
p.slot("eff-title", "title", "58 64 900 60", 58, 108, "기대 효과", 43, "#111111", ls=-2)
p.slot("eff-num", "body", "58 200 560 170", 58, 330, "+30%", 150, "#111111", ls=-8, font=NUM)
p.slot("eff-desc", "body", "62 380 520 120", 62, 410, ["1년 안에 구도심 공실률을", "30% 줄이는 것이 목표예요", ("* 비슷한 사업 3곳의 평균 감소율 기준", {"dy": "44", "font-size": "14", "fill": MUT2})], 22, "#111111", lh=34)
cx, cy, r = 920, 520, 220
arc = [f'<path id="eff-arc-bg" d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy}" fill="none" stroke="#E2E2DF" stroke-width="56"/>',
       f'<path id="eff-arc-val" d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+round(r*0.31)},{cy-round(r*0.95)}" fill="none" stroke="#111111" stroke-width="56"/>',
       f'<circle id="eff-arc-end" cx="{cx+round(r*0.31)}" cy="{cy-round(r*0.95)}" r="20" fill="{LIME}"/>',
       f'<text id="eff-arc-label" x="{cx}" y="{cy-30}" text-anchor="middle" fill="#111111" font-family="{NUM}" font-size="64">60%</text>',
       f'<text id="eff-arc-sub" x="{cx}" y="{cy+8}" text-anchor="middle" fill="{MUT}" font-family="{KR}" font-size="16">목표 달성 단계</text>']
p.proxy("eff-chart", "672 270 496 280", arc)
foot(p, 6)
pages["06_effect.svg"] = p

# 07 ending (dark)
p = page("closing", "Closing", dark=True)
p.image("end-card-1", "card_stripes.png", 934, 64, 282, 256)
p.image("end-card-2", "card_swirl.png", 934, 346, 282, 256)
ff(p, "end-ff", 880, 307)
p.slot("end-title", "title", "60 150 760 120", 60, 254, "감사합니다", 92, "#FFFFFF", ls=-5)
p.slot("end-contact", "body", "64 318 600 60", 64, 340, ["팀 로컬리스트 · 대표 김OO", "localist.team@email.com"], 17, "#A3A5AB", lh=30)
p.rect("end-qa", 64, 452, 80, 36, LIME, rx=18)
p.slot("end-qa", "body", "64 452 80 36", 104, 476, "Q&A", 15, DARK, weight=700, anchor="middle", font=NUM)
foot(p, 7)
pages["07_ending.svg"] = p

write(ID, pages)
