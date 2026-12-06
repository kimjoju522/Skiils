"""Small helper for authoring structured ppt-making deck SVGs.

Every page has one Master background, then Layout atoms (decoration, fixed shapes),
then placeholder slots. Order is enforced at render time so paint order always passes
svg_quality_checker. Text uses PPT-safe Korean fonts (Malgun Gothic) so decks open
the same on Windows; Macs fall back to Apple SD Gothic Neo.
"""
import os
from xml.sax.saxutils import escape

KR = "'Malgun Gothic', Arial, sans-serif"
NUM = "Arial, 'Malgun Gothic', sans-serif"


def _attrs(d):
    return "".join(f' {k.replace("_", "-")}="{v}"' for k, v in d.items() if v is not None)


def tspan_text(id, x, y, lines, size, fill, weight=400, anchor=None, lh=None, font=KR, ls=None, carrier=True, opacity=None):
    """lines: str | list of str | (text, {attrs}) | (text, {attrs}, 'inline')."""
    if isinstance(lines, str):
        lines = [lines]
    lh = lh or round(size * 1.4)
    parts = []
    single = len(lines) == 1 and isinstance(lines[0], str)
    for k, ln in enumerate(lines):
        if single:
            parts.append(escape(ln))
            break
        if isinstance(ln, tuple):
            t, at = ln[0], dict(ln[1])
            if len(ln) > 2:
                parts.append(f"<tspan{_attrs(at)}>{escape(t)}</tspan>")
                continue
            at.setdefault("dy", "0" if k == 0 else str(lh))
            parts.append(f'<tspan x="{x}"{_attrs(at)}>{escape(t)}</tspan>')
        else:
            parts.append(f'<tspan x="{x}" dy="{0 if k == 0 else lh}">{escape(ln)}</tspan>')
    c = ' data-pptx-carrier="true"' if carrier else ""
    a = {"text-anchor": anchor, "letter-spacing": ls, "fill-opacity": opacity}
    return (f'<text id="{id}"{c} x="{x}" y="{y}" fill="{fill}" font-family="{font}" '
            f'font-size="{size}" font-weight="{weight}"{_attrs(a)}>{"".join(parts)}</text>')


class Page:
    def __init__(self, master, master_name, layout, layout_name, bg):
        self.head = (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg"\n'
                     f'  width="__W__" height="__H__" viewBox="0 0 __W__ __H__"\n'
                     f'  data-pptx-master="{master}" data-pptx-master-name="{master_name}"\n'
                     f'  data-pptx-layout="{layout}" data-pptx-layout-name="{layout_name}">\n')
        self.bg = bg
        self.layout_bg = None
        self.defs, self.atoms, self.slots = [], [], []
        self.idx = 0
        self.size = (1280, 720)

    # ---- layout atoms -------------------------------------------------
    def _atom(self, tag, id, **kw):
        self.atoms.append(f'  <{tag} id="{id}"{_attrs(kw)}\n    data-pptx-layer="layout" data-pptx-editable="false"/>')

    def layout_background(self, fill):
        self.layout_bg = fill

    def rect(self, id, x, y, w, h, fill, rx=None, **kw):
        self._atom("rect", id, x=x, y=y, width=w, height=h, rx=rx, fill=fill, **kw)

    def circle(self, id, cx, cy, r, fill, **kw):
        self._atom("circle", id, cx=cx, cy=cy, r=r, fill=fill, **kw)

    def ellipse(self, id, cx, cy, rx, ry, fill, **kw):
        self._atom("ellipse", id, cx=cx, cy=cy, rx=rx, ry=ry, fill=fill, **kw)

    def line(self, id, x1, y1, x2, y2, stroke, sw=1, **kw):
        self._atom("line", id, x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, stroke_width=sw, **kw)

    def path(self, id, d, fill="none", **kw):
        self._atom("path", id, d=d, fill=fill, **kw)

    def image(self, id, href, x, y, w, h):
        self._atom("image", id, x=x, y=y, width=w, height=h, href=f"../images/{href}", preserveAspectRatio="none")

    def label(self, id, x, y, text, size, fill, weight=400, anchor=None, font=KR, ls=None):
        """Fixed decorative text that belongs to the Layout (e.g. arrows, tiny tags)."""
        a = {"text-anchor": anchor, "letter-spacing": ls}
        self.atoms.append(f'  <text id="{id}" x="{x}" y="{y}" fill="{fill}" font-family="{font}" font-size="{size}" '
                          f'font-weight="{weight}"{_attrs(a)}\n    data-pptx-layer="layout" data-pptx-editable="false">{escape(text)}</text>')

    def gradient(self, raw):
        self.defs.append(raw)

    # ---- slots ----------------------------------------------------------
    @staticmethod
    def _fit(bounds, x, y, lines, size, lh=None, **_):
        """Grow the slot frame vertically so the carrier text always fits inside it."""
        bx, by, bw, bh = (float(v) for v in bounds.split())
        if isinstance(lines, str):
            lines = [lines]
        lh = lh or round(size * 1.4)
        total, big = 0.0, float(size)
        for k, ln in enumerate(lines):
            at = ln[1] if isinstance(ln, tuple) else {}
            big = max(big, float(at.get("font-size", size)))
            if k and not (isinstance(ln, tuple) and len(ln) > 2):
                total += float(at.get("dy", lh))
        top, bottom = y - big * 1.0 - 4, y + total + big * 0.32 + 4
        ny, nb = min(by, top), max(by + bh, bottom)
        r = lambda v: ("%.2f" % v).rstrip("0").rstrip(".")
        return f"{r(bx)} {r(ny)} {r(bw)} {r(nb - ny)}"

    def slot(self, id, ph, bounds, *targs, **tkw):
        names = ["x", "y", "lines", "size"]
        kw = dict(zip(names, targs))
        kw.update({k: v for k, v in tkw.items() if k == "lh"})
        bounds = self._fit(bounds, **kw)
        idx = None
        if ph != "title":
            self.idx += 1
            idx = self.idx
        i = f' data-pptx-idx="{idx}"' if idx else ""
        self.slots.append(f'  <g id="{id}-slot" data-pptx-placeholder="{ph}"{i}\n    data-pptx-bounds="{bounds}">\n'
                          f'    {tspan_text(id + "-carrier", *targs, **tkw)}\n  </g>')

    def proxy(self, id, bounds, inner):
        self.idx += 1
        body = "\n".join("    " + e for e in inner)
        self.slots.append(f'  <g id="{id}-slot" data-pptx-placeholder="object" data-pptx-idx="{self.idx}" data-pptx-binding="proxy"\n'
                          f'    data-pptx-bounds="{bounds}">\n{body}\n  </g>')

    def render(self):
        w, h = self.size
        out = [self.head.replace("__W__", str(w)).replace("__H__", str(h))]
        if self.defs:
            out.append("  <defs>\n" + "\n".join("    " + d for d in self.defs) + "\n  </defs>")
        out.append(f'  <rect id="master-background" x="0" y="0" width="{w}" height="{h}" fill="{self.bg}"\n'
                   f'    data-pptx-layer="master" data-pptx-editable="false"/>')
        if self.layout_bg:
            out.append(f'  <rect id="layout-background" x="0" y="0" width="{w}" height="{h}" fill="{self.layout_bg}"\n'
                       f'    data-pptx-layer="layout" data-pptx-editable="false"/>')
        out += self.atoms + self.slots
        return "\n".join(out) + "\n</svg>\n"


def write(deck_id, pages):
    d = os.path.join("ppt-making/templates/local/decks", deck_id, "templates")
    os.makedirs(d, exist_ok=True)
    for name, page in pages.items():
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            f.write(page.render())
    print(f"{deck_id}: {len(pages)} pages")
