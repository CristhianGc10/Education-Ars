from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 30

# Paleta de colores del proyecto
HUESO = "#F7F3E8"  # Fondo
AZUL = "#0B2D5B"  # Importancia principal
TERRA = "#C4492D"  # Segunda importancia
VERDE = "#2E7D32"  # Tercera importancia
GRIS = "#4A4A4A"  # Cuarta importancia


class B2(Scene):
    def construct(self):
        self.camera.background_color = HUESO

        # --- Expresión original arriba ---
        y_top = 2.0 * UP
        y_bottom = 0.5 * DOWN

        # Crear la expresión inicial: x + 2x + 3x + ... + 10x
        t1 = MathTex("x", font_size=72, color=AZUL)
        p1 = MathTex("+", font_size=72, color=AZUL)
        t2 = MathTex("2", "x", font_size=72, color=AZUL)
        p2 = MathTex("+", font_size=72, color=AZUL)
        t3 = MathTex("3", "x", font_size=72, color=AZUL)
        p3 = MathTex("+", font_size=72, color=AZUL)
        dd = MathTex(r"\cdots", font_size=72, color=AZUL)
        p4 = MathTex("+", font_size=72, color=AZUL)
        t10 = MathTex("10", "x", font_size=72, color=AZUL)

        row = VGroup(t1, p1, t2, p2, t3, p3, dd, p4, t10).arrange(RIGHT, buff=0.35).move_to(y_top)

        # Animación inicial: escribir la expresión
        self.play(Write(row), run_time=1.5)
        self.wait(1.0)

        # --- PASO 1: Identificar y colorear el factor común ---
        x_parts = [t1, t2[1], t3[1], t10[1]]  # Todas las x

        # Resaltar las x en verde (tercera importancia)
        self.play(*[xp.animate.set_color(VERDE) for xp in x_parts], run_time=0.8)
        self.wait(0.5)

        # --- PASO 2: Preparar la expresión factorizada abajo ---
        # Crear los elementos de la expresión factorizada (todos invisibles al inicio)
        lead_x = MathTex("x", font_size=72, color=VERDE).set_opacity(0)
        lpar = MathTex("(", font_size=72, color=AZUL).set_opacity(0)
        n1_new = MathTex("1", font_size=72, color=AZUL).set_opacity(0)
        sA_new = MathTex("+", font_size=72, color=AZUL).set_opacity(0)
        n2_new = MathTex("2", font_size=72, color=AZUL).set_opacity(0)
        sB_new = MathTex("+", font_size=72, color=AZUL).set_opacity(0)
        n3_new = MathTex("3", font_size=72, color=AZUL).set_opacity(0)
        sC_new = MathTex("+", font_size=72, color=AZUL).set_opacity(0)
        dd_new = MathTex(r"\cdots", font_size=72, color=AZUL).set_opacity(0)
        sD_new = MathTex("+", font_size=72, color=AZUL).set_opacity(0)
        n10_new = MathTex("10", font_size=72, color=AZUL).set_opacity(0)
        rpar = MathTex(")", font_size=72, color=AZUL).set_opacity(0)

        # Agrupar y posicionar la expresión factorizada
        inner_group = VGroup(n1_new, sA_new, n2_new, sB_new, n3_new, sC_new, dd_new, sD_new, n10_new).arrange(RIGHT,
                                                                                                              buff=0.35)
        factored = VGroup(lead_x, lpar, inner_group, rpar).arrange(RIGHT, buff=0.08).move_to(y_bottom)

        self.add(factored)

        # --- PASO 3: Flecha vertical ---
        arrow = Arrow(
            start=y_top + 0.5 * DOWN,
            end=y_bottom + 0.5 * UP,
            color=AZUL,
            stroke_width=4,
            max_stroke_width_to_length_ratio=10,
            max_tip_length_to_length_ratio=0.3
        )
        arrow.shift(0.1 * DOWN)
        self.play(GrowArrow(arrow), run_time=0.6)
        self.wait(0.3)

        # --- PASO 4: Extraer TODAS las x como factor común ---
        # Crear copias de todas las x
        x_copies = [xp.copy() for xp in x_parts]

        # Animar todas las x bajando hacia el factor común
        animations = []
        for x_copy in x_copies:
            animations.append(x_copy.animate.move_to(lead_x.get_center()).set_opacity(0.7))

        self.play(
            *animations,
            run_time=1.5
        )

        # Hacer aparecer el factor común x y desvanecer las copias simultáneamente
        self.play(
            *[FadeOut(x_copy) for x_copy in x_copies],
            lead_x.animate.set_opacity(1),
            run_time=0.3
        )
        self.wait(0.3)

        # Mostrar los paréntesis
        self.play(
            lpar.animate.set_opacity(1),
            rpar.animate.set_opacity(1),
            run_time=0.6
        )
        self.wait(0.3)

        # --- PASO 5: Mostrar claramente que x = 1·x ---
        # Mostrar la descomposición 1·x encima del primer término (en GRIS para menor importancia)
        one_x_decomp = MathTex("1", r"\cdot", "x", font_size=60, color=GRIS)
        one_x_decomp.next_to(t1, UP, buff=0.2).set_opacity(0)

        # Transformar visualmente x en 1·x
        self.play(
            t1.animate.set_opacity(0.3),
            one_x_decomp.animate.set_opacity(1),
            run_time=0.8
        )
        self.wait(0.5)

        # Crear una copia del "1" que baja hacia los paréntesis (ya en color AZUL desde el inicio)
        one_from_decomp = one_x_decomp[0].copy().set_color(AZUL)

        # Animar el "1" bajando hacia su posición (igual que los demás elementos)
        self.play(
            one_from_decomp.animate.move_to(n1_new.get_center()),
            run_time=0.8
        )

        # Reemplazar instantáneamente: quitar la copia y mostrar el elemento destino
        self.remove(one_from_decomp)
        n1_new.set_opacity(1)

        # Desvanecer la descomposición y restaurar la x original
        self.play(
            FadeOut(one_x_decomp),
            t1.animate.set_opacity(1),
            run_time=0.5
        )
        self.wait(0.3)

        # --- PASO 6: Copiar TODOS los elementos (coeficientes, signos y puntos) ---

        # Primer signo +
        p1_copy = p1.copy()
        self.play(
            p1_copy.animate.move_to(sA_new.get_center()),
            run_time=0.8
        )
        self.remove(p1_copy)
        sA_new.set_opacity(1)

        # Coeficiente 2
        n2_copy = t2[0].copy()
        self.play(
            n2_copy.animate.move_to(n2_new.get_center()),
            run_time=0.8
        )
        self.remove(n2_copy)
        n2_new.set_opacity(1)

        # Segundo signo +
        p2_copy = p2.copy()
        self.play(
            p2_copy.animate.move_to(sB_new.get_center()),
            run_time=0.8
        )
        self.remove(p2_copy)
        sB_new.set_opacity(1)

        # Coeficiente 3
        n3_copy = t3[0].copy()
        self.play(
            n3_copy.animate.move_to(n3_new.get_center()),
            run_time=0.8
        )
        self.remove(n3_copy)
        n3_new.set_opacity(1)

        # Tercer signo +
        p3_copy = p3.copy()
        self.play(
            p3_copy.animate.move_to(sC_new.get_center()),
            run_time=0.8
        )
        self.remove(p3_copy)
        sC_new.set_opacity(1)

        # Puntos suspensivos
        dd_copy = dd.copy()
        self.play(
            dd_copy.animate.move_to(dd_new.get_center()),
            run_time=0.8
        )
        self.remove(dd_copy)
        dd_new.set_opacity(1)

        # Cuarto signo +
        p4_copy = p4.copy()
        self.play(
            p4_copy.animate.move_to(sD_new.get_center()),
            run_time=0.8
        )
        self.remove(p4_copy)
        sD_new.set_opacity(1)

        # Coeficiente 10
        n10_copy = t10[0].copy()
        self.play(
            n10_copy.animate.move_to(n10_new.get_center()),
            run_time=0.8
        )
        self.remove(n10_copy)
        n10_new.set_opacity(1)

        # --- PASO 7: Final sin efectos adicionales ---
        self.wait(3.0)