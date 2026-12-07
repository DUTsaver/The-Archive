# -*- coding: utf-8 -*-
"""
为《拓扑学基础》文章生成配图。

本文不强行引入 matplotlib 依赖，而是直接手写干净的 SVG。
SVG 是矢量图，放大不糊、文件小、风格可精确控制，非常适合拓扑示意图。

生成到: archives/拓扑学基础/assets/       (运行时以仓库根为基准)
"""
import os
from pathlib import Path

# ---------- 调色板（与站点编辑风格一致） ----------
INK   = "#2b2823"
MUTED = "#8a857b"
SOFT  = "#9b958b"
ACCENT= "#8c2d40"
PAPER = "#fffdf8"
BG    = "#f2eee6"
BLUE  = "#3a7bc8"
BLUE_D= "#1e5fa8"
ORANGE= "#e67e22"
GREEN = "#27ae60"
PURPLE= "#5b2c83"
GRAY  = "#5d6d7e"

REPO = Path(__file__).resolve().parent.parent.parent   # -> repo root
ASSETS = REPO / "Archives" / "拓扑学基础" / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def write(name, svg):
    path = ASSETS / name
    path.write_text(svg, encoding="utf-8")
    print("wrote", path.relative_to(REPO))


# ======================================================================
# 图 1：4 点集合上的三种拓扑对比
# ======================================================================
def fig_topologies():
    def bubble(cx, cy, label, color):
        return (
            f'<circle cx="{cx}" cy="{cy}" r="17" fill="{color}"/>'
            f'<text x="{cx}" y="{cy+4}" font-size="16" fill="#fff" '
            f'font-family="Heiti TC, sans-serif" text-anchor="middle">{label}</text>'
        )

    def panel(x, title, sub, pts, note):
        parts = []
        parts.append(
            f'<text x="{x+120}" y="60" font-size="19" font-weight="700" '
            f'text-anchor="middle" fill="{INK}" font-family="Songti SC, serif">'
            f'{title}</text>'
        )
        parts.append(
            f'<text x="{x+120}" y="84" font-size="12" text-anchor="middle" '
            f'fill="{MUTED}" font-family="Heiti TC, sans-serif">{sub}</text>'
        )
        # points
        labels = "abcd"
        coords = [(x+55,220),(x+185,220),(x+55,330),(x+185,330)]
        for (px,py),lab in zip(coords, labels):
            parts.append(bubble(px,py,lab, pts[labels.index(lab)]))
        # note box
        parts.append(
            f'<rect x="{x+20}" y="380" width="200" height="{70+8*note.count(chr(10))}" '
            f'rx="10" fill="#fff" stroke="#e4ded2"/>'
        )
        ny = 404
        note = "\n".join(line.strip() for line in note)
        for line in note.split("\n"):
            parts.append(
                f'<text x="{x+32}" y="{ny}" font-size="11.5" fill="{GRAY}" '
                f'font-family="Heiti TC, sans-serif">{line.strip()}</text>'
            )
            ny += 16
        return "".join(parts)

    # colors per panel
    dis = [BLUE]*4
    chain_colors = [BLUE_D, ORANGE, GREEN, PURPLE]
    tri = [PURPLE]*4

    note1 = ("τ = P(X)，每个子集都开", "任意函数都连续", "最「细」的拓扑")
    note2 = ("τ = {∅,{a},{a,b},{a,b,c},X}", "开集构成嵌套链", "{b} 不开")
    note3 = ("τ = {∅, X}", "所有点黏在一起", "无法分辨 · 最「粗」")

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="490" viewBox="0 0 760 490">
  <rect width="760" height="490" fill="{BG}"/>
  <text x="20" y="34" font-size="15" fill="{MUTED}" font-family="Heiti TC, sans-serif">同一个集合 X = {{a,b,c,d}}，三种「开集族」</text>
  {panel(0,  "① 离散拓扑（最细）",  "τ = P(X)", dis, note1)}
  {panel(255,"② 非平凡拓扑",       "τ = {∅,{a},{a,b},{a,b,c},X}", chain_colors, note2)}
  {panel(510,"③ 平凡拓扑（最粗）", "τ = {∅, X}", tri, note3)}
</svg>'''
    write("fig-topologies.svg", svg)


# ======================================================================
# 图 2：连续映射 —— 开集的原像也开
# ======================================================================
def fig_continuous():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360">
  <rect width="640" height="360" fill="{BG}"/>

  <!-- X blob -->
  <ellipse cx="150" cy="180" rx="105" ry="120" fill="#eef1f6" stroke="{GRAY}"/>
  <text x="150" y="60" font-size="20" font-weight="700" fill="{BLUE_D}" text-anchor="middle" font-family="Heiti TC, sans-serif">X</text>

  <!-- Y blob -->
  <ellipse cx="485" cy="180" rx="105" ry="120" fill="#fdf3e6" stroke="{GRAY}"/>
  <text x="485" y="320" font-size="20" font-weight="700" fill="{ORANGE}" text-anchor="middle" font-family="Heiti TC, sans-serif">Y</text>

  <!-- preimage of V in X -->
  <ellipse cx="150" cy="170" rx="62" ry="80" fill="{ACCENT}" opacity="0.30"/>
  <text x="150" y="170" font-size="13" fill="{ACCENT}" text-anchor="middle" font-weight="700" font-family="Heiti TC, sans-serif">f⁻¹(V)</text>

  <!-- V in Y -->
  <ellipse cx="485" cy="170" rx="62" ry="80" fill="{ORANGE}" opacity="0.35"/>
  <text x="485" y="170" font-size="13" fill="{INK}" text-anchor="middle" font-weight="700" font-family="Heiti TC, sans-serif">V</text>

  <!-- arrow f -->
  <line x1="255" y1="180" x2="378" y2="180" stroke="{INK}" stroke-width="3" marker-end="url(#arw)"/>
  <text x="316" y="160" font-size="16" fill="{INK}" text-anchor="middle" font-style="italic" font-family="Georgia, serif">f</text>

  <!-- dashed from preimage to V -->
  <line x1="212" y1="170" x2="423" y2="170" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arwo)"/>

  <defs>
    <marker id="arw" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{INK}"/>
    </marker>
    <marker id="arwo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/>
    </marker>
  </defs>

  <text x="320" y="30" font-size="13.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">连续 ⇔ 每个开集的原像仍开</text>
  <text x="320" y="348" font-size="11.5" fill="{SOFT}" text-anchor="middle" font-family="Heiti TC, sans-serif">「开」的传递是逆向的 —— 看原像，不是像</text>
</svg>'''
    write("fig-continuous.svg", svg)


# ======================================================================
# 图 3：甜甜圈 ⇔ 咖啡杯（4 帧同胚）
# ======================================================================
def fig_donut_cup():
    def donut(cx, cy, r=42, color=PURPLE):
        outer = (cx, cy, r, r)
        inner = (cx, cy, r*0.45, r*0.45)
        return (
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.45}" fill="{BG}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.30}" fill="{color}"/>'
        )
    def blob(cx, cy):
        # rough cup silhouette (side)
        return (
            f'<path d="M {cx-20},{cy-40} C {cx-22},{cy-10} {cx-18},{cy+22} {cx-6},{cy+34} '
            f'L {cx+14},{cy+34} C {cx+24},{cy+20} {cx+26},{cy-8} {cx+24},{cy-40} Z" fill="{PURPLE}"/>'
            f'<path d="M {cx+22},{cy-26} a 16 14 0 1 0 0.1 0" fill="none" stroke="{PURPLE}" stroke-width="9"/>'
        )

    frames = [
        (donut(110,200),  "① 甜甜圈 T²", "环形对称\n显式中央洞"),
        (donut(290,200),  "② 一侧加厚", "捏成杯身①"),
        (blob(470,200),   "③ 拉出把手", "洞→把手中的洞"),
        (blob(650,210),   "④ 咖啡杯", "洞仍保留"),
    ]
    blocks=[]
    for x,(body,capt,note) in enumerate(frames):
        bx = 20 + x*165
        blocks.append(f'<g>{body}</g>')
        blocks.append(f'<text x="{bx+65}" y="60" font-size="14" font-weight="700" fill="{INK}" text-anchor="middle" font-family="Songti SC, serif">{capt}</text>')
        ny=296
        for ln in note.split("\n"):
            blocks.append(f'<text x="{bx+65}" y="{ny}" font-size="10.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">{ln}</text>')
            ny+=13
    # arrows between frames
    arrows = "".join(
        f'<line x1="{175+i*165}" y1="200" x2="{185+i*165+14}" y2="200" stroke="{MUTED}" stroke-width="2" marker-end="url(#ar)"/>'
        for i in range(3)
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="700" height="330" viewBox="0 0 700 330">
  <rect width="700" height="330" fill="{BG}"/>
  {''.join(blocks)}
  {arrows}
  <defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>
  <text x="350" y="42" font-size="13" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">连续形变：洞始终保留 → 亏格 g = 1 是拓扑不变量</text>
</svg>'''
    write("fig-donut-cup.svg", svg)


# ======================================================================
# 图 4：紧致性 —— 有限子覆盖
# ======================================================================
def fig_compact():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="330" viewBox="0 0 680 330">
  <rect width="680" height="330" fill="{BG}"/>

  <!-- K: closed disk with open-set blobs covering -->
  <!-- many small ellipses covering -->
  <rect x="20" y="80" width="280" height="200" rx="14" fill="none" stroke="{GRAY}"/>
  <text x="160" y="70" font-size="13" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">开覆盖 U_α（无穷多个）</text>
  <ellipse cx="70"  cy="120" rx="55" ry="40" fill="{BLUE}" opacity="0.35"/>
  <ellipse cx="150" cy="110" rx="55" ry="42" fill="{BLUE}" opacity="0.35"/>
  <ellipse cx="230" cy="125" rx="55" ry="40" fill="{BLUE}" opacity="0.35"/>
  <ellipse cx="60"  cy="205" rx="58" ry="42" fill="{BLUE}" opacity="0.35"/>
  <ellipse cx="160" cy="215" rx="58" ry="42" fill="{BLUE}" opacity="0.35"/>
  <ellipse cx="250" cy="210" rx="58" ry="42" fill="{BLUE}" opacity="0.35"/>
  <ellipse cx="110" cy="280" rx="70" ry="42" fill="{BLUE}" opacity="0.35"/>
  <ellipse cx="220" cy="275" rx="65" ry="40" fill="{BLUE}" opacity="0.35"/>
  <circle cx="160" cy="185" r="52" fill="{INK}"/>
  <text x="160" y="190" font-size="15" fill="#fff" text-anchor="middle" font-weight="700" font-family="Heiti TC, sans-serif">K</text>

  <!-- arrow -->
  <line x1="315" y1="180" x2="400" y2="180" stroke="{INK}" stroke-width="3" marker-end="url(#ar2)"/>
  <text x="357" y="160" font-size="14" fill="{INK}" text-anchor="middle" font-family="Heiti TC, sans-serif">瘦身</text>

  <!-- finite subcover -->
  <rect x="420" y="80" width="240" height="200" rx="14" fill="none" stroke="{GREEN}"/>
  <text x="540" y="70" font-size="13" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">有限子覆盖 U_1..U_n</text>
  <circle cx="470" cy="130" r="45" fill="{GREEN}" opacity="0.40"/>
  <circle cx="550" cy="120" r="45" fill="{GREEN}" opacity="0.40"/>
  <circle cx="625" cy="145" r="45" fill="{GREEN}" opacity="0.40"/>
  <circle cx="470" cy="235" r="45" fill="{GREEN}" opacity="0.40"/>
  <circle cx="555" cy="240" r="45" fill="{GREEN}" opacity="0.40"/>
  <circle cx="625" cy="235" r="45" fill="{GREEN}" opacity="0.35"/>
  <circle cx="540" cy="185" r="52" fill="{INK}"/>
  <text x="540" y="190" font-size="15" fill="#fff" text-anchor="middle" font-weight="700" font-family="Heiti TC, sans-serif">K</text>

  <defs><marker id="ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>
  <text x="340" y="320" font-size="12.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">紧致 ⇔ 任意开覆盖都能「瘦身」成有限子覆盖 —— 把无穷折叠回有限</text>
</svg>'''
    write("fig-compact.svg", svg)


# ======================================================================
# 图 5：S¹ ≇ [0,1] —— 挖点法
# ======================================================================
def fig_punctured():
    # left: circle with a point removed -> arc
    # right: interval with interior point removed -> two segments
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="300" viewBox="0 0 640 300">
  <rect width="640" height="300" fill="{BG}"/>

  <!-- S^1 minus p: open arc -->
  <g>
    <text x="150" y="60" font-size="12.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">S¹ 挖去一点 p</text>
    <circle cx="150" cy="175" r="80" fill="none" stroke="{SOFT}" stroke-width="2" stroke-dasharray="3 5" opacity="0.6"/>
    <path d="M 230 175 A 80 80 0 1 1 70 175" fill="none" stroke="{BLUE_D}" stroke-width="8" stroke-linecap="round"/>
    <circle cx="150" cy="175" r="6" fill="{INK}"/>
    <text x="150" y="172" font-size="11" fill="{INK}" text-anchor="middle" font-weight="700">p</text>
    <text x="150" y="290" font-size="12" fill="{BLUE_D}" text-anchor="middle" font-family="Heiti TC, sans-serif">仍连通（1 段开弧）</text>
  </g>

  <!-- [0,1] minus 1/2 -->
  <g>
    <text x="480" y="60" font-size="12.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">[0,1] 挖去内点 ½</text>
    <line x1="400" y1="160" x2="470" y2="160" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/>
    <line x1="490" y1="160" x2="560" y2="160" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/>
    <circle cx="480" cy="160" r="7" fill="{INK}"/>
    <text x="480" y="148" font-size="11" fill="{INK}" text-anchor="middle" font-weight="700">½</text>
    <text x="480" y="290" font-size="12" fill="{ORANGE}" text-anchor="middle" font-family="Heiti TC, sans-serif">分成 2 段</text>
  </g>

  <text x="320" y="30" font-size="13" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">连通分支数是拓扑不变量 —— 挖一点后比较</text>
</svg>'''
    write("fig-punctured.svg", svg)


# ======================================================================
# 图 6：正方形 → 环面（4 步粘合）
# ======================================================================
def fig_square_torus():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="340" viewBox="0 0 680 340">
  <rect width="680" height="340" fill="{BG}"/>

  <!-- 1: square with edge labels -->
  <g>
    <rect x="40" y="110" width="120" height="120" fill="#fff" stroke="{INK}" stroke-width="2.5"/>
    <!-- top/bottom = a ; left/right = b -->
    <text x="100" y="102" font-size="13" fill="{BLUE_D}" text-anchor="middle" font-style="italic">a</text>
    <text x="100" y="250" font-size="13" fill="{BLUE_D}" text-anchor="middle" font-style="italic">a</text>
    <text x="30" y="170" font-size="13" fill="{ORANGE}" text-anchor="middle" font-style="italic">b</text>
    <text x="172" y="170" font-size="13" fill="{ORANGE}" text-anchor="middle" font-style="italic">b</text>
    <text x="100" y="290" font-size="11.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">① 正方形</text>
  </g>

  <!-- 2: cylinder -->
  <g>
    <ellipse cx="300" cy="118" rx="42" ry="12" fill="none" stroke="{BLUE_D}" stroke-width="2.5"/>
    <ellipse cx="300" cy="232" rx="42" ry="12" fill="none" stroke="{BLUE_D}" stroke-width="2.5"/>
    <line x1="258" y1="118" x2="258" y2="232" stroke="{BLUE_D}" stroke-width="2.5"/>
    <line x1="342" y1="118" x2="342" y2="232" stroke="{BLUE_D}" stroke-width="2.5"/>
    <text x="258" y="135" font-size="12" fill="{BLUE_D}" text-anchor="middle" font-style="italic">a</text>
    <text x="342" y="135" font-size="12" fill="{BLUE_D}" text-anchor="middle" font-style="italic">a</text>
    <text x="300" y="290" font-size="11.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">② 粘合上下 → 圆柱</text>
  </g>

  <!-- 3: bend -->
  <g>
    <ellipse cx="460" cy="175" rx="55" ry="14" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>
    <path d="M 405 175 C 405 90, 515 90, 515 175" fill="none" stroke="{GRAY}" stroke-width="2.5"/>
    <text x="460" y="290" font-size="11.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">③ 圆柱两端弯近</text>
  </g>

  <!-- 4: torus -->
  <g>
    <circle cx="610" cy="175" r="46" fill="none" stroke="{BLUE_D}" stroke-width="6"/>
    <circle cx="610" cy="175" r="20" fill="{BG}" stroke="{BLUE_D}" stroke-width="6"/>
    <text x="610" y="290" font-size="11.5" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">④ 环面 T²</text>
  </g>

  <text x="340" y="40" font-size="13" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">粘合语言：把线段、正方形的边按箭头方向粘起来 → 圆、圆柱、环面…</text>
</svg>'''
    write("fig-square-torus.svg", svg)


# ======================================================================
# 图 7：Euler 示性数（四面体 / 立方体 / 环面同胚关系）
# ======================================================================
def fig_euler():
    # tetrahedron projected
    def tetra(cx, cy):
        f = ACCENT
        pts = {
            "A":(cx,   cy-55), "B":(cx-50,cy+25), "C":(cx+50,cy+25), "D":(cx,  cy+5)
        }
        edges = [("A","B"),("A","C"),("A","D"),("B","C"),("B","D"),("C","D")]
        out=[]
        for a,b in edges:
            out.append(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="{INK}" stroke-width="2.5"/>')
        for k,(x,y) in pts.items():
            out.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{INK}"/>')
        return "".join(out)

    def cube(cx, cy):
        w=66; h=66; ox=16; oy=-14
        corners = {"f1":(cx,cy),"f2":(cx+w,cy),"f3":(cx+w,cy+h),"f4":(cx,cy+h),
                   "b1":(cx+ox,cy+oy),"b2":(cx+w+ox,cy+oy),"b3":(cx+w+ox,cy+h+oy),"b4":(cx+ox,cy+h+oy)}
        faces=[("f1","f2","f3","f4"),("b1","b2","b3","b4"),
               ("f1","f2","b2","b1"),("f4","f3","b3","b4"),
               ("f1","f4","b4","b1"),("f2","f3","b3","b2")]
        out=[]
        for q in faces:
            p=[corners[k] for k in q]
            out.append('<polygon points="'+ " ".join(f"{x},{y}" for x,y in p) + f'" fill="none" stroke="{INK}" stroke-width="2.5"/>')
        return "".join(out)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="700" height="300" viewBox="0 0 700 300">
  <rect width="700" height="300" fill="{BG}"/>

  <text x="118" y="60" font-size="14" font-weight="700" fill="{INK}" text-anchor="middle" font-family="Songti SC, serif">四面体 ≅ S²</text>
  <g transform="translate(0,6)">{tetra(118,150)}</g>
  <text x="118" y="240" font-size="12" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">V−E+F = 4−6+4 = 2</text>

  <text x="330" y="60" font-size="14" font-weight="700" fill="{INK}" text-anchor="middle" font-family="Songti SC, serif">立方体 ≅ S²</text>
  <g transform="translate(264,65)">{cube(64,64)}</g>
  <text x="330" y="240" font-size="12" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">V−E+F = 8−12+6 = 2</text>

  <g>
    <text x="540" y="60" font-size="14" font-weight="700" fill="{INK}" text-anchor="middle" font-family="Songti SC, serif">环面 T²</text>
    <circle cx="540" cy="165" r="48" fill="none" stroke="{BLUE_D}" stroke-width="5"/>
    <circle cx="540" cy="165" r="20" fill="{BG}" stroke="{BLUE_D}" stroke-width="5"/>
    <text x="540" y="240" font-size="12" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">χ = 0 ≠ 2 ⇒ T² ≇ S²</text>
  </g>

  <text x="350" y="288" font-size="12" fill="{GRAY}" text-anchor="middle" font-family="Heiti TC, sans-serif">不同剖分、相同 χ —— 这就是拓扑不变量的力量</text>
</svg>'''
    write("fig-euler.svg", svg)


# ======================================================================
# 图 8：基本群 —— 可收缩 vs 不可收缩环路
# ======================================================================
def fig_pi1():
    # left: disk pi1=0  ; middle: annulus pi1=Z ; right: torus pi1=Z^2
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="700" height="320" viewBox="0 0 700 320">
  <rect width="700" height="320" fill="{BG}"/>

  <!-- disk -->
  <g>
    <circle cx="115" cy="165" r="75" fill="#f3efe7" stroke="{GREEN}"/>
    <text x="115" y="40" font-size="13.5" font-weight="700" fill="{GREEN}" text-anchor="middle" font-family="Heiti TC, sans-serif">圆盘 D² : π₁ = 0</text>
    <circle cx="115" cy="165" r="8" fill="{INK}"/>
    <text x="115" y="157" font-size="10" fill="#fff" text-anchor="middle" font-weight="700">x₀</text>
    <path d="M 55 200 A 70 70 0 0 1 175 150" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="2 3"/>
    <path d="M 178 165 A 60 60 0 0 0 57 140" fill="none" stroke="{ORANGE}" stroke-width="2.5" opacity="0.7"/>
    <text x="115" y="290" font-size="11.5" fill="{GREEN}" text-anchor="middle" font-family="Heiti TC, sans-serif">每条环路都能缩到 x₀</text>
  </g>

  <!-- annulus -->
  <g>
    <circle cx="330" cy="165" r="75" fill="none" stroke="{INK}" stroke-width="2"/>
    <circle cx="330" cy="165" r="34" fill="{BG}" stroke="{INK}" stroke-width="2"/>
    <text x="28" y="0" font-size="0"/>
    <path d="M 330 108 A 57 57 0 0 1 384 196" fill="none" stroke="{ACCENT}" stroke-width="3"/>
    <path d="M 388 175 A 55 55 0 1 1 330 120" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="2 3"/>
    <circle cx="330" cy="165" r="5" fill="{INK}"/>
    <text x="240" y="40" font-size="13.5" font-weight="700" fill="{ACCENT}" text-anchor="middle" font-family="Heiti TC, sans-serif">带洞圆环 : π₁ = ℤ</text>
    <text x="330" y="290" font-size="11.5" fill="{ACCENT}" text-anchor="middle" font-family="Heiti TC, sans-serif">绕洞的环路不可收缩</text>
  </g>

  <!-- torus -->
  <g>
    <circle cx="560" cy="165" r="55" fill="none" stroke="{BLUE_D}" stroke-width="5"/>
    <circle cx="560" cy="165" r="22" fill="{BG}" stroke="{BLUE_D}" stroke-width="5"/>
    <text x="500" y="40" font-size="13.5" font-weight="700" fill="{BLUE_D}" text-anchor="middle" font-family="Heiti TC, sans-serif">环面 T² : π₁ = ℤ²</text>
    <path d="M 502 168 a 60 40 0 0 0 118 0" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>
    <path d="M 540 96 a 30 30 0 0 1 0 128" fill="none" stroke="{PURPLE}" stroke-width="2.5"/>
    <text x="560" y="290" font-size="11.5" fill="{BLUE_D}" text-anchor="middle" font-family="Heiti TC, sans-serif">两个独立的圈方向 a、b</text>
  </g>
</svg>'''
    write("fig-pi1.svg", svg)


if __name__ == "__main__":
    fig_topologies()
    fig_continuous()
    fig_donut_cup()
    fig_compact()
    fig_punctured()
    fig_square_torus()
    fig_euler()
    fig_pi1()
    print("done")
