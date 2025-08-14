from manim import *

# Salida vertical
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 30

# Paleta
HUESO = "#F7F3E8"
AZUL  = "#0B2D5B"
TERRA = "#C4492D"
VERDE = "#2E7D32"

GAP = 0.7  # separación vertical entre filas

class B3(Scene):
    def construct(self):
        self.camera.background_color = HUESO

        # F1: x verde, 10 aislable para copiar
        row1 = MathTex(
            r"x(1+2+3+\cdots+10)",
            substrings_to_isolate=["x", "10"],
            font_size=66
        )
        row1.set_color(AZUL)
        row1.set_color_by_tex("x", VERDE)

        # F2: todo terra
        row2 = MathTex(
            r"1+2+3+\cdots+n=\frac{n(n+1)}{2}",
            font_size=62, color=TERRA
        )

        # F3: NO aislar nada dentro del \frac; usar \phantom{10}
        row3 = MathTex(
            r"x\left(\frac{\phantom{10}(10+1)}{2}\right)",
            substrings_to_isolate=["x", "(10+1)"],
            font_size=62
        )
        row3.set_color(AZUL)
        row3.set_color_by_tex("x", VERDE)

        row4 = MathTex(r"x\left(\frac{10\cdot 11}{2}\right)", substrings_to_isolate=["x"], font_size=62)
        row4.set_color(AZUL); row4.set_color_by_tex("x", VERDE)

        row5 = MathTex(r"x\left(\frac{110}{2}\right)", substrings_to_isolate=["x"], font_size=62)
        row5.set_color(AZUL); row5.set_color_by_tex("x", VERDE)

        row6 = MathTex(r"x(55)", substrings_to_isolate=["x"], font_size=62)
        row6.set_color(AZUL); row6.set_color_by_tex("x", VERDE)

        # Disposición centrada
        rows = VGroup(row1, row2, row3, row4, row5, row6).arrange(DOWN, buff=GAP).move_to(ORIGIN)

        # Animaciones base
        self.play(Write(row1), run_time=0.8)
        self.play(Write(row2), run_time=0.8)

        # --- Fila 3: formar con x y 10 desde F1 ---
        # Ocultar la 'x' de row3 para reemplazarla con copia desde row1
        x_target = row3.get_part_by_tex("x")
        x_target.set_opacity(0)

        # Escribir row3 (aparece la fracción con hueco por \phantom{10})
        self.play(Write(row3), run_time=0.8)

        # 1) mover/copiar 'x' desde F1
        x_copy = row1.get_part_by_tex("x").copy()
        self.add(x_copy)
        self.play(x_copy.animate.move_to(x_target), run_time=0.5)
        self.play(ReplacementTransform(x_copy, x_target), run_time=0.2)

        # 2) mover/copiar '10' desde F1 hacia el hueco del numerador
        #    crear el destino como un MathTex independiente y colocarlo justo a la izquierda de (10+1)
        ten_dest = MathTex("10", font_size=62, color=AZUL)
        anchor = row3.get_part_by_tex("(10+1)")
        ten_dest.next_to(anchor, LEFT, buff=0.0).align_to(anchor, DOWN)

        ten_copy = row1.get_part_by_tex("10").copy()
        self.add(ten_copy)
        self.play(ten_copy.animate.move_to(ten_dest), run_time=0.5)
        self.play(ReplacementTransform(ten_copy, ten_dest), run_time=0.2)

        # Continuar
        self.play(Write(row4), run_time=0.8)
        self.play(Write(row5), run_time=0.8)
        self.play(Write(row6), run_time=0.8)
        self.wait(0.5)
