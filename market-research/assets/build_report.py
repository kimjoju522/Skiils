#!/usr/bin/env python3
"""report.md(+ sources.md)를 report-template.html 디자인의 report.html로 만든다.

사용법:
    python3 build_report.py <report.md> [--sources sources.md] [--out report.html]

- report.md 가 원본이다. HTML을 손으로 고치지 말고 MD를 고친 뒤 다시 실행한다.
- 표준 라이브러리만 쓴다(설치할 것 없음).

report.md 작성 규칙(SKILL.md "결과물"과 같다):
- 첫 줄 `# 제목` → 표지 제목. 그다음 첫 문단 → 표지 메타(기준일·목적 등).
- `## 제목` 마다 한 페이지(section). 목차는 자동.
- `**결론: …**` 로 시작하는 문단 → 장 결론(lead) 스타일.
- `표에서 읽히는 것: …` 으로 시작하는 문단 → 해석 박스.
- SWOT는 2×2 표 두 개(| S … | W … | 다음 | O … | T … |)로 쓰면 카드 4칸으로 바뀐다.
- 포지셔닝 맵은 ```positioning 코드 블록에 JSON을 넣는다(형식은 report-template.html 참고).
- 근거 표시 [원문] [요약] [추정] [판단] 과 각주 [n] 은 HTML에서 배지·링크가 된다.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "report-template.html"


def inline(text: str) -> str:
    """굵게, 기울임, 코드, 링크만 처리한다. 나머지는 이스케이프."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    out = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", out)
    out = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', out)
    return out


def split_row(line: str):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def is_sep(line: str) -> bool:
    return bool(re.fullmatch(r"\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*", line))


def render_table(rows, target_names):
    head, body = rows[0], rows[1:]
    # 열이 8개 이상이면(광고홍보 심화의 표 C·D 등) 글자를 줄이는 class를 단다
    tcls = ' class="wide"' if len(head) >= 8 else ""
    h = [f"<div class=\"table-wrap\"><table{tcls}>", "<thead><tr>"]
    h += [f"<th>{inline(c)}</th>" for c in head]
    h.append("</tr></thead><tbody>")
    for r in body:
        cls = ""
        if any(c in ("대상",) for c in r[:2]) or (r and r[0] in target_names) or (len(r) > 1 and r[1] in target_names):
            cls = ' class="target"'
        h.append(f"<tr{cls}>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    h.append("</tbody></table></div>")
    return "\n".join(h)


def swot_cards(t1, t2):
    """| S | W | 표와 | O | T | 표를 4칸 카드로."""
    def col(rows, i):
        return [r[i] for r in rows[1:] if i < len(r) and r[i].strip()]
    quads = [("S", t1[0][0], col(t1, 0)), ("W", t1[0][1], col(t1, 1)),
             ("O", t2[0][0], col(t2, 0)), ("T", t2[0][1], col(t2, 1))]
    parts = ['<div class="swot">']
    for key, title, items in quads:
        cleaned = [re.sub(r"^[SWOT]\d+\.\s*", "", it) for it in items]
        lis = "".join(f"<li>{inline(it)}</li>" for it in cleaned)
        parts.append(f'<div class="{key}"><h4>{inline(title)}</h4><ol>{lis}</ol></div>')
    parts.append("</div>")
    return "\n".join(parts)


def parse_blocks(lines):
    """MD 줄 → (종류, 내용) 블록 목록."""
    blocks, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            lang = line[3:].strip()
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].startswith("```"):
                buf.append(lines[j])
                j += 1
            blocks.append(("code", (lang, "\n".join(buf))))
            i = j + 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            blocks.append((f"h{len(m.group(1))}", m.group(2).strip()))
            i += 1
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) and is_sep(lines[i + 1]):
            rows = [split_row(line)]
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append(split_row(lines[j]))
                j += 1
            blocks.append(("table", rows))
            i = j
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.", line))
            items = []
            j = i
            while j < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[j]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[j]))
                j += 1
            blocks.append(("ol" if ordered else "ul", items))
            i = j
            continue
        if line.startswith(">"):
            buf = []
            j = i
            while j < len(lines) and lines[j].startswith(">"):
                buf.append(lines[j].lstrip("> ").rstrip())
                j += 1
            blocks.append(("quote", " ".join(buf)))
            i = j
            continue
        buf = [line.strip()]
        j = i + 1
        while j < len(lines) and lines[j].strip() and not re.match(r"^(#|\||```|>|\s*([-*]|\d+\.)\s)", lines[j]):
            buf.append(lines[j].strip())
            j += 1
        blocks.append(("p", " ".join(buf)))
        i = j
    return blocks


def load_sources(path: Path):
    rows = []
    lines = path.read_text(encoding="utf-8").splitlines()
    for k, line in enumerate(lines):
        if line.lstrip().startswith("|") and k + 1 < len(lines) and is_sep(lines[k + 1]):
            head = split_row(line)
            j = k + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append(dict(zip(head, split_row(lines[j]))))
                j += 1
            break
    return rows


def render_sources(rows):
    items = []
    expected = 1
    for r in rows:
        num = re.sub(r"\D", "", r.get("번호", ""))
        if num and int(num) != expected:
            sys.exit(f"sources.md 번호가 {expected}이어야 하는데 {num}입니다. 번호를 1부터 빠짐없이 매기세요.")
        expected += 1
        title = r.get("제목", "")
        org = r.get("기관·매체", r.get("기관", ""))
        date = r.get("발행일(기준)", r.get("발행일", ""))
        url = r.get("URL", "")
        checked = r.get("확인일", "")
        level = r.get("확인 수준", "")
        link = f' <a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(url)}</a>' if url.startswith("http") else ""
        items.append(f"<li>{inline(org)}. ({inline(date)}). <i>{inline(title)}</i>.{link} — 확인일 {inline(checked)}, {inline(level)}</li>")
    return '<ol class="sources" id="sources">\n' + "\n".join(items) + "\n</ol>"


def build(md_path: Path, sources_path, out_path: Path):
    md = md_path.read_text(encoding="utf-8").splitlines()
    blocks = parse_blocks(md)
    tpl = TEMPLATE.read_text(encoding="utf-8")

    title, cover_meta = "시장조사 보고서", ""
    if blocks and blocks[0][0] == "h1":
        title = blocks.pop(0)[1]
        if blocks and blocks[0][0] == "p":
            cover_meta = blocks.pop(0)[1]

    target_names = set()
    m = re.match(r"^([^\s(（]+)", title)
    if m:
        target_names.add(m.group(1))

    positioning = None
    sections, cur = [], None
    cover_pre = None
    k = 0
    while k < len(blocks):
        kind, val = blocks[k]
        if kind == "h2":
            cur = {"title": val, "html": []}
            sections.append(cur)
            k += 1
            continue
        if cur is None:  # 첫 장 앞의 내용(학교용 표지 정보 표, 범례 등)은 표지에 붙인다
            cur = {"title": None, "html": [], "cover": True}
            cover_pre = cur
        if kind == "h3":
            cur["html"].append(f"<h3>{inline(val)}</h3>")
        elif kind == "h4":
            cur["html"].append(f"<h4>{inline(val)}</h4>")
        elif kind == "table":
            nxt = blocks[k + 1] if k + 1 < len(blocks) else None
            if (val[0][:2] and val[0][0].startswith("S") and len(val[0]) == 2 and nxt and nxt[0] == "table"
                    and nxt[1][0][0].startswith("O") and len(nxt[1][0]) == 2):
                cur["html"].append(swot_cards(val, nxt[1]))
                k += 2
                continue
            cur["html"].append(render_table(val, target_names))
        elif kind in ("ul", "ol"):
            cls = ' class="summary"' if cur["title"] and "요약" in cur["title"] and kind == "ol" else ""
            lis = "".join(f"<li>{inline(x)}</li>" for x in val)
            cur["html"].append(f"<{kind}{cls}>{lis}</{kind}>")
        elif kind == "quote":
            cur["html"].append(f'<p class="map-note">{inline(val)}</p>')
        elif kind == "code" and val[0] == "positioning":
            try:
                positioning = json.loads(val[1])
            except json.JSONDecodeError as e:
                sys.exit(f"positioning JSON 오류: {e}")
            cur["html"].append('<div class="map-box"><svg id="posmap" viewBox="0 0 620 560" role="img" aria-label="포지셔닝 맵"></svg><p class="map-note" id="map-note"></p></div>')
        elif kind == "code":
            cur["html"].append(f"<pre>{html.escape(val[1])}</pre>")
        elif kind == "p":
            if val.startswith("**결론") or (val.startswith("**") and val.endswith("**") and cur["html"] == []):
                cur["html"].append(f'<p class="lead">{inline(val.strip("*"))}</p>')
            elif val.startswith("표에서 읽히는 것"):
                body = re.sub(r"^표에서 읽히는 것\s*[:：]\s*", "", val)
                cur["html"].append(f'<p class="reading">{inline(body)}</p>')
            else:
                cur["html"].append(f"<p>{inline(val)}</p>")
        k += 1

    # 출처 페이지
    sources_html = ""
    if sources_path:
        rows = load_sources(sources_path)
        sources_html = f'<section class="page" id="sources-page">\n<h2>출처</h2>\n{render_sources(rows)}\n</section>'
        sections = [s for s in sections if s["title"] != "출처"]

    # 표지 위 작은 제목: 목적에 맞춘다
    kicker = "시장조사 보고서"
    if "목적: 학교" in cover_meta or "목적: 과제" in cover_meta:
        kicker = "과제 보고서"
    elif "목적: 실무" in cover_meta:
        kicker = "경쟁사 분석 보고"
    cover_extra = "\n".join(cover_pre["html"]) if cover_pre else ""
    parts = [f'<section class="page cover">\n<div class="kicker">{kicker}</div>\n<h1>{inline(title)}</h1>\n<div class="meta">{inline(cover_meta)}</div>\n{cover_extra}\n</section>',
             '<section class="page" id="toc-page">\n<h2 data-notoc>목차</h2>\n<nav id="toc"></nav>\n</section>']
    for s in sections:
        head = f"<h2>{inline(s['title'])}</h2>\n" if s["title"] else ""
        parts.append(f'<section class="page">\n{head}' + "\n".join(s["html"]) + "\n</section>")
    if sources_html:
        parts.append(sources_html)

    main_html = '<main id="report">\n' + "\n\n".join(parts) + "\n</main>"
    out = re.sub(r'<main id="report">.*?</main>', lambda _: main_html, tpl, count=1, flags=re.S)
    out = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", out, count=1)
    out = re.sub(r"<!--\s*=+ 채우는 법.*?-->\n?", "", out, count=1, flags=re.S)
    if positioning is not None:
        data = json.dumps(positioning, ensure_ascii=False, indent=2)
        out = re.sub(r'(<script type="application/json" id="positioning-data">).*?(</script>)',
                     lambda m_: m_.group(1) + "\n" + data + "\n" + m_.group(2), out, count=1, flags=re.S)
    else:
        out = re.sub(r'<script type="application/json" id="positioning-data">.*?</script>',
                     '<script type="application/json" id="positioning-data">{"brands":[]}</script>', out, count=1, flags=re.S)

    leftovers = [w for w in ("브랜드 A", "예시 경쟁", "템플릿 안내") if w in out.split('<main id="report">', 1)[1]]
    if leftovers:
        print("경고: 예시 문구가 남아 있습니다:", ", ".join(leftovers), file=sys.stderr)

    # 각주 점검
    if sources_path:
        n_src = len(load_sources(sources_path))
        used = {int(x) for x in re.findall(r"\[(\d{1,3})\]", "\n".join(md))}
        missing = sorted(u for u in used if u > n_src or u < 1)
        unused = sorted(set(range(1, n_src + 1)) - used)
        if missing:
            print(f"경고: 출처 목록에 없는 각주 번호: {missing}", file=sys.stderr)
        if unused:
            print(f"참고: 본문에서 쓰이지 않은 출처 번호: {unused}", file=sys.stderr)

    out_path.write_text(out, encoding="utf-8")
    print(f"만들었습니다: {out_path}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report_md")
    ap.add_argument("--sources", help="sources.md 경로(기본: report.md와 같은 폴더의 sources.md)")
    ap.add_argument("--out", help="출력 경로(기본: report.md와 같은 폴더의 report.html)")
    a = ap.parse_args()
    md = Path(a.report_md)
    src = Path(a.sources) if a.sources else md.with_name("sources.md")
    out = Path(a.out) if a.out else md.with_name("report.html")
    build(md, src if src.exists() else None, out)


if __name__ == "__main__":
    main()
