"""print.py: the letters printed on the faculty's shirt, as outlines -> engine/print.js. Outlines can bend with the cloth and boil with the drawing; type set by the browser cannot.
.venv/bin/python films/linh-series/tools/print.py   (needs fonttools; Montserrat and Barlow Condensed, both SIL OFL 1.1, in fonts/)"""
import json
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.basePen import BasePen
B = Path(__file__).resolve().parents[1]
class Flat(BasePen):   # contours as points, y down, 1000 units to the em
    def __init__(s, gs, n): super().__init__(gs); s.out = []; s.n = n
    def _moveTo(s, p): s.c = [p]
    def _lineTo(s, p): s.c.append(p)
    def _curveToOne(s, a, b, c):
        p = s.c[-1]; s.c += [tuple((1-t)**3*p[i]+3*(1-t)**2*t*a[i]+3*(1-t)*t*t*b[i]+t**3*c[i] for i in (0, 1)) for t in [k/s.n for k in range(1, s.n+1)]]
    def _qCurveToOne(s, a, b):
        p = s.c[-1]; s.c += [tuple((1-t)**2*p[i]+2*(1-t)*t*a[i]+t*t*b[i] for i in (0, 1)) for t in [k/s.n for k in range(1, s.n+1)]]
    def _closePath(s): s.c[0] == s.c[-1] and s.c.pop(); s.out.append(s.c)
def line(txt, wt, n, font=None):   # font: a file with one weight only, else Montserrat at weight wt
    f = TTFont(B/"fonts"/font) if font else instantiateVariableFont(TTFont(B/"fonts/Montserrat.ttf"), {"wght": wt}); gs, cm, hm, x, out = f.getGlyphSet(), f.getBestCmap(), f["hmtx"], 0, []
    for ch in txt:
        g = cm[ord(ch)]; pen = Flat(gs, n); gs[g].draw(pen); w = hm[g][0]
        if ch != " ": out.append([round(x+w/2), [[c for p in q for c in (round(p[0]-w/2), round(-p[1]))] for q in pen.out]])   # each letter round its own middle
        x += w
    return {"w": x, "g": out}
T = {"khoa": line("KHOA LUẬT", 800, 4), "truong": line("TRƯỜNG ĐẠI HỌC KINH TẾ", 700, 2), "dn": line("ĐẠI HỌC ĐÀ NẴNG", 700, 2), "motto": line("TỰ CHỦ - NHÂN VĂN - LẼ PHẢI", 700, 2), "uni": line("UNIVERSITY OF ECONOMICS", 700, 2), "law": line("FACULTY OF LAW", 700, 2), "udn": line("UDN", 800, 2),
     # the second cut of the shirt: a face that is narrow by design, so the long line is not squeezed
     "khoa2": line("KHOA LUẬT", 0, 4, "BarlowCondensed-800.ttf"), "truong2": line("TRƯỜNG ĐẠI HỌC KINH TẾ", 0, 3, "BarlowCondensed-700.ttf"), "dn2": line("ĐẠI HỌC ĐÀ NẴNG", 0, 3, "BarlowCondensed-700.ttf")}
o = "// print.js — made by tools/print.py: letters as outlines. w: width of the line, g: [middle, [contour, …]] per letter; 1000 units to the em, capitals 700 high, baseline 0, y down. Montserrat and Barlow Condensed, SIL OFL 1.1\nexport default "+json.dumps(T, separators=(",", ":"))+";\n"
(B/"engine/print.js").write_text(o, "utf-8"); print(len(o), {k: (v["w"], sum(len(c)//2 for g in v["g"] for c in g[1])) for k, v in T.items()})
