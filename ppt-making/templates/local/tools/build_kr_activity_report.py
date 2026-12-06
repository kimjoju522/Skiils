# Source generator for the kr-activity-report SVG roster. Run from repo root.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Page, write, KR, NUM

ID = "kr-activity-report"
BG, INK, NAVY, ROY, LIME, MUT = "#EEF0FC", "#0B0F14", "#0B1A5C", "#2F5BFF", "#D4F53C", "#4A5068"
GRAD = ['<linearGradient id="g-fill" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2F5BFF"/><stop offset="1" stop-color="#0B1A5C"/></linearGradient>',
        '<linearGradient id="g-cube" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D0DAFF"/></linearGradient>',
        '<linearGradient id="g-bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4F74FF"/><stop offset="1" stop-color="#1F3FCC"/></linearGradient>']


def page(layout, name):
    p = Page("kr_activity_master", "KR Activity", layout, name, BG)
    for g in GRAD:
        p.gradient(g)
    p.image("glow-tl", "glow_tl.png", -260, -260, 980, 640)
    p.image("glow-br", "glow_br.png", 640, 380, 900, 620)
    return p


def panel(p, id, x, y, w, h, filled=False, rx=24):
    if filled:
        p.rect(id, x, y, w, h, "url(#g-fill)", rx=rx)
    else:
        p.rect(id, x, y, w, h, "#FFFFFF", rx=rx, fill_opacity="0.78", stroke="#FFFFFF", stroke_width="3")


def logo(p, team="TEAM NAME"):
    p.rect("logo-mark", 54, 42, 28, 28, "url(#g-fill)", rx=7)
    p.slot("team", "footer", "92 40 360 32", 92, 63, team, 20, INK, weight=700, font=NUM)


def tabs(p, on):
    names = ["개요", "성과", "인사이트", "계획"]
    x = 1226
    for k, n in reversed(list(enumerate(names))):
        w = 30 + len(n) * 17
        x -= w
        p.rect(f"tab-{k}", x, 36, w, 34, ROY if k == on else "#FFFFFF", rx=17, fill_opacity=None if k == on else "0.8")
        p.label(f"tab-{k}-t", x + w / 2, 58, n, 16, "#FFFFFF" if k == on else "#7E8AA3", weight=600, anchor="middle")
        x -= 8


pages = {}
# 01 cover
p = page("cover", "Cover")
panel(p, "cover-panel", 77, 115, 1126, 535)
p.rect("cube-l", 115, 397, 115, 115, "url(#g-cube)", rx=20, stroke="#FFFFFF", stroke_width="3")
for k, h in enumerate([31, 49, 67]):
    p.rect(f"cube-l-bar{k}", 141 + k * 23, 482 - h, 18, h, "url(#g-bar)", rx=5)
p.rect("cube-r", 1037, 179, 128, 109, "url(#g-cube)", rx=20, stroke="#FFFFFF", stroke_width="3")
p.circle("cube-r-head", 1101, 213, 13, "url(#g-bar)")
p.path("cube-r-body", "M1077,262 Q1077,233 1101,233 Q1125,233 1125,262 Z", fill="url(#g-bar)")
p.rect("cover-pill", 452, 500, 150, 42, LIME, rx=21)
p.label("cover-pill-t", 527, 528, "Presenter.", 18, INK, weight=700, anchor="middle", font=NUM)
logo(p)
p.slot("date", "date", "1000 40 226 32", 1226, 63, "2026.12.05", 20, INK, weight=700, anchor="end", font=NUM)
p.slot("cover-eyebrow", "subtitle", "240 196 800 54", 640, 236, "서포터즈 12기 최종 보고회", 38, ROY, weight=700, anchor="middle", ls=-1)
p.slot("cover-title", "title", "240 262 800 110", 640, 350, "활동 성과 보고서", 80, INK, weight=800, anchor="middle", ls=-3)
p.slot("cover-desc", "body", "240 400 800 40", 640, 430, "6개월간의 활동 결과와 핵심 성과, 다음 계획을 정리했습니다.", 23, MUT, anchor="middle")
p.slot("cover-presenter", "body", "616 500 400 42", 616, 529, "콘텐츠팀 김OO", 22, "#3A404C", weight=600)
pages["01_cover.svg"] = p

# 02 toc
p = page("agenda", "Agenda")
p.slot("toc-title", "title", "340 70 600 90", 640, 140, "Contents", 68, ROY, weight=800, anchor="middle", font=NUM, ls=-2)
p.slot("toc-sub", "subtitle", "340 168 600 30", 640, 192, "발표 순서", 19, "#7E8AA3", anchor="middle")
items = [("01", "활동 개요", ["목표와 기간,", "팀 구성"]), ("02", "핵심 성과", ["KPI 달성률과", "대표 콘텐츠"]),
         ("03", "인사이트", ["잘된 점과", "아쉬운 점"]), ("04", "다음 계획", ["개선 방향과", "제안"])]
w = (1126 - 3 * 20) / 4
for k, (n, t, d) in enumerate(items):
    x = round(77 + k * (w + 20), 2)
    on = k == 1
    panel(p, f"toc-card-{k+1}", x, 269, round(w, 2), 307, filled=on)
    nc, tc, dc = ("#FFFFFF", "#FFFFFF", "#DCE3FF") if on else (ROY, INK, "#6B7385")
    p.slot(f"toc-num-{k+1}", "body", f"{round(x+30,2)} 296 {round(w-60,2)} 56", round(x + 30, 2), 340, n, 44, nc, weight=800, font=NUM)
    p.slot(f"toc-item-{k+1}", "body", f"{round(x+30,2)} 372 {round(w-60,2)} 150", round(x + 30, 2), 400,
           [(t, {"font-size": "24", "font-weight": "800", "fill": tc}), (d[0], {"dy": "42", "fill": dc}), (d[1], {"fill": dc})], 17, dc, lh=27)
pages["02_toc.svg"] = p

# 03 chapter
p = page("section", "Section Header")
panel(p, "sec-panel", 77, 115, 1126, 535)
logo(p)
p.slot("sec-num", "body", "340 200 600 150", 640, 320, "02", 140, ROY, weight=800, anchor="middle", font=NUM, ls=-4)
p.slot("sec-title", "title", "240 360 800 80", 640, 420, "핵심 성과", 60, INK, weight=800, anchor="middle", ls=-2)
p.slot("sec-desc", "subtitle", "240 456 800 40", 640, 486, "KPI 달성률과 대표 콘텐츠를 정리했어요", 23, MUT, anchor="middle")
pages["03_chapter.svg"] = p

# 04 KPI cards
p = page("kpi", "KPI Cards")
logo(p)
tabs(p, 1)
p.rect("kpi-eyebrow", 568, 118, 144, 34, "#E1E7FF", rx=17)
p.slot("kpi-eyebrow", "body", "540 118 200 34", 640, 141, "02 핵심 성과", 17, ROY, weight=700, anchor="middle")
p.slot("kpi-title", "title", "190 168 900 70", 640, 222, [("목표 대비 ", {}), ("127%", {"fill": ROY}, "inline"), (" 달성했습니다", {}, "inline")], 44, INK, weight=800, anchor="middle", ls=-1)
cards = [("목표 2.9만", "3.7", "만", "콘텐츠 총 도달"), ("최고 기록", "8.2", "%", "평균 참여율"), ("목표 30건", "45", "건", "발행 콘텐츠")]
w = (1126 - 2 * 20) / 3
for k, (b, v, u, l) in enumerate(cards):
    x = round(77 + k * (w + 20), 2)
    on = k == 1
    cx = round(x + w / 2, 2)
    panel(p, f"kpi-card-{k+1}", x, 288, round(w, 2), 355, filled=on)
    p.rect(f"kpi-badge-{k+1}", round(cx - 62, 2), 352, 124, 30, LIME if on else ROY, rx=15)
    p.slot(f"kpi-badge-{k+1}", "body", f"{round(cx-80,2)} 352 160 30", cx, 373, b, 15, INK if on else "#FFFFFF", weight=700, anchor="middle")
    p.slot(f"kpi-value-{k+1}", "body", f"{round(x+20,2)} 400 {round(w-40,2)} 100", cx, 482,
           [(v, {}), (u, {"font-size": "34"}, "inline")], 80, "#FFFFFF" if on else ROY, weight=800, anchor="middle", font=NUM, ls=-3)
    p.slot(f"kpi-label-{k+1}", "body", f"{round(x+20,2)} 520 {round(w-40,2)} 34", cx, 544, l, 19, "#DCE3FF" if on else MUT, weight=600, anchor="middle")
pages["04_kpi_cards.svg"] = p

# 05 chart + insight
p = page("chart", "Chart and Insight")
logo(p)
tabs(p, 1)
p.slot("chart-title", "title", "77 118 700 54", 77, 160, "월별 도달 추이", 36, INK, weight=800, ls=-1)
panel(p, "chart-panel", 77, 198, 666, 445)
heights = [0.30, 0.44, 0.52, 0.66, 0.78, 1.0]
cols = ["#DCE3FF", "#C2CEFF", "#9DB0FF", "#7590FF", "#4F74FF", "url(#g-fill)"]
bars = []
bw, gap, base, top = 76, 28, 600, 290
for k, hh in enumerate(heights):
    bx = 128 + k * (bw + gap)
    h = round((base - top) * hh)
    bars.append(f'<rect id="chart-bar-{k+1}" x="{bx}" y="{base-h}" width="{bw}" height="{h}" rx="10" fill="{cols[k]}"/>')
lx = 128 + 5 * (bw + gap) + bw / 2
bars.append(f'<rect id="chart-tag" x="{lx-40}" y="{top-48}" width="80" height="32" rx="16" fill="{LIME}"/>')
bars.append(f'<text id="chart-tag-t" x="{lx}" y="{top-26}" text-anchor="middle" fill="{INK}" font-family="{KR}" font-size="16" font-weight="800">1.1만</text>')
p.proxy("chart-object", "103 230 614 390", bars)
ins = [("INSIGHT 01", "릴스 전환 후 도달 2배"), ("INSIGHT 02", "주말 저녁 게시 반응 ↑"), ("INSIGHT 03", "협업 콘텐츠 저장률 최고")]
for k, (a, b) in enumerate(ins):
    y = 198 + k * 155
    panel(p, f"ins-card-{k+1}", 781, y, 422, 135, rx=20)
    p.slot(f"ins-{k+1}", "body", f"809 {y+24} 366 90", 809, y + 56,
           [(a, {"fill": ROY, "font-size": "15", "font-weight": "800", "font-family": NUM}), (b, {"dy": "38"})], 22, INK, weight=700)
pages["05_chart_insight.svg"] = p

# 06 content
p = page("content", "Title and Content")
logo(p)
tabs(p, 2)
p.slot("content-title", "title", "77 118 900 54", 77, 160, "잘된 점과 아쉬운 점", 36, INK, weight=800, ls=-1)
panel(p, "content-panel", 77, 198, 1126, 445)
p.slot("content-body", "body", "117 236 1046 370", 117, 280,
       [("잘된 점", {"fill": ROY, "font-weight": "800", "font-size": "20"}), ("· 릴스 중심으로 바꾼 뒤 도달이 두 배가 됐어요", {"dy": "44"}),
        "· 협업 콘텐츠는 저장률이 가장 높았어요", ("아쉬운 점", {"dy": "64", "fill": ROY, "font-weight": "800", "font-size": "20"}),
        ("· 평일 낮 게시물은 반응이 낮았어요", {"dy": "44"}), "· 댓글 응대가 늦은 주가 있었어요"], 22, INK, lh=40)
pages["06_content.svg"] = p

# 07 ending
p = page("closing", "Closing")
panel(p, "end-panel", 77, 115, 1126, 535)
logo(p)
p.slot("end-title", "title", "240 250 800 110", 640, 340, "감사합니다", 84, INK, weight=800, anchor="middle", ls=-3)
p.slot("end-sub", "subtitle", "240 380 800 40", 640, 410, "서포터즈 12기 콘텐츠팀", 24, ROY, weight=700, anchor="middle")
p.rect("end-pill", 562, 468, 156, 40, LIME, rx=20)
p.slot("end-contact", "body", "440 468 400 40", 640, 495, "Q&A", 18, INK, weight=800, anchor="middle", font=NUM)
pages["07_ending.svg"] = p

write(ID, pages)
