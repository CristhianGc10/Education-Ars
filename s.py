from manim import *

# Render:
# manim -pql s.py E1
# Producción vertical:
# manim -p -r 1080,1920 --fps 30 s.py E1

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 30

# Paleta
HUESO = "#F7F3E8"
AZUL  = "#0B2D5B"
TERRA = "#C4492D"
VERDE = "#2E7D32"
GRIS  = "#4A4A4A"

class E1(Scene):
    def construct(self):
        self.camera.background_color = HUESO

        # -------- helpers --------
        def note_math(tex):
            t = MathTex(tex, font_size=42)
            t.set_color(GRIS)
            t.to_edge(DOWN).shift(0.6*UP)
            return t

        def term(s, color=AZUL, fs=68):
            m = MathTex(s, font_size=fs)
            m.set_color(color)
            return m

        # ---------- BEAT 1: Barras 1x..10x ----------
        k_vals = list(range(1, 11))
        bar_w = 0.45
        max_h = 4.6
        scale = max_h / max(k_vals)

        g_barras = VGroup()
        g_labels = VGroup()
        for k in k_vals:
            h = k * scale
            rect = RoundedRectangle(
                corner_radius=0.08,
                width=bar_w,
                height=h,
                stroke_width=0,
                fill_color=AZUL,
                fill_opacity=1.0,
            ).set_y(-1.0 + h/2)
            lbl = MathTex(rf"{k}x", font_size=36, color=GRIS).next_to(rect, DOWN, buff=0.12)
            g_barras.add(rect)
            g_labels.add(lbl)

        g_barras.arrange(RIGHT, buff=0.18).shift(0.2*UP)
        g_labels.arrange(RIGHT, buff=0.18).shift(-0.6*DOWN)

        n1 = note_math(r"\text{Ahorro por semana }(1x \to 10x)")

        self.play(LaggedStart(*[FadeIn(b, shift=0.2*UP, scale=0.9) for b in g_barras], lag_ratio=0.08), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(l) for l in g_labels], lag_ratio=0.05), run_time=0.5)
        self.play(FadeIn(n1), run_time=0.3)
        self.wait(0.8)  # pausa

        # ---------- BEAT 2: Barras -> suma ----------
        terms_raw = [term(rf"{k}x", AZUL, fs=66) for k in k_vals]
        pluses = [MathTex("+", font_size=66, color=AZUL) for _ in range(9)]
        row = VGroup()
        for i, t in enumerate(terms_raw):
            row.add(t)
            if i < 9:
                row.add(pluses[i])
        sum_expr_raw = row.move_to(0.9*UP)

        self.play(
            LaggedStart(
                *[ReplacementTransform(g_barras[i].copy(), terms_raw[i], path_arc=0.2*PI) for i in range(10)],
                lag_ratio=0.07
            ),
            FadeOut(g_barras),
            FadeOut(g_labels),
            run_time=1.5
        )
        self.play(LaggedStart(*[FadeIn(p) for p in pluses], lag_ratio=0.06), run_time=0.5)

        n2 = note_math(r"\text{Total ahorrado }= \text{ suma creciente}")
        self.play(ReplacementTransform(n1, n2), run_time=0.3)
        self.wait(0.8)  # pausa

        # ---------- BEAT 3: Factoriza x ----------
        sum_inside = MathTex(r"1+2+3+\cdots+10", font_size=70, color=AZUL)
        fact_x = MathTex(r"x", font_size=70, color=VERDE)
        lpar = MathTex("(", font_size=70, color=AZUL)
        rpar = MathTex(")", font_size=70, color=AZUL)
        sum_factored = VGroup(fact_x, lpar, sum_inside, rpar).arrange(RIGHT, buff=0.06).move_to(0.9*UP)

        underline = Line(LEFT, RIGHT, stroke_color=TERRA, stroke_width=8)
        underline.match_width(sum_inside).next_to(sum_inside, DOWN, buff=0.08)

        self.play(Transform(sum_expr_raw, sum_factored), run_time=0.9)
        self.play(Create(underline), run_time=0.3)

        n3 = note_math(r"\text{Saca factor com\'un }x")
        self.play(ReplacementTransform(n2, n3), run_time=0.3)
        self.wait(0.8)  # pausa

        # ---------- BEAT 4: Suma aritmética -> 55 ----------
        nums = VGroup(*[MathTex(rf"{k}", font_size=44, color=AZUL) for k in k_vals]).arrange(RIGHT, buff=0.35)
        nums.next_to(sum_factored, DOWN, buff=0.8)
        self.play(FadeIn(nums, shift=0.2*UP), run_time=0.3)

        arcs = VGroup()
        lbl11 = VGroup()
        for i in range(5):
            p1 = nums[i].get_top() + 0.06*UP
            p2 = nums[-(i+1)].get_top() + 0.06*UP
            arc = ArcBetweenPoints(p1, p2, angle=0.9, color=GRIS, stroke_width=6)
            tag = MathTex(r"=11", font_size=32, color=TERRA).move_to(arc.point_from_proportion(0.5)).shift(0.25*UP)
            arcs.add(arc)
            lbl11.add(tag)

        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.12), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(t) for t in lbl11], lag_ratio=0.1), run_time=0.4)

        sum55 = MathTex(r"\sum_{k=1}^{10} k = 55", font_size=70, color=AZUL).next_to(nums, DOWN, buff=0.6)
        self.play(Write(sum55), run_time=0.5)

        expr_55x = MathTex(r"x\cdot 55 = 55x", font_size=70)
        expr_55x.set_color_by_tex("x", VERDE)
        expr_55x.set_color_by_tex("55", AZUL)
        expr_55x.move_to(sum_factored.get_center())

        self.play(Transform(sum_factored, expr_55x), FadeOut(underline), run_time=0.7)

        n4 = note_math(r"\text{5 pares, cada uno }11 \Rightarrow 55")
        self.play(ReplacementTransform(n3, n4), run_time=0.3)
        self.wait(0.8)  # pausa

        self.play(FadeOut(VGroup(nums, arcs, lbl11, sum55)), run_time=0.4)

        # ---------- BEAT 5: Ecuación y despeje ----------
        eq_main = MathTex("55x", "=", "25x", "+", "300", font_size=72)
        eq_main.set_color_by_tex("x", VERDE)
        eq_main.set_color_by_tex("55", AZUL)
        eq_main.set_color_by_tex("25x", AZUL)
        eq_main.set_color_by_tex("300", TERRA)
        eq_main.move_to(0.7*UP)

        self.play(Transform(sum_factored, eq_main), run_time=0.6)
        self.wait(0.3)

        step1 = MathTex("30x", "=", "300", font_size=72).next_to(eq_main, DOWN, buff=0.6)
        step1.set_color_by_tex("x", VERDE)
        step1.set_color_by_tex("30", AZUL)
        step1.set_color_by_tex("300", TERRA)

        strike = Line(eq_main[2].get_left()+0.02*LEFT, eq_main[2].get_right()+0.02*RIGHT,
                      stroke_color=GRIS, stroke_width=8).shift(0.04*UP)

        self.play(Create(strike), run_time=0.25)
        self.play(Write(step1), run_time=0.4)
        self.wait(0.6)  # pausa

        step2 = MathTex("x", "=", "10", font_size=74).next_to(step1, DOWN, buff=0.45)
        step2.set_color_by_tex("x", VERDE)
        step2.set_color_by_tex("10", AZUL)

        self.play(Write(step2), run_time=0.4)

        n5 = note_math(r"\text{Restar }25x \Rightarrow \text{ dividir entre }30")
        self.play(ReplacementTransform(n4, n5), run_time=0.3)
        self.wait(0.8)  # pausa

        # ---------- BEAT 6: Verificación ----------
        verify_LHS = MathTex(r"55x = 55\cdot 10 = 550", font_size=62, color=AZUL)
        verify_RHS = MathTex(r"25x+300 = 25\cdot 10 + 300 = 550", font_size=62)
        verify_RHS.set_color_by_tex("25", AZUL)
        verify_RHS.set_color_by_tex("300", TERRA)
        verify_RHS.set_color_by_tex("10", AZUL)
        verify_RHS.set_color_by_tex("550", AZUL)

        verify_LHS.next_to(step2, DOWN, buff=0.8).align_to(step2, LEFT).shift(0.2*RIGHT)
        verify_RHS.next_to(verify_LHS, DOWN, buff=0.35).align_to(verify_LHS, LEFT)

        ok_label = MathTex(r"\text{Coinciden: }550", font_size=64, color=VERDE)\
            .next_to(verify_RHS, DOWN, buff=0.45).align_to(verify_RHS, LEFT)

        n6 = note_math(r"\text{Verificado}")

        self.play(FadeIn(verify_LHS, shift=0.2*UP), run_time=0.35)
        self.play(FadeIn(verify_RHS, shift=0.2*UP), run_time=0.35)
        self.play(FadeIn(ok_label, scale=0.9), run_time=0.3)
        self.play(ReplacementTransform(n5, n6), run_time=0.3)
        self.wait(1.0)  # pausa final

        self.play(*map(FadeOut, [eq_main, step1, step2, verify_LHS, verify_RHS, ok_label, n6, strike]), run_time=0.5)
        self.wait(0.2)
