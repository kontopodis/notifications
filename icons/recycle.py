from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Line, RoundedRectangle
from kivy.core.window import Window


class RecycleBinWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.canvas.clear()
        x, y = self.pos
        w, h = self.size

        # proportions
        body_height = h * 0.75
        lid_height = h * 0.15
        margin = w * 0.15

        with self.canvas:

            # Bin body
            Color(0.7, 0.7, 0.7, 1)
            RoundedRectangle(
                pos=(x + margin, y),
                size=(w - margin * 2, body_height),
                radius=[10]
            )

            # Lid
            Color(0.6, 0.6, 0.6, 1)
            Rectangle(
                pos=(x + margin * 0.7, y + body_height),
                size=(w - margin * 1.4, lid_height)
            )

            # Lid handle
            Color(0.5, 0.5, 0.5, 1)
            Rectangle(
                pos=(x + w * 0.4, y + body_height + lid_height * 0.6),
                size=(w * 0.2, lid_height * 0.3)
            )

            # Vertical lines (bin grooves)
            Color(0.5, 0.5, 0.5, 1)
            for i in range(3):
                lx = x + margin + (i + 1) * (w - margin * 2) / 4
                Line(
                    points=[lx, y + h * 0.05, lx, y + body_height - h * 0.05],
                    width=1.5
                )

