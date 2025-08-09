from manim import *

class test(Scene):
    def construct(self):
        h1 = Text("H 1", font_size=72, color=WHITE)
        h1.move_to(UP*2)
        h2 = Text("H 2", font_size=48, color=WHITE)
        h2.move_to(UP)
        default = Text("default")

        self.play(
            Write(h1),
            Write(h2),
            Write(default)
        )

        self.wait(1)

        self.play(
            FadeOut(h1),
            FadeOut(h2),
            FadeOut(default)
        )
