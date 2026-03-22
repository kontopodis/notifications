from kivy.graphics.svg import Svg
from kivy.uix.widget import Widget

class IconButton(Widget):

    def __init__(self, filename, **kwargs):
        super(IconButton, self).__init__(**kwargs)
        with self.canvas:
            svg = Svg(filename)
        self.size = svg.width, svg.height
            
