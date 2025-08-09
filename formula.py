from manim import *

class test(Scene):
    def construct(self):
        lsma = MathTex(r"a = \frac{\sum_{i=1}^{n} x_i y_i - n\bar{x}\bar{y}}{\sum_{i=1}^{n} x_i^2 - n\bar{x}^2}")
        lsma.move_to(UP * 2)
        lsmb = MathTex(r"b = \frac{\sum_{i=1}^{n} y_i - a\sum_{i=1}^{n} x_i}{n}")
        linear_group = VGroup(lsma, lsmb)

        lsm2 = MathTex(r"\mathbf{a} = \begin{bmatrix} a_0 \\ a_1 \\ a_2 \\ \vdots \\ a_n \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} \sum y_j \\ \sum x_j y_j \\ \sum x_j^2 y_j \\ \vdots \\ \sum x_j^n y_j \end{bmatrix}")
        order_n_group = VGroup(lsm2)

        self.play(
            Create(linear_group)
        )

        self.wait(2)
        new_linear_group = linear_group.copy().to_edge(LEFT)
        order_n_group.to_edge(RIGHT)

        self.play(
            Transform(linear_group, new_linear_group),
            Create(order_n_group)
        )

        self.wait(2)

        self.play(
            FadeOut(linear_group),
            FadeOut(order_n_group)
        )

