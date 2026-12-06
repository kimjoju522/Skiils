# Source generator for the kr-cardnews SVG roster (1080x1080). Run from repo root.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Page, write, KR, NUM

ID = "kr-cardnews"
BG, INK, BLUE, MUT, SUB, LINE, SOFT = "#F6F6F3", "#121212", "#2F5BFF", "#8A8A84", "#6B6B66", "#DCDCD7", "#7F9BFF"
L, R = 76, 1004


def page(layout, name, num, topic="대외활동 꿀팁", dark=False):
    p = Page("kr_cardnews_master", "KR Cardnews", layout, name, BG)
    p.size = (1080, 1080)
    if dark:
        p.layout_background(INK)
    c = BG if dark else INK
    p.slot("top-num", "slide-number", f"{L} 70 300 36", L, 96, num, 26, c, weight=700, font=NUM, ls="0.5")
    p.slot("top-topic", "body", f"{R-500} 70 500 36", R, 96, topic, 26, c, weight=700, anchor="end")
    return p


def bottom(p, left, right=None, color=MUT):
    p.slot("bottom-left", "footer", f"{L} 976 520 40", L, 1004, left, 28, color, weight=700)
    if right:
        p.slot("bottom-right", "body", f"{R-400} 976 400 40", R, 1004, right, 28, color, weight=700, anchor="end", font=NUM)


pages = {}

# 01 hook cover
p = page("hook", "Hook Cover", "VOL.12")
p.circle("hook-badge", 912, 351, 92, BLUE)
p.slot("hook-badge-num", "body", "852 272 120 100", 912, 368, "3", 84, "#FFFFFF", weight=700, anchor="middle", font=NUM)
p.slot("hook-badge-unit", "body", "852 378 120 40", 912, 410, "가지", 32, "#FFFFFF", weight=700, anchor="middle")
p.slot("hook-title", "title", f"{L-4} 250 760 520", L, 399, ["서류", ("합격률", {"fill": BLUE}), "올리는 법"], 140, INK, weight=700, lh=160, ls=-8)
bottom(p, "@your_id", "KEEP READING ↓")
pages["01_hook_cover.svg"] = p

# 02 info card (text)
p = page("info", "Info Card", "02 / 05")
p.rect("info-bar", L, 214, 8, 46, BLUE)
p.slot("info-label", "body", f"{L+24} 214 400 46", L + 24, 248, "먼저 알아두기", 30, BLUE, weight=700)
p.slot("info-title", "title", f"{L-4} 300 928 230", L, 390, ["서류는 30초 안에", "읽힌다고 생각하세요"], 76, INK, weight=700, lh=100, ls=-4)
p.line("info-rule", L, 560, R, 560, INK, 2)
p.slot("info-body", "body", f"{L} 590 928 230", L, 648,
       ["심사위원은 지원서 한 장을 오래 보지 않아요.", "첫 문단에 활동 목적과 내 경험을 함께 쓰면", "끝까지 읽힐 가능성이 훨씬 높아져요."], 36, SUB, lh=64)
bottom(p, "@your_id", "KEEP READING ↓")
pages["02_info_card.svg"] = p

# 03 numbered info card
p = page("numbered", "Numbered Card", "03 / 05")
p.slot("num-big", "body", f"{L-6} 190 420 200", L - 6, 379, "01", 216, BLUE, weight=700, font=NUM, ls=-8)
p.slot("num-title", "title", f"{L-4} 450 928 210", L, 540, ["활동 목적부터", "먼저 쓰세요"], 86, INK, weight=700, lh=103, ls=-5)
p.slot("num-body", "body", f"{L} 700 874 200", L, 750,
       ["‘왜 지원했는지’보다 ‘이 활동으로", "무엇을 만들고 싶은지’가 서류에서", "훨씬 눈에 띄어요."], 38, SUB, lh=62)
p.rect("num-tip", L, 948, 128, 56, "none", rx=28, stroke=INK, stroke_width="2.5")
p.slot("num-tip-text", "body", f"{L} 954 128 44", L + 64, 986, "TIP", 28, INK, weight=700, anchor="middle", font=NUM)
pages["03_info_card_numbered.svg"] = p

# 04 checklist
p = page("checklist", "Checklist", "04 / 05")
p.slot("chk-title", "title", f"{L-4} 184 928 110", L, 270, "체크리스트", 96, INK, weight=700, ls=-5)
p.line("chk-top", L, 356, R, 356, INK, 2)
for k, t in enumerate(["활동 목적부터 쓰기", "숫자로 경험 증명하기", "활동 후 계획 보여주기"]):
    cy = 356 + 83 + k * 166
    last = k == 2
    if last:
        p.circle(f"chk-dot-{k+1}", L + 38, cy, 38, BLUE)
    else:
        p.circle(f"chk-dot-{k+1}", L + 38, cy, 36, "none", stroke=INK, stroke_width="4")
    p.label(f"chk-mark-{k+1}", L + 38, cy + 14, "✓", 38, "#FFFFFF" if last else INK, weight=700, anchor="middle", font=NUM)
    p.line(f"chk-rule-{k+1}", L, cy + 83, R, cy + 83, LINE, 2)
    p.slot(f"chk-text-{k+1}", "body", f"{L+114} {cy-36} 810 72", L + 114, cy + 20, t, 56, INK, weight=700, ls=-2)
bottom(p, "캡처해서 지원 전에 확인하기")
pages["04_checklist.svg"] = p

# 05 summary + CTA (black)
p = page("cta", "Summary and CTA", "05 / 05", dark=True)
p.slot("cta-title", "title", f"{L-4} 250 928 330", L, 380, ["다음 글도", ("놓치지 마세요", {"fill": SOFT})], 128, BG, weight=700, lh=150, ls=-8)
p.rect("cta-btn-1", L, 648, 194, 92, "none", rx=46, stroke=BG, stroke_width="3")
p.slot("cta-btn-1-text", "body", f"{L} 664 194 60", L + 97, 709, "공감", 42, BG, weight=700, anchor="middle")
p.rect("cta-btn-2", L + 222, 648, 286, 92, BLUE, rx=46)
p.slot("cta-btn-2-text", "body", f"{L+222} 664 286 60", L + 222 + 143, 709, "이웃 추가", 42, "#FFFFFF", weight=700, anchor="middle")
bottom(p, "다음 글 · 면접 질문 모음")
pages["05_summary_cta.svg"] = p

write(ID, pages)
