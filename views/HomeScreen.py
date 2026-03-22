import datetime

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

from controllers.database.notificationController import NotificationController
from controllers.database.contactController import ContactController
from models.notification import Notification
from models.contact import Contact

from GmailController import GmailController


WHITE = (1, 1, 1, 1)
GREEN = (0.2, 1, 0.2, 1)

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

        self.bg.rgba = HOVER_COLOR if inside else ROW_COLOR


# -------------------------------------------------
# MAIN SCREEN
# -------------------------------------------------

class HomeScreen(Screen):

    ROW_HEIGHT = dp(42)

    COL_NAME = dp(140)
    COL_SURNAME = dp(140)
    COL_METHOD = dp(140)
    COL_TIME = dp(180)
    COL_STATUS = dp(120)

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

        self.load_notifications()
        self.refresh_table()

    # -------------------------------------------------
    # TOP BAR
    # -------------------------------------------------

    def build_top_bar(self):

        bar = BoxLayout(
            size_hint_y=None,
            height=self.ROW_HEIGHT,
            spacing=dp(10)
        )

        title = Label(
            text="Pending Notifications",
            color=WHITE,
            halign="left",
            valign="middle"
        )
        title.bind(size=title.setter("text_size"))



        spacer = BoxLayout()

        send_btn = Button(
            text="Send Now",
            size_hint=(None, None),
            size=(dp(140), self.ROW_HEIGHT)
        )


        send_btn.bind(on_release=self.send_notifications)


        bar.add_widget(title)
        bar.add_widget(spacer)
        bar.add_widget(send_btn)

        container = BoxLayout(
            orientation="vertical",
            size_hint_y=None
        )
        container.bind(minimum_height=container.setter("height"))

        container.add_widget(bar)
        container.add_widget(self.build_header())

        return container

    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------

    def build_header(self):

        header = GridLayout(
            cols=5,
            size_hint_y=None,
            height=self.ROW_HEIGHT
        )

        header.add_widget(self.header("Name", self.COL_NAME))
        header.add_widget(self.header("Surname", self.COL_SURNAME))
        header.add_widget(self.header("Method", self.COL_METHOD))
        header.add_widget(self.header("Time", self.COL_TIME))
        header.add_widget(self.header("Status", self.COL_STATUS))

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
    # LOAD DATA
    # -------------------------------------------------

    def load_notifications(self):

        self.notifications = NotificationController().find_not_completed()

    # -------------------------------------------------
    # REFRESH TABLE
    # -------------------------------------------------

    def refresh_table(self):

        self.table.clear_widgets()

        now = datetime.date.today()

        for notification in self.notifications:

            contact = ContactController(
                Contact(notification.contact.contact_id)
            ).findOne()

            ready = notification.time < now

            color = GREEN if ready else WHITE

            row = HoverRow(
                cols=5,
                size_hint_y=None,
                height=self.ROW_HEIGHT
            )

            row.add_widget(self.cell(contact.name, self.COL_NAME, color))
            row.add_widget(self.cell(contact.surname, self.COL_SURNAME, color))
            row.add_widget(self.cell(notification.communication_method, self.COL_METHOD, color))
            row.add_widget(self.cell(str(notification.time), self.COL_TIME, color))

            status = "READY" if ready else "WAITING"

            row.add_widget(self.cell(status, self.COL_STATUS, color))

            self.table.add_widget(row)
            GmailController()

    # -------------------------------------------------
    # CELL
    # -------------------------------------------------

    def cell(self, text, width, color):

        lbl = Label(
            text=str(text),
            size_hint_x=None,
            width=width,
            halign="left",
            valign="middle",
            color=color
        )

        lbl.bind(size=lbl.setter("text_size"))

        return lbl

    # -------------------------------------------------
    # SEND NOTIFICATIONS
    # -------------------------------------------------

    def send_notifications(self, *args):

        now = datetime.date.today()

        for notification in self.notifications:

            if notification.time <= now:

                GmailController().send_mail(
                    notification.contact.email,
                    notification.text.title,
                    notification.text.text
                )
                notification.completed = True

                NotificationController(notification).update()




        self.load_notifications()
        self.refresh_table()
    def settings_screen(self,*args):
        app = App.get_running_app()
        notifications_screen = app.layout.sm.get_screen("settings_screen")
        app.layout.sm.current = "settings_screen"

    def reload(self):
        self.load_notifications()
        self.refresh_table()