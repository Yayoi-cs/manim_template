from manim import *

class test(Scene):
    def construct(self):

        data_points = [(-2, -2), (-1, 1), (0, 2), (1, 4), (2, 6)]
        f1 = MathTex(r"y = 2x + 1")
        f1.to_edge(UP)
        a1 = Axes(
            x_range=[-10, 10,5], # [min, max, step]
            y_range=[-10, 10,5], # [min, max, step]
            x_length=6,
            y_length=4,
            axis_config={"color": BLUE}
        ).add_coordinates()
        a1_labels = a1.get_axis_labels(x_label="x", y_label="y")
        gr1 = a1.plot(lambda x: 2 * x + 1, color=YELLOW, x_range=[-5, 5])
        d1s = VGroup(*[Dot(a1.coords_to_point(x, y), color=RED, radius=0.08) for x, y in data_points])

        def func1(x):
            return 2 * x + 1
        
        vert_line1 = VGroup()
        for x,y in data_points:
            y_val = func1(x)
            start = a1.coords_to_point(x, y_val)
            end = a1.coords_to_point(x, y)
            line = Line(start, end, color=GREEN)
            vert_line1.add(line)
 
        f2 = MathTex(r"y = 3x + 2")
        f2.to_edge(UP)
        a2 = Axes(
            x_range=[-10, 10,5],
            y_range=[-10, 10,5],
            x_length=6,
            y_length=4,
            axis_config={"color": BLUE}
        ).add_coordinates()
        a2_labels = a2.get_axis_labels(x_label="x", y_label="y")
        gr2 = a2.plot(lambda x: 3 * x + 2, color=YELLOW, x_range=[-5, 5]) 
        d2s = VGroup(*[Dot(a2.coords_to_point(x, y), color=RED, radius=0.08) for x, y in data_points])

        def func2(x):
            return 3 * x + 2
        
        vert_line2 = VGroup()
        for x,y in data_points:
            y_val = func2(x)
            start = a1.coords_to_point(x, y_val)
            end = a1.coords_to_point(x, y)
            line = Line(start, end, color=GREEN)
            vert_line2.add(line)
        

        g1 = VGroup(
            f1, a1, a1_labels,d1s,gr1, vert_line1
        )

        g2 = VGroup(
            f2, a2, a2_labels,d2s,gr2, vert_line2
        )

        g1.to_edge(LEFT)
        g2.to_edge(RIGHT)

        self.play(
            Create(g1),
            Create(g2),
        )

        self.wait(3)

        self.play(
            FadeOut(g1),
            FadeOut(g2),
        )
        

