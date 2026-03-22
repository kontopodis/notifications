from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle
from kivy.core.window import Window

# import your controller and model
from controllers.database.notificationTextController import NotificationTextController
from models.notificationText import NotificationText


WHITE = (1, 1, 1, 1)

ROW_COLOR = (0.15, 0.15, 0.15, 1)
HOVER_COLOR = (0.25, 0.45, 0.75, 1)


# -----------------------------------------
# HOVER ROW
# -----------------------------------------

class HoverRow(GridLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        with self.canvas.before:
            self.bg = Color(*ROW_COLOR)
            self.rect = Rectangle(pos=self.pos, size=self.size)

        self.bind(pos=self.update_rect, size=self.update_rect)

        Window.bind(mouse_pos=self.on_mouse_pos)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

    def on_mouse_pos(self, window, pos):

        if not self.get_root_window():
            return

        inside = self.collide_point(*self.to_widget(*pos))

        self.bg.rgba = HOVER_COLOR if inside else ROW_COLOR


# -----------------------------------------
# MAIN SCREEN
# -----------------------------------------

class NotificationTextsScreen(Screen):

    ROW_HEIGHT = dp(42)

    COL_TEXT = dp(500)
    COL_ACTION = dp(160)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.texts = []

        main = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(10)
        )

        main.add_widget(self.build_top_bar())

        self.scroll = ScrollView()

        self.table = GridLayout(
            cols=1,
            spacing=dp(3),
            size_hint_y=None
        )

        self.table.bind(minimum_height=self.table.setter("height"))

        self.scroll.add_widget(self.table)

        main.add_widget(self.scroll)

        self.add_widget(main)

        self.load_texts()
        self.refresh_table()

    # -----------------------------------------
    # TOP BAR
    # -----------------------------------------

    def build_top_bar(self):

        container = BoxLayout(
            orientation="vertical",
            size_hint_y=None
        )
        container.bind(minimum_height=container.setter("height"))

        row = BoxLayout(
            size_hint_y=None,
            height=self.ROW_HEIGHT
        )

        title = Label(
            text="Templates",
            color=WHITE,
            halign="left",
            valign="middle"
        )
        title.bind(size=title.setter("text_size"))

        spacer = BoxLayout()

        add_btn = Button(
            text="Add Text",
            size_hint=(None, None),
            size=(dp(140), self.ROW_HEIGHT)
        )

        add_btn.bind(on_release=self.add_text)

        row.add_widget(title)
        row.add_widget(spacer)
        row.add_widget(add_btn)

        container.add_widget(row)
        container.add_widget(self.build_header())

        return container

    # -----------------------------------------
    # HEADER
    # -----------------------------------------

    def build_header(self):

        header = GridLayout(
            cols=2,
            size_hint_y=None,
            height=self.ROW_HEIGHT
        )

        header.add_widget(self.header("Text", self.COL_TEXT))
        header.add_widget(self.header("Actions", self.COL_ACTION))

        return header

    def header(self, text, width):

        lbl = Label(
            text=text,
            bold=True,
            size_hint_x=None,
            width=width,
            halign="left",
            valign="middle",
            color=WHITE
        )

        lbl.bind(size=lbl.setter("text_size"))

        return lbl

    # -----------------------------------------
    # LOAD
    # -----------------------------------------

    def load_texts(self):

        self.texts = NotificationTextController(
            NotificationText()
        ).findAll()

    # -----------------------------------------
    # REFRESH TABLE
    # -----------------------------------------

    def refresh_table(self):

        self.table.clear_widgets()

        for text_obj in self.texts:

            row = HoverRow(
                cols=2,
                size_hint_y=None,
                height=self.ROW_HEIGHT
            )

            row.add_widget(
                self.cell(text_obj.title, self.COL_TEXT)
            )

            row.add_widget(
                self.action_buttons(text_obj)
            )

            self.table.add_widget(row)

    # -----------------------------------------
    # CELL
    # -----------------------------------------

    def cell(self, text, width):

        lbl = Label(
            text=str(text),
            size_hint_x=None,
            width=width,
            halign="left",
            valign="middle",
            color=WHITE
        )

        lbl.bind(size=lbl.setter("text_size"))

        return lbl

    # -----------------------------------------
    # ACTION BUTTONS
    # -----------------------------------------

    def action_buttons(self, text_obj):

        container = BoxLayout(
            size_hint_x=None,
            width=self.COL_ACTION,
            spacing=dp(5)
        )

        edit_btn = Button(
            text="Edit",
            size_hint_x=None,
            width=dp(70)
        )

        delete_btn = Button(
            text="Delete",
            size_hint_x=None,
            width=dp(80)
        )

        edit_btn.bind(
            on_release=lambda btn, t=text_obj: self.edit_text(t)
        )

        delete_btn.bind(
            on_release=lambda btn, t=text_obj: self.delete_text(t)
        )

        container.add_widget(edit_btn)
        container.add_widget(delete_btn)

        return container

    # -----------------------------------------
    # ACTION METHODS
    # -----------------------------------------

    def add_text(self, *args):

        app = App.get_running_app()

        app.layout.sm.current = "add_notification_text"

    def edit_text(self, text_obj):

        app = App.get_running_app()

        screen = app.layout.sm.get_screen("edit_notification_text")

        screen.load_text(text_obj)

        app.layout.sm.current = "edit_notification_text"

    def delete_text(self, text_obj):

        NotificationTextController(text_obj).delete()

        self.load_texts()
        self.refresh_table()

    def reload(self):
        self.load_texts()
        self.refresh_table()