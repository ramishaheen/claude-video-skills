"""'كيف كلود بعمل فيديوهات' - a 9:16 reel made with Manim, cut on beats found by librosa (audio.json)."""
import json
import math
import random

import numpy as np
from manim import *

config.frame_width = 9
config.frame_height = 16
config.background_color = "#0E0F13"

AR = "Noto Sans Arabic"
KUFI = "Noto Kufi Arabic"
INK = "#F5F1EA"
DIM = "#8A8F98"
ORANGE = "#D97757"
TEAL = "#4FD1C5"
GOLD = "#F2C14E"
PINK = "#E86A92"
BLUE = "#5B8DEF"

AUDIO = json.load(open("audio.json"))
BEATS = np.array(AUDIO["beats"])
LOUD = np.array(AUDIO["loud30"])
PERIOD = float(np.median(np.diff(BEATS)))


def beat(t):
    """Snap a planned time to the nearest beat (extending the grid back into the intro)."""
    grid = np.concatenate([BEATS[0] - PERIOD * np.arange(8, 0, -1), BEATS])
    return float(grid[np.argmin(abs(grid - t))])


def ar(s, size=44, color=INK, font=AR, weight=NORMAL):
    # MarkupText keeps mixed Arabic / English / digits intact; plain Text drops parts of such lines.
    m = MarkupText(s, font=font, font_size=size, color=color, weight=weight)
    if m.width > 8.2:
        m.scale_to_fit_width(8.2)
    return m


def en(s, size=44, color=INK, weight=NORMAL):
    return Text(s, font="Noto Sans", font_size=size, color=color, weight=weight)


class Reel(Scene):
    def until(self, t):
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def clear_all(self, keep=()):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m, shift=UP * 0.4) for m in gone], run_time=0.35)

    # ---------- persistent pieces ----------
    def visualiser(self):
        """Audio-reactive bars at the bottom, driven by librosa's loudness curve."""
        n = 24
        bars = VGroup(*[Rectangle(width=0.22, height=0.1, stroke_width=0, fill_opacity=0.85,
                                  fill_color=interpolate_color(ManimColor(ORANGE), ManimColor(TEAL), i / (n - 1)))
                        for i in range(n)]).arrange(RIGHT, buff=0.1).to_edge(DOWN, buff=0.55)
        base_y = bars.get_bottom()[1]
        rnd = [random.Random(i).uniform(0.45, 1.0) for i in range(n)]
        state = {"t": 0.0}

        def upd(g, dt):
            state["t"] += dt
            i = min(int(state["t"] * 30), len(LOUD) - 1)
            v = LOUD[i]
            for k, b in enumerate(g):
                h = 0.08 + 1.1 * v * rnd[k] * (0.6 + 0.4 * math.sin(state["t"] * 6 + k))
                b.stretch_to_fit_height(max(h, 0.06))
                b.move_to([b.get_x(), base_y + b.height / 2, 0])

        bars.add_updater(upd)
        return bars

    def card_header(self, n, name, color):
        badge = VGroup(RoundedRectangle(corner_radius=0.25, width=1.5, height=0.7, fill_color=color,
                                        fill_opacity=1, stroke_width=0),
                       en(f"{n}/7", 30, "#0E0F13", BOLD))
        badge[1].move_to(badge[0])
        title = en(name, 64, INK, BOLD)
        if title.width > 8:
            title.scale_to_fit_width(8)
        head = VGroup(badge, title).arrange(DOWN, buff=0.35).to_edge(UP, buff=1.6)
        return head

    def tool(self, n, name, color, line1, line2, url, demo, t_end):
        head = self.card_header(n, name, color)
        sub = VGroup(ar(line1, 46, INK, weight=BOLD), ar(line2, 36, DIM)).arrange(DOWN, buff=0.25)
        sub.next_to(head, DOWN, buff=0.5)
        link = en(url, 24, color).to_edge(DOWN, buff=2.2)
        self.play(FadeIn(head[0], scale=0.5), Write(head[1]), run_time=0.6)
        self.play(FadeIn(sub, shift=UP * 0.3), FadeIn(link), run_time=0.5)
        demo(color, sub.get_bottom()[1] - 0.6, link.get_top()[1] + 0.4)
        self.until(t_end - 0.35)

    # ---------- demos (each draws in the band between top and bottom) ----------
    def demo_styles(self, color, top, bot):
        cols = [ORANGE, TEAL, GOLD, PINK, BLUE, "#9B7BEA", "#6CC24A", "#E2E2E2", "#FF8C42"]
        names = ["Watercolor", "Neon", "Oil Paint", "Ukiyo-e", "Satellite", "Teardown", "LiDAR", "Paper", "Retro"]
        tiles = VGroup()
        for c, nm in zip(cols, names):
            sq = RoundedRectangle(corner_radius=0.15, width=2.3, height=1.5, fill_color=c, fill_opacity=0.9,
                                  stroke_width=0)
            lab = en(nm, 20, "#0E0F13", BOLD).move_to(sq)
            tiles.add(VGroup(sq, lab))
        tiles.arrange_in_grid(3, 3, buff=0.25).move_to([0, (top + bot) / 2, 0])
        self.play(LaggedStart(*[GrowFromCenter(t) for t in tiles], lag_ratio=0.12), run_time=1.4)
        self.play(Indicate(tiles[4], scale_factor=1.15, color=WHITE), run_time=0.6)

    def demo_manim(self, color, top, bot):
        mid = (top + bot) / 2
        ax = Axes(x_range=[0, 2 * PI, PI / 2], y_range=[-1.2, 1.2, 1], x_length=7.2, y_length=3.6,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, mid, 0])
        curve = ax.plot(lambda x: math.sin(x), color=color, stroke_width=7)
        eq = en("y = sin(x)", 40, color).next_to(ax, UP, buff=0.3)
        self.play(Create(ax), run_time=0.6)
        self.play(Create(curve), Write(eq), run_time=1.3)
        dot = Dot(ax.c2p(0, 0), color=GOLD, radius=0.12)
        self.add(dot)
        self.play(MoveAlongPath(dot, curve), run_time=1.2, rate_func=linear)

    def demo_pixel(self, color, top, bot):
        mid = (top + bot) / 2
        W, H, s = 12, 14, 0.36
        px = VGroup(*[Square(side_length=s, stroke_width=0, fill_opacity=0) for _ in range(W * H)])
        px.arrange_in_grid(H, W, buff=0).move_to([0, mid, 0])
        pal = [ManimColor(c) for c in ("#3A0D0D", "#B3261E", "#F06A1D", "#F2C14E", "#FFF4C2")]
        st = {"t": 0.0, "f": -1}
        rng = np.random.default_rng(3)

        def upd(g, dt):
            st["t"] += dt
            f = int(st["t"] * 12)  # pixel art runs at a low frame rate
            if f == st["f"]:
                return
            st["f"] = f
            noise = rng.random((H, W))
            for r in range(H):
                for c in range(W):
                    hgt = 1 - r / (H - 1)            # 1 at top row
                    cx = 1 - abs(c - (W - 1) / 2) / (W / 2)
                    heat = cx * (1 - hgt) * 1.6 - hgt * 0.4 + (noise[r, c] - 0.5) * 0.7
                    sq = g[r * W + c]
                    if heat < 0.15:
                        sq.set_fill(opacity=0)
                    else:
                        sq.set_fill(pal[min(int(heat * 4.2), 4)], opacity=1)

        px.add_updater(upd)
        logs = VGroup(Rectangle(width=3.6, height=0.35, fill_color="#5A3A22", fill_opacity=1, stroke_width=0).rotate(0.25),
                      Rectangle(width=3.6, height=0.35, fill_color="#6B4528", fill_opacity=1, stroke_width=0).rotate(-0.25))
        logs.next_to(px, DOWN, buff=-0.1)
        self.add(px, logs)
        self.play(FadeIn(logs), run_time=0.3)

    def demo_audio(self, color, top, bot):
        mid = (top + bot) / 2
        seg = LOUD[: 30 * 8]
        n = 60
        vals = [float(seg[int(i * len(seg) / n)]) for i in range(n)]
        bars = VGroup(*[Rectangle(width=0.08, height=0.1 + 3 * v, fill_color=color, fill_opacity=0.9,
                                  stroke_width=0) for v in vals]).arrange(RIGHT, buff=0.04).move_to([0, mid, 0])
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.01), run_time=0.8)
        marks = VGroup()
        for bt in BEATS[(BEATS > 0) & (BEATS < 8)]:
            x = bars.get_left()[0] + bars.width * bt / 8
            marks.add(Line([x, mid - 2, 0], [x, mid + 2, 0], color=GOLD, stroke_width=4))
        bpm = en(f"BPM {round(AUDIO['bpm'] * 2)}", 44, GOLD, BOLD).next_to(bars, DOWN, buff=0.5)
        lab = ar("كل خط = قصّة على البيت", 32, GOLD).next_to(bpm, DOWN, buff=0.2)
        self.play(LaggedStart(*[Create(m) for m in marks], lag_ratio=0.1), FadeIn(bpm), FadeIn(lab), run_time=1.0)

    def demo_promo(self, color, top, bot):
        mid = (top + bot) / 2
        phone = RoundedRectangle(corner_radius=0.4, width=3.4, height=5.6, stroke_color=INK, stroke_width=5).move_to([0, mid, 0])
        screens = VGroup()
        for c, label in ((BLUE, "Dashboard"), (PINK, "Checkout"), (TEAL, "Launch")):
            scr = VGroup(RoundedRectangle(corner_radius=0.25, width=3.0, height=5.2, fill_color=c, fill_opacity=0.9, stroke_width=0),
                         en(label, 30, "#0E0F13", BOLD))
            scr[1].move_to(scr[0]).shift(UP * 1.6)
            for k in range(3):
                scr.add(RoundedRectangle(corner_radius=0.08, width=2.4, height=0.5, fill_color=WHITE, fill_opacity=0.5,
                                         stroke_width=0).move_to(scr[0]).shift(DOWN * (k * 0.75 - 0.3)))
            screens.add(scr)
        screens[0].move_to(phone)
        self.play(Create(phone), FadeIn(screens[0]), run_time=0.6)
        for a, b in ((0, 1), (1, 2)):
            screens[b].move_to(phone).shift(RIGHT * 4)
            self.play(screens[a].animate.shift(LEFT * 4).set_opacity(0), screens[b].animate.move_to(phone),
                      phone.animate.scale(1.04), run_time=0.6)
            self.play(phone.animate.scale(1 / 1.04), run_time=0.2)

    def demo_cube(self, color, top, bot):
        mid = (top + bot) / 2
        verts = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], dtype=float)
        edges = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(verts[i] != verts[j]) == 1]
        ang = ValueTracker(0)

        def proj():
            a = ang.get_value()
            ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
            rx = np.array([[1, 0, 0], [0, math.cos(0.5), -math.sin(0.5)], [0, math.sin(0.5), math.cos(0.5)]])
            p = verts @ ry.T @ rx.T
            pts = [np.array([v[0] * 1.5 * 7 / (7 + v[2]), v[1] * 1.5 * 7 / (7 + v[2]) + mid, 0]) for v in p]
            g = VGroup(*[Line(pts[i], pts[j], color=color, stroke_width=6) for i, j in edges])
            g.add(*[Dot(q, radius=0.07, color=INK) for q in pts])
            return g

        cube = always_redraw(proj)
        floor = Ellipse(width=4.6, height=0.8, stroke_color=DIM, stroke_width=2).move_to([0, mid - 2.3, 0])
        self.play(Create(cube), FadeIn(floor), run_time=0.6)
        self.play(ang.animate.set_value(2 * PI), run_time=2.6, rate_func=smooth)

    def demo_physics(self, color, top, bot):
        floor_y = bot + 0.4
        floor = Line([-3.8, floor_y, 0], [3.8, floor_y, 0], color=DIM, stroke_width=4)
        self.add(floor)
        cols = [ORANGE, TEAL, GOLD, PINK, BLUE, color, "#9B7BEA"]
        boxes = VGroup()
        for i, c in enumerate(cols):
            b = Square(side_length=0.75, fill_color=c, fill_opacity=0.95, stroke_width=0)
            b.move_to([-2.7 + i * 0.9, top - 0.3 - (i % 3) * 0.9, 0])
            b.vy = 0.0
            b.delay = i * 0.12
            b.spin = (-1) ** i * 2.5
            boxes.add(b)
        st = {"t": 0.0}

        def upd(g, dt):
            st["t"] += dt
            for b in g:
                if st["t"] < b.delay:
                    continue
                b.vy -= 22 * dt
                b.shift(UP * b.vy * dt)
                if b.vy != 0:
                    b.rotate(b.spin * dt)
                if b.get_bottom()[1] < floor_y:
                    b.shift(UP * (floor_y - b.get_bottom()[1]))
                    b.vy = -b.vy * 0.45 if abs(b.vy) > 1.5 else 0.0
                    b.spin *= 0.4
                    if b.vy == 0:
                        b.spin = 0

        boxes.add_updater(upd)
        self.add(boxes)
        self.wait(0.2)

    # ---------- the film ----------
    def construct(self):
        T_DROP = beat(4.5)
        viz = self.visualiser()

        # 0. Hook (intro, before the kick)
        l1 = ar("كلود صار يعمل", 72, INK, KUFI, BOLD)
        l2 = ar("فيديوهات", 110, ORANGE, KUFI, BOLD)
        l3 = ar("بالكود... وببلاش", 54, TEAL, weight=BOLD)
        hook = VGroup(l1, l2, l3).arrange(DOWN, buff=0.45)
        self.play(FadeIn(l1, shift=DOWN * 0.4), run_time=0.6)
        self.play(GrowFromCenter(l2), run_time=0.6)
        self.play(Write(l3), run_time=0.9)
        self.until(T_DROP - 0.4)
        self.play(hook.animate.scale(1.6).set_opacity(0), run_time=0.4)
        self.remove(hook)

        # 1. Seven free repos (drop)
        self.add(viz)
        seven = en("7", 260, ORANGE, BOLD)
        t1 = ar("مكتبات مفتوحة المصدر", 54, INK, weight=BOLD)
        t2 = ar("بتحوّل Claude Code لاستوديو فيديو", 40, TEAL)
        grp = VGroup(seven, t1, t2).arrange(DOWN, buff=0.4).shift(UP * 1.2)
        self.play(FadeIn(seven, scale=2.5), run_time=0.4)
        self.play(FadeIn(t1, shift=UP * 0.3), run_time=0.4)
        self.play(FadeIn(t2, shift=UP * 0.3), run_time=0.4)
        names = ["Lemo-Opuscar", "Manim", "PixelFX", "Librosa", "Shotcraft", "Blender MCP", "Rapier"]
        chips = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.3, width=3.6, height=0.7, stroke_color=c, stroke_width=3),
                                en(nm, 26, c)) for nm, c in zip(names, [ORANGE, TEAL, GOLD, PINK, BLUE, "#9B7BEA", "#6CC24A"])])
        for ch in chips:
            ch[1].move_to(ch[0])
        chips.arrange_in_grid(4, 2, buff=0.25).next_to(grp, DOWN, buff=0.7)
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in chips], lag_ratio=0.15), run_time=1.2)
        t = beat(8.5)
        self.until(t - 0.35)
        self.clear_all(keep=[viz])

        # 2-8. The tools, ~5 beats each
        tools = [
            ("Lemo-Opuscar", ORANGE, "99 ستايل أفلام جاهز", "اختار ستايل وكلود بعمل الفيلم كله بالكود",
             "github.com/lemomo-ai/lemo-opuscar", self.demo_styles),
            ("Manim", TEAL, "أنيميشن شروحات ورياضيات", "معادلات ورسومات بتنرسم قدامك",
             "github.com/ManimCommunity/manim", self.demo_manim),
            ("PixelFX", GOLD, "244 إفكت بكسل آرت", "نار، انفجارات، سحر... للألعاب والريلز",
             "github.com/patch-gg/pixelfx", self.demo_pixel),
            ("Librosa", PINK, "بحلل الموسيقى", "بلاقي البيت وبخلّي القصّات عليه",
             "github.com/librosa/librosa", self.demo_audio),
            ("Video Shotcraft", BLUE, "إعلانات سينمائية لمنتجك", "من موقعك أو تطبيقك لفيديو بروموشن",
             "github.com/Vincentwei1021/video-shotcraft", self.demo_promo),
            ("Blender MCP", "#9B7BEA", "كلود بتحكّم ببلندر", "مشاهد 3D ولوجوهات ورندر",
             "github.com/ahujasid/blender-mcp", self.demo_cube),
            ("React Three Rapier", "#6CC24A", "فيزياء 3D بالمتصفح", "سقوط، تصادم، دومينو... كله حقيقي",
             "github.com/pmndrs/react-three-rapier", self.demo_physics),
        ]
        start = t
        for i, (name, col, a1, a2, url, demo) in enumerate(tools):
            end = beat(start + 5)
            self.tool(i + 1, name, col, a1, a2, url, demo, end)
            self.clear_all(keep=[viz])
            start = end

        # 9. How Claude makes the video
        title = ar("كيف كلود بعمل الفيديو؟", 60, ORANGE, KUFI, BOLD).to_edge(UP, buff=1.6)
        self.play(Write(title), run_time=0.6)
        steps = ["الفكرة والبريف", "السكربت", "الستوري بورد", "الصوت والبيت", "البناء بالكود", "الرندر والمراجعة"]
        rows = VGroup()
        for k, s in enumerate(steps):
            num = VGroup(Circle(radius=0.38, stroke_color=TEAL, stroke_width=4), en(str(k + 1), 30, TEAL, BOLD))
            num[1].move_to(num[0])
            lab = ar(s, 42, INK, weight=BOLD)
            rows.add(VGroup(lab, num).arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, buff=0.45, aligned_edge=RIGHT).next_to(title, DOWN, buff=0.8).set_x(0)
        rail = Line(rows[0][1].get_center(), rows[-1][1].get_center(), color=DIM, stroke_width=3)
        self.add(rail)
        self.bring_to_front(viz)
        step_t = (beat(start + 10) - self.renderer.time - 1.0) / len(rows)
        for r in rows:
            self.play(FadeIn(r[0], shift=LEFT * 0.4), r[1][0].animate.set_fill(TEAL, 0.25), run_time=min(0.5, step_t))
            self.wait(max(step_t - 0.5, 0))
        self.play(Circumscribe(rows, color=ORANGE, buff=0.25), run_time=0.8)
        start = beat(start + 10)
        self.until(start - 0.35)
        self.clear_all(keep=[viz])

        # 10. Install
        title = ar("التسطيب؟ سهل", 64, TEAL, KUFI, BOLD).to_edge(UP, buff=1.6)
        self.play(Write(title), run_time=0.6)
        items = [ar("افتح Claude Code", 44, INK, weight=BOLD), ar("الصق لينك الـ repo", 44, INK, weight=BOLD),
                 ar("قوله: سطّبه وجهّزه للشغل", 44, GOLD, weight=BOLD)]
        lst = VGroup()
        for k, it in enumerate(items):
            num = en(str(k + 1), 44, ORANGE, BOLD)
            lst.add(VGroup(it, num).arrange(RIGHT, buff=0.4))
        lst.arrange(DOWN, buff=0.5, aligned_edge=RIGHT).next_to(title, DOWN, buff=0.8).set_x(0)
        term = RoundedRectangle(corner_radius=0.25, width=8.0, height=2.6, fill_color="#1A1C22", fill_opacity=1,
                                stroke_color=DIM, stroke_width=2).next_to(lst, DOWN, buff=0.7)
        dots = VGroup(*[Dot(radius=0.07, color=c) for c in ("#FF5F57", "#FEBC2E", "#28C840")]).arrange(RIGHT, buff=0.15)
        dots.move_to(term.get_corner(UL) + np.array([0.5, -0.3, 0]))
        prompt = en("> github.com/ManimCommunity/manim", 26, TEAL).move_to(term).shift(UP * 0.25)
        ans = ar("سطّبه وجهّزه للشغل", 34, INK).next_to(prompt, DOWN, buff=0.25)
        ok = en("Installed and ready", 26, "#28C840").next_to(ans, DOWN, buff=0.2)
        for row in lst:
            self.play(FadeIn(row, shift=LEFT * 0.4), run_time=0.45)
            self.wait(0.35)
        self.play(FadeIn(term), FadeIn(dots), run_time=0.4)
        self.play(AddTextLetterByLetter(prompt), run_time=1.0)
        self.play(FadeIn(ans, shift=UP * 0.2), run_time=0.4)
        self.play(FadeIn(ok, scale=0.8), run_time=0.4)
        start = beat(start + 9)
        self.until(start - 0.35)
        self.clear_all(keep=[viz])

        # 11. Outro
        o1 = ar("هالفيديو نفسه", 56, INK, KUFI, BOLD)
        o2 = ar("انعمل كله بالكود", 64, ORANGE, KUFI, BOLD)
        o3 = en("Manim + Librosa", 46, TEAL, BOLD)
        o4 = ar("احفظه وابعته لصاحبك اللي بيعمل محتوى", 36, DIM)
        out = VGroup(o1, o2, o3, o4).arrange(DOWN, buff=0.45).shift(UP * 0.8)
        self.play(FadeIn(o1, shift=DOWN * 0.3), run_time=0.5)
        self.play(GrowFromCenter(o2), run_time=0.5)
        self.play(Write(o3), run_time=0.6)
        self.play(FadeIn(o4), run_time=0.5)
        start = beat(start + 5)
        self.until(start - 0.35)
        self.clear_all(keep=[viz])

        # 12. End card: link + QR code
        e1 = ar("كل الـ skills ببلاش هون", 50, INK, KUFI, BOLD).to_edge(UP, buff=1.7)
        qr = qr_code(URL, 5.2).next_to(e1, DOWN, buff=0.9)
        frame = RoundedRectangle(corner_radius=0.35, width=qr.width + 0.8, height=qr.height + 0.8,
                                 fill_color=WHITE, fill_opacity=1, stroke_color=ORANGE, stroke_width=8).move_to(qr)
        scan = ar("امسح الكود بالكاميرا", 38, TEAL, weight=BOLD).next_to(frame, DOWN, buff=0.45)
        link = en("github.com/ramishaheen/claude-video-skills", 27, ORANGE, BOLD).next_to(scan, DOWN, buff=0.35)
        self.play(Write(e1), run_time=0.6)
        self.play(FadeIn(frame, scale=0.8), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m) for m in qr], lag_ratio=0.002), run_time=1.0)
        self.play(FadeIn(scan, shift=UP * 0.2), Write(link), run_time=0.7)
        self.play(Circumscribe(frame, color=TEAL, buff=0.15), run_time=0.9)
        self.until(AUDIO["duration"] - 1.0)
        self.play(FadeOut(viz), run_time=0.9)
        self.until(AUDIO["duration"] - 0.05)


URL = "https://github.com/ramishaheen/claude-video-skills"


def qr_code(data, size):
    import qrcode
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(data)
    q.make()
    m = q.get_matrix()
    n = len(m)
    s = size / n
    g = VGroup()
    for r in range(n):
        for c in range(n):
            if m[r][c]:
                g.add(Square(side_length=s * 1.02, stroke_width=0, fill_color="#0E0F13", fill_opacity=1)
                      .move_to([(c - (n - 1) / 2) * s, ((n - 1) / 2 - r) * s, 0]))
    return g


class Cover(Scene):
    def construct(self):
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=ORANGE, fill_opacity=0.05)
                        for r in (5.5, 4.5, 3.6, 2.8)]).shift(UP * 2.6)
        self.add(glow)
        top = en("Claude Code", 40, DIM, BOLD).to_edge(UP, buff=0.9)
        l1 = ar("كلود صار يعمل", 80, INK, KUFI, BOLD)
        l2 = ar("فيديوهات", 132, ORANGE, KUFI, BOLD)
        l3 = ar("بالكود... وببلاش", 60, TEAL, weight=BOLD)
        title = VGroup(l1, l2, l3).arrange(DOWN, buff=0.3).next_to(top, DOWN, buff=0.6)
        badge = VGroup(Circle(radius=1.0, fill_color=ORANGE, fill_opacity=1, stroke_width=0),
                       en("7", 110, "#0E0F13", BOLD))
        badge[1].move_to(badge[0])
        bl = ar("أدوات مجانية", 56, INK, weight=BOLD)
        row = VGroup(bl, badge).arrange(RIGHT, buff=0.45).next_to(title, DOWN, buff=0.6)
        names = ["Lemo-Opuscar", "Manim", "PixelFX", "Librosa", "Shotcraft", "Blender MCP", "Rapier"]
        cols = [ORANGE, TEAL, GOLD, PINK, BLUE, "#9B7BEA", "#6CC24A"]
        chips = VGroup()
        for nm, c in zip(names, cols):
            ch = VGroup(RoundedRectangle(corner_radius=0.3, width=3.6, height=0.75, fill_color=c, fill_opacity=0.12,
                                         stroke_color=c, stroke_width=3), en(nm, 28, c, BOLD))
            ch[1].move_to(ch[0])
            chips.add(ch)
        grid6 = VGroup(*chips[:6]).arrange_in_grid(3, 2, buff=0.28)
        chips[6].next_to(grid6, DOWN, buff=0.28)
        chips.next_to(row, DOWN, buff=0.6)
        foot = ar("الـ skills جاهزة على GitHub - اللينك آخر الفيديو", 32, DIM).next_to(chips, DOWN, buff=0.55)
        self.add(top, title, row, chips, foot)
