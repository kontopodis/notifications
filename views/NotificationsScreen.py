from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.togglebutton import ToggleButton
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle
from kivy.core.window import Window

from controllers.database.notificationController import NotificationController
from controllers.database.contactController import ContactController
from models.notification import Notification
from models.contact import Contact


WHITE = (1, 1, 1, 1)

ROW_COLOR = (0.15, 0.15, 0.15, 1)
HOVER_COLOR = (0.25, 0.45, 0.75, 1)


# -------------------------------------------------
# HOVER ROW
# -------------------------------------------------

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

        if inside:
            self.bg.rgba = HOVER_COLOR
        else:
            self.bg.rgba = ROW_COLOR


# -------------------------------------------------
# MAIN SCREEN
# -------------------------------------------------

class NotificationsScreen(Screen):

    ROW_HEIGHT = dp(42)

    COL_NAME = dp(120)
    COL_SURNAME = dp(120)
    COL_METHOD = dp(120)
    COL_TIME = dp(160)
    COL_TEXT = dp(250)
    COL_COMPLETED = dp(100)
    COL_ACTION = dp(100)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.notifications = []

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

        self.view_all()

    # -------------------------------------------------
    # TOP BAR
    # -------------------------------------------------

    def build_top_bar(self):

        container = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(8)
        )
        container.bind(minimum_height=container.setter("height"))

        row = BoxLayout(
            size_hint_y=None,
            height=self.ROW_HEIGHT,
            spacing=dp(10)
        )

        # Filter buttons
        self.btn_all = ToggleButton(text="All", group="filter", size_hint_x=None, width=dp(100))
        self.btn_pending = ToggleButton(text="Pending", group="filter", size_hint_x=None, width=dp(100))
        self.btn_completed = ToggleButton(text="Completed", group="filter", size_hint_x=None, width=dp(120))

        self.btn_all.bind(on_release=self.view_all)
        self.btn_pending.bind(on_release=self.view_pending)
        self.btn_completed.bind(on_release=self.view_completed)

        row.add_widget(self.btn_all)
        row.add_widget(self.btn_pending)
        row.add_widget(self.btn_completed)

        row.add_widget(BoxLayout())  # spacer

        add_btn = Button(
            text="Add Notification",
            size_hint=(None, None),
            size=(dp(180), self.ROW_HEIGHT)
        )

        add_btn.bind(on_release=self.add_notification)

        row.add_widget(add_btn)

        container.add_widget(row)
        container.add_widget(self.build_header())

        return container

    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------

    def build_header(self):

        header = GridLayout(
            cols=7,
            size_hint_y=None,
            height=self.ROW_HEIGHT
        )

        header.add_widget(self.header("Name", self.COL_NAME))
        header.add_widget(self.header("Surname", self.COL_SURNAME))
        header.add_widget(self.header("Method", self.COL_METHOD))
        header.add_widget(self.header("Time", self.COL_TIME))
        header.add_widget(self.header("Title", self.COL_TEXT))
        header.add_widget(self.header("Completed", self.COL_COMPLETED))
        header.add_widget(self.header("Action", self.COL_ACTION))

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

    # -------------------------------------------------
    # TABLE REFRESH
    # -------------------------------------------------

    def refresh_table(self):

        self.table.clear_widgets()

        for notification in self.notifications:



            row = HoverRow(
                cols=7,
                size_hint_y=None,
                height=self.ROW_HEIGHT
            )

            row.add_widget(self.cell(notification.contact.name, self.COL_NAME))
            row.add_widget(self.cell(notification.contact.surname, self.COL_SURNAME))
            row.add_widget(self.cell(notification.communication_method, self.COL_METHOD))
            row.add_widget(self.cell(str(notification.time), self.COL_TIME))
            row.add_widget(self.cell(notification.text.title, self.COL_TEXT))
            row.add_widget(self.cell(str(notification.completed), self.COL_COMPLETED))

            delete_btn = Button(
                text="Delete",
                size_hint_x=None,
                width=self.COL_ACTION
            )

            delete_btn.bind(
                on_release=lambda btn, n=notification: self.delete_notification(n)
            )

            row.add_widget(delete_btn)

            self.table.add_widget(row)

    # -------------------------------------------------
    # CELL
    # -------------------------------------------------

    def cell(self, text, width):

        lbl = Label(
            text=str(text) if text else "",
            size_hint_x=None,
            width=width,
            halign="left",
            valign="middle",
            color=WHITE
        )

        lbl.bind(size=lbl.setter("text_size"))

        return lbl

    # -------------------------------------------------
    # DELETE
    # -------------------------------------------------

    def delete_notification(self, notification):

        NotificationController(notification).delete()

        self.view_all()

    # -------------------------------------------------
    # NAVIGATION
    # -------------------------------------------------

    def add_notification(self, *args):

        app = App.get_running_app()

        screen = app.layout.sm.get_screen("add_notification")
        screen.reload()


        app.layout.sm.current = "add_notification"

    # -------------------------------------------------
    # FILTERS
    # -------------------------------------------------

    def view_all(self, *args):

        self.notifications = NotificationController().find_all()

        self.btn_all.state = "down"

        self.refresh_table()

    def view_pending(self, *args):

        self.notifications = NotificationController().find_not_completed()

        self.btn_pending.state = "down"

        self.refresh_table()

    def view_completed(self, *args):

        self.notifications = NotificationController().find_completed()

        self.btn_completed.state = "down"

        self.refresh_table()

    def reload(self):
        self.view_all()
        self.refresh_table()