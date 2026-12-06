#!/usr/bin/env python3
"""copies.md 를 board-template.html 디자인의 board.html(카피 시안 보드)로 만든다.

사용법:
    python3 build_board.py <copies.md> [--out board.html] [--fix]

- copies.md 가 원본이다. HTML을 손으로 고치지 말고 MD를 고친 뒤 다시 실행한다.
- 표준 라이브러리만 쓴다(설치할 것 없음).
- --fix: 표의 "글자 수" 칸을 실제로 센 값으로 고쳐 copies.md 에 다시 쓴다.

copies.md 형식(SKILL.md "결과물"과 같다):
- 첫 줄 `# 제목`, 다음 첫 문단 → 메타(기준일·목적·매체).
- `## 카피 전략` 의 2열 표 → 전략 카드.
- 이름에 "헤드라인"/"슬로건"/"배너"가 들어간 `##` 장의 첫 표 → 카피 카드.
  헤드라인·슬로건 표 열: # | 카피 | 톤 | 소구 | 기법 | 글자 수
  배너 표 열: # | 메인 | 서브 | CTA | 톤 | 소구 | 글자 수
- 그 장의 `### 베스트 …` 아래 `1. **H3** — 이유` 목록 → 베스트.
- 그 장의 `### 채점표` 표에 "합계" 열이 있으면 카드에 점수로 표시.
  표 앞·뒤의 문장(예: "캠페인 슬로건임")은 그 장 위에 메모로, 베스트 아래 번호 없는 줄은 베스트 상자 아래에 붙는다.
  표 끝에 "비고" 열이 있으면 카드에 칩으로 표시한다(예: [확인 필요]).
- 채점표의 점수 열 이름은 "합계"나 "총점"으로 시작하면 된다(예: "합계(가중)").
- `## 요약` 장은 보드 맨 위에, 나머지 `##` 장(입력 정리, 점검 메모, 목적별 장)은 보드 아래에 그대로 붙는다.
- 어느 장이든 "카피"와 "글자 수" 열이 있는 표(예: 매체 규격 맞춤표)는 글자 수를 검사한다.
- 베스트 이유와 "아깝게 떨어진 안" 문장에 쓴 "○자"가 그 카피의 실제 글자 수와 맞는지 검사한다
  ("14자라" → 실제 길이와 비교, "15자 이내"·"안팎" 같은 상한·어림 표현은 넘는지만 본다). 이 검사는 --fix 가 고치지 않는다.
- 카피 안의 줄바꿈은 " / " 로 쓴다. 글자 수는 공백 포함, " / " 제외.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "board-template.html"

KINDS = [("헤드라인", "headline"), ("슬로건", "slogan"), ("배너", "banner")]
PREFIX = {"headline": "H", "slogan": "S", "banner": "B"}
# 근거 없이 쓰면 문제가 되기 쉬운 표현(점검 신호일 뿐, 법률 판단 아님)
RISKY = ["최고", "최초", "1위", "No.1", "넘버원", "유일", "100%", "완벽", "완치", "치료", "재생",
         "염증", "아토피", "여드름", "면역력", "혈당", "다이어트 효과", "부작용 없", "무조건", "보장",
         "원금", "수익 보장", "친환경", "무독성", "의사 추천", "전문의",
         # 식품·음료(영양 강조표시, 기능성 오인)
         "근육", "체지방", "다이어트", "살 빠", "체중", "고단백", "저당", "무설탕", "제로", "피로 회복",
         "식사 대용", "식사 대신"]
# 위 단어를 품고 있지만 문제가 아닌 합성어(검사 전에 지운다)
ALLOW = ["재생목록", "재생 목록", "재생시간", "재생 시간", "재생 버튼", "보장성", "유일무이한 맛"]
# 종류별 권장 최대 글자 수(공백 포함). 넘으면 경고한다(references/copy-types.md §1)
MAX_LEN = {"headline": 25, "slogan": 15, "main": 16, "sub": 30, "cta": 10}
EXAMPLE_LEFTOVERS = ["가상 크림", "카피 원문", "예시 제품", "예시 헤드라인"]


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def is_sep(line):
    return bool(re.fullmatch(r"\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*", line))


def strip_md(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return s.strip().strip('"“”')


def count_len(s):
    return len(s.replace(" / ", "")) if s else 0


def risky(text):
    for a in ALLOW:
        text = text.replace(a, "")
    return [w for w in RISKY if w in text]


LEN_RE = re.compile(r"(?<![\d.,])(\d{1,3})\s*자(\s*(?:이내|이하|안에|안쪽|까지|미만|안팎|내외|정도|넘|이상|초과))?")
BOUND_UPPER = ("이내", "이하", "안에", "안쪽", "까지", "미만")


def lengths_of(it, kind):
    """카피의 실제 글자 수 후보(배너는 메인·서브·CTA·메인+서브)."""
    if kind == "banner":
        m, s_, c = count_len(it.get("main")), count_len(it.get("sub")), count_len(it.get("cta"))
        return {m, s_, c, m + s_}
    return {count_len(it.get("text"))}


def check_reason_lengths(text, cid, it, kind, where, warnings):
    """이유 문장 속 '○자'가 카피의 실제 글자 수와 맞는지 본다."""
    if not it:
        return
    real = lengths_of(it, kind)
    if kind == "banner":
        shown = f"메인 {count_len(it.get('main'))} / 서브 {count_len(it.get('sub'))} / CTA {count_len(it.get('cta'))}"
    else:
        shown = str(count_len(it.get("text")))
    for m in LEN_RE.finditer(text):
        n, tail = int(m.group(1)), (m.group(2) or "").strip()
        if tail in BOUND_UPPER:
            if min(real) > n:
                warnings.append(f"{where} {cid} 이유에 '{m.group(0).strip()}'라고 썼지만 실제는 {shown}자다.")
        elif tail:
            continue  # 안팎·이상·넘 같은 어림·하한 표현은 건너뛴다
        elif n not in real:
            warnings.append(f"{where} {cid} 이유에 '{n}자'라고 썼지만 실제 글자 수는 {shown}자다.")


def inline(text):
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    out = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', out)
    return out


def md_to_html(lines):
    """장 본문용 간단 변환: ###, 표, 목록, 코드 블록, 문단."""
    out, i, para = [], 0, []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            flush()
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append("<pre>" + html.escape("\n".join(buf)) + "</pre>")
            i = j + 1
            continue
        if ln.startswith("### "):
            flush()
            out.append("<h3>" + inline(ln[4:].strip()) + "</h3>")
        elif ln.strip().startswith("|") and i + 1 < len(lines) and is_sep(lines[i + 1]):
            flush()
            head = split_row(ln)
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(split_row(lines[j]))
                j += 1
            t = ["<table><thead><tr>"] + [f"<th>{inline(c)}</th>" for c in head] + ["</tr></thead><tbody>"]
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            i = j
            continue
        elif re.match(r"\s*([-*]|\d+\.)\s+", ln):
            flush()
            ordered = bool(re.match(r"\s*\d+\.", ln))
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines) and re.match(r"\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"\s*([-*]|\d+\.)\s+(\[[ xX]\]\s*)?", "", lines[i], count=1))
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        elif not ln.strip():
            flush()
        elif ln.strip().startswith("■"):
            flush()
            out.append("<p>" + inline(ln.strip()) + "</p>")
        else:
            para.append(ln.strip())
        i += 1
    flush()
    return "\n".join(out)


def split_sections(lines):
    title, meta, sections, cur = "", "", [], None
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("# ") and not title:
            title = ln[2:].strip()
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and not lines[j].startswith("#") and not lines[j].strip().startswith("|"):
                meta = lines[j].strip()
                i = j
        elif ln.startswith("## "):
            cur = {"title": ln[3:].strip(), "lines": [], "start": i + 1}
            sections.append(cur)
        elif cur is not None:
            cur["lines"].append(ln)
        i += 1
    return title, meta, sections


def first_table(lines, start=0):
    for i in range(start, len(lines) - 1):
        if lines[i].strip().startswith("|") and is_sep(lines[i + 1]):
            head = split_row(lines[i])
            rows, idx = [], []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(split_row(lines[j]))
                idx.append(j)
                j += 1
            return head, rows, idx
    return None, [], []


def col(head, *names, prefix=False):
    for n in names:
        for k, h in enumerate(head):
            a, b = h.replace(" ", ""), n.replace(" ", "")
            if a == b or (prefix and a.startswith(b)):
                return k
    return None


def without_table(lines):
    """첫 표를 뺀 나머지 줄."""
    for i in range(len(lines) - 1):
        if lines[i].strip().startswith("|") and is_sep(lines[i + 1]):
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                j += 1
            return lines[:i] + lines[j:]
    return lines


def subsections(lines):
    """### 단위로 나눈다. 첫 ### 전의 내용은 '' 키."""
    subs, cur = [("", [])], None
    for ln in lines:
        if ln.startswith("### "):
            subs.append((ln[4:].strip(), []))
        else:
            subs[-1][1].append(ln)
    return subs


def parse_type(sec, kind, warnings, fixes):
    label = sec["title"]
    subs = subsections(sec["lines"])
    main_lines = subs[0][1]
    head, rows, idx = first_table(main_lines)
    if not head:
        warnings.append(f"'{label}' 장에 카피 표가 없다.")
        return None, ""
    c_id = col(head, "#", "번호")
    c_len = col(head, "글자 수", "글자수")
    c_tone, c_app, c_tech = col(head, "톤"), col(head, "소구", "소구 유형"), col(head, "기법", "각도")
    c_note = col(head, "비고", "확인")
    if kind == "banner":
        c_main, c_sub, c_cta = col(head, "메인", "메인 문구"), col(head, "서브", "서브 문구"), col(head, "CTA")
        if c_main is None:
            warnings.append(f"'{label}' 표에 '메인' 열이 없다.")
            return None, ""
    else:
        c_text = col(head, "카피")
        if c_text is None:
            warnings.append(f"'{label}' 표에 '카피' 열이 없다.")
            return None, ""

    def get(r, k):
        return r[k] if k is not None and k < len(r) else ""

    items = []
    for n, (r, line_no) in enumerate(zip(rows, idx), start=1):
        cid = strip_md(get(r, c_id)) or f"{PREFIX[kind]}{n}"
        it = {"id": cid, "tone": strip_md(get(r, c_tone)), "appeal": strip_md(get(r, c_app)),
              "technique": strip_md(get(r, c_tech))}
        if kind == "banner":
            it.update(main=strip_md(get(r, c_main)), sub=strip_md(get(r, c_sub)), cta=strip_md(get(r, c_cta)))
            real = f"메인 {count_len(it['main'])} / 서브 {count_len(it['sub'])}"
            written = get(r, c_len)
            nums = [int(x) for x in re.findall(r"\d+", written)]
            if nums[:2] != [count_len(it["main"]), count_len(it["sub"])]:
                if written:
                    warnings.append(f"{cid} 글자 수가 표({written})와 실제({real})가 다르다.")
                fixes.append((sec["start"] + line_no, c_len, real))
            it["len"] = real
            full = " ".join([it["main"], it["sub"], it["cta"]])
            for part in ("main", "sub", "cta"):
                if count_len(it[part]) > MAX_LEN[part]:
                    warnings.append(f"{cid} {part}가 {count_len(it[part])}자로 권장 최대 {MAX_LEN[part]}자를 넘는다. 줄이거나, 매체 규격이 더 길면 그 근거를 점검 메모에 적는다.")
        else:
            it["text"] = strip_md(get(r, c_text))
            real = count_len(it["text"])
            written = re.findall(r"\d+", get(r, c_len))
            if not written or int(written[0]) != real:
                if written:
                    warnings.append(f"{cid} 글자 수가 표({written[0]})와 실제({real})가 다르다.")
                fixes.append((sec["start"] + line_no, c_len, str(real)))
            it["len"] = real
            full = it["text"]
            if real > MAX_LEN[kind]:
                warnings.append(f"{cid} 가 {real}자로 {label} 권장 최대 {MAX_LEN[kind]}자를 넘는다. 줄이거나, 매체 규격이 더 길면 그 근거를 점검 메모에 적는다.")
        flags = risky(full)
        note = strip_md(get(r, c_note))
        if note:
            it["flags"] = [note]
        if flags:
            it.setdefault("flags", []).append("근거 확인: " + ", ".join(flags))
            warnings.append(f"{cid} 근거가 필요한 표현: {', '.join(flags)} (근거가 있으면 표에 함께 적고, 없으면 바꾼다)")
        expected = f"{PREFIX[kind]}{n}"
        if cid != expected:
            warnings.append(f"'{label}' 번호가 {expected} 자리에 {cid} 이다. 1부터 빠짐없이 매긴다.")
        items.append(it)

    ids = {it["id"] for it in items}
    best, extra_lines, best_rest = [], [], []
    for name, body in subs[1:]:
        if name.startswith("베스트"):
            for ln in body:
                m = re.match(r"\s*\d+\.\s+\*\*([A-Z]\d+)\*\*\s*(?:\"[^\"]*\"|“[^”]*”)?\s*[—–-]+\s*(.+)", ln)
                if m:
                    if m.group(1) not in ids:
                        warnings.append(f"'{label}' 베스트 {m.group(1)} 가 표에 없다.")
                    best.append({"id": m.group(1), "reason": strip_md(m.group(2))})
                else:
                    best_rest.append(ln)
            if not best:
                warnings.append(f"'{label}' 베스트 목록을 읽지 못했다. `1. **H3** — 이유` 형식으로 쓴다.")
        elif name.startswith("채점"):
            sh, srows, _ = first_table(body)
            ci, ct = (col(sh, "#", "번호"), col(sh, "합계", "총점", prefix=True)) if sh else (None, None)
            if ci is not None and ct is not None:
                score = {strip_md(r[ci]): strip_md(r[ct]) for r in srows if len(r) > max(ci, ct)}
                for it in items:
                    if it["id"] in score:
                        it["score"] = score[it["id"]]
            extra_lines += ["### " + name] + body
        else:
            extra_lines += ["### " + name] + body
    if not best:
        warnings.append(f"'{label}' 장에 '### 베스트 3'이 없다.")
    by_id = {it["id"]: it for it in items}
    for b in best:
        check_reason_lengths(b["reason"], b["id"], by_id.get(b["id"]), kind, f"'{label}' 베스트", warnings)
    for ln in best_rest:
        mentioned = set(re.findall(r"\*\*([HSB]\d+)\*\*", ln))
        if len(mentioned) == 1:
            cid = mentioned.pop()
            check_reason_lengths(ln, cid, by_id.get(cid), kind, f"'{label}' 아깝게 떨어진 안", warnings)
    note = md_to_html(without_table(main_lines)).strip()
    best_note = md_to_html(best_rest).strip()
    return {"kind": kind, "label": label, "items": items, "best": best,
            "note": note, "best_note": best_note}, md_to_html(extra_lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("md")
    ap.add_argument("--out")
    ap.add_argument("--fix", action="store_true", help="글자 수 칸을 실제 값으로 고쳐 MD에 다시 쓴다")
    a = ap.parse_args()
    src = Path(a.md)
    text = src.read_text(encoding="utf-8")
    lines = text.splitlines()
    title, meta, sections = split_sections(lines)
    warnings, fixes = [], []
    data = {"title": title or "카피 시안", "meta": meta, "top": [], "strategy": [], "strategy_note": "",
            "types": [], "extras": []}

    for sec in sections:
        t = sec["title"]
        kind = next((k for name, k in KINDS if name in t), None)
        if t.replace(" ", "") == "카피전략":
            head, rows, _ = first_table(sec["lines"])
            if head:
                data["strategy"] = [[strip_md(r[0]), strip_md(r[1])] for r in rows if len(r) >= 2]
                data["strategy_note"] = md_to_html(without_table(sec["lines"])).strip()
            else:
                warnings.append("'카피 전략' 장에 표가 없다.")
        elif kind and not any(x in t for x in ("전략서", "규격", "테스트", "요강")):
            parsed, extra_html = parse_type(sec, kind, warnings, fixes)
            if parsed:
                data["types"].append(parsed)
                if extra_html.strip():
                    data["extras"].append({"title": t + " — 채점·참고", "html": extra_html})
        elif t.replace(" ", "").startswith("요약"):
            data["top"].append({"title": t, "html": md_to_html(sec["lines"])})
        else:
            data["extras"].append({"title": t, "html": md_to_html(sec["lines"])})

    # 카피 장 밖의 표 중 "카피"+"글자 수" 열이 있는 표(매체 규격 맞춤표 등)도 글자 수를 검사한다
    checked = {ln for ln, _, _ in fixes}
    copy_rows = set()
    for sec in sections:
        if any(name in sec["title"] for name, _ in KINDS):
            _, _, idx = first_table(sec["lines"])
            copy_rows |= {sec["start"] + j for j in idx}
    i = 0
    while i < len(lines) - 1:
        if lines[i].strip().startswith("|") and is_sep(lines[i + 1]):
            head = split_row(lines[i])
            ck, cl = col(head, "카피"), col(head, "글자 수", "글자수")
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                if ck is not None and cl is not None and j not in copy_rows and j not in checked:
                    r = split_row(lines[j])
                    if max(ck, cl) < len(r) and r[cl].strip() not in ("—", "-", "–"):
                        real = count_len(strip_md(r[ck]))
                        w = re.findall(r"\d+", r[cl])
                        if not w or int(w[0]) != real:
                            if w:
                                warnings.append(f"{j + 1}행 표의 글자 수가 {w[0]}인데 실제는 {real}자다: {strip_md(r[ck])}")
                            fixes.append((j, cl, str(real)))
                j += 1
            i = j
        else:
            i += 1

    if not data["types"]:
        warnings.append("헤드라인·슬로건·배너 장을 하나도 찾지 못했다.")
    if not data["strategy"]:
        warnings.append("'## 카피 전략' 표가 없다.")
    for w in EXAMPLE_LEFTOVERS:
        if w in text:
            warnings.append(f"예시 문구 '{w}'가 남아 있다.")

    if a.fix and fixes:
        new = list(lines)
        for line_no, c, val in fixes:
            if c is None:
                continue
            cells = split_row(new[line_no])
            if c < len(cells):
                cells[c] = val
                new[line_no] = "| " + " | ".join(cells) + " |"
        src.write_text("\n".join(new) + ("\n" if text.endswith("\n") else ""), encoding="utf-8")
        print(f"글자 수 {len(fixes)}칸을 고쳐 {src} 에 다시 썼다.")
        warnings = [w for w in warnings if "글자 수가 표" not in w and "표의 글자 수가" not in w]

    tpl = TEMPLATE.read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    out_html, n = re.subn(r'(<script id="board-data" type="application/json">).*?(</script>)',
                          lambda m: m.group(1) + "\n" + payload + "\n" + m.group(2), tpl, flags=re.S)
    if n != 1:
        sys.exit("템플릿에서 board-data 스크립트를 찾지 못했다.")
    out_html = re.sub(r"<title>.*?</title>", f"<title>{html.escape(data['title'])}</title>", out_html, count=1)
    out_html = re.sub(r"<!--\n=+ 채우는 법.*?=+\n-->\n", "", out_html, count=1, flags=re.S)
    out = Path(a.out) if a.out else src.with_name("board.html")
    out.write_text(out_html, encoding="utf-8")

    total = sum(len(t["items"]) for t in data["types"])
    print(f"만듦: {out}  (종류 {len(data['types'])}개, 카피 {total}개)")
    if warnings:
        print(f"\n경고 {len(warnings)}개 — MD를 고치고 다시 실행하세요:")
        for w in warnings:
            print("  - " + w)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
