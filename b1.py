from manim import *

# Render:
# manim -pql e1_beat1_row_fixed.py E1_Beat1RowFixed
# Producción vertical:
# manim -p -r 1080,1920 --fps 30 e1_beat1_row_fixed.py E1_Beat1RowFixed

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 30

HUESO = "#F7F3E8"  # Fondo
AZUL = "#0B2D5B"  # Importancia principal
TERRA = "#C4492D"  # Segunda importancia
VERDE = "#2E7D32"  # Tercera importancia
GRIS = "#4A4A4A"  # Cuarta importancia


class B1(Scene):
    def construct(self):
        self.camera.background_color = HUESO

        # Fila objetivo: x + 2x + 3x + ... + 10x (NO se añade hasta su turno)
        x1   = MathTex("x",   font_size=72, color=AZUL)
        plus1= MathTex("+",   font_size=72, color=AZUL)
        x2   = MathTex("2x",  font_size=72, color=AZUL)
        plus2= MathTex("+",   font_size=72, color=AZUL)
        x3   = MathTex("3x",  font_size=72, color=AZUL)
        plus3= MathTex("+",   font_size=72, color=AZUL)
        dots = MathTex(r"\cdots", font_size=72, color=AZUL)
        plus4= MathTex("+",   font_size=72, color=AZUL)
        x10  = MathTex("10x", font_size=72, color=AZUL)

        row_layout = VGroup(x1, plus1, x2, plus2, x3, plus3, dots, plus4, x10).arrange(RIGHT, buff=0.35)
        row_layout.move_to(1.0*UP)

        # Barras origen: solo 1x, 2x, 3x, 10x
        bar_w = 0.5
        max_h = 4.6
        k_max = 10
        scale = max_h / k_max

        def barra_para_k(k):
            h = k * scale
            rect = RoundedRectangle(
                corner_radius=0.08, width=bar_w, height=h,
                stroke_width=0, fill_color=AZUL, fill_opacity=1.0
            ).set_y(-1.0 + h/2)
            return rect

        b1  = barra_para_k(1).move_to(x1.get_center()).shift(0.8*DOWN)
        b2  = barra_para_k(2).move_to(x2.get_center()).shift(0.8*DOWN)
        b3  = barra_para_k(3).move_to(x3.get_center()).shift(0.8*DOWN)
        b10 = barra_para_k(10).move_to(x10.get_center()).shift(0.8*DOWN)

        # Aparición de barras (ningún texto está en escena aún)
        self.play(LaggedStart(*[FadeIn(m, shift=0.2*UP) for m in [b1, b2, b3, b10]], lag_ratio=0.08), run_time=1.0)
        self.wait(0.2)

        # 1) b1 -> "x" -> aparece '+'
        self.play(Rotate(b1, angle=PI, axis=UP), run_time=0.35)
        self.play(ReplacementTransform(b1, x1), run_time=0.45)    # x1 aparece exactamente aquí
        self.play(FadeIn(plus1), run_time=0.25)
        self.wait(0.1)

        # 2) b2 -> "2x" -> aparece '+'
        self.play(Rotate(b2, angle=PI, axis=UP), run_time=0.35)
        self.play(ReplacementTransform(b2, x2), run_time=0.45)
        self.play(FadeIn(plus2), run_time=0.25)
        self.wait(0.1)

        # 3) b3 -> "3x" -> aparece '+' -> '...'
        self.play(Rotate(b3, angle=PI, axis=UP), run_time=0.35)
        self.play(ReplacementTransform(b3, x3), run_time=0.45)
        self.play(FadeIn(plus3), run_time=0.22)
        self.play(FadeIn(dots), run_time=0.28)
        self.play(FadeIn(plus4), run_time=0.22)
        self.wait(0.1)

        # 4) b10 -> "10x" (cierra la fila)
        self.play(Rotate(b10, angle=PI, axis=UP), run_time=0.35)
        self.play(ReplacementTransform(b10, x10), run_time=0.5)
        self.wait(0.6)
