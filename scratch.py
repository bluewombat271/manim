from manim import *
from scipy import stats

class BasicNormalPDF(Scene):
    def construct(self):
        axes = Axes(x_range=[-4, 4, 1],
                    y_range=[0, 0.5, 0.1],
                    axis_config={"include_numbers":True},
                    )
        graph = axes.plot(
            lambda x: stats.norm.pdf(x, loc=0, scale=1),
            color=BLUE
        )
        self.add(axes, graph)

