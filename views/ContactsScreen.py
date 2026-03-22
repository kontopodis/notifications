from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.metrics import dp
from kivy.app import App
from kivy.graphics import Color, Rectangle
from kivy.core.window import Window

from controllers.database.contactController import ContactController
from controllers.database.notificationController import NotificationController
from models.notification import Notification
from models.contact import Contact


WHITE = (1, 1, 1, 1)

ROW_COLOR = (0.15, 0.15, 0.15, 1)
HOVER_COLOR = (0.25, 0.45, 0.75, 1)


# -------------------------------------------------
# HOVER ROW CLASS
# -------------------------------------------------

class HoverRow(GridLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.bg_color = ROW_COLOR

        with self.canvas.before:
            self.color = Color(*self.bg_color)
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
            self.color.rgba = HOVER_COLOR
        else:
            self.color.rgba = ROW_COLOR


# -------------------------------------------------
# MAIN SCREEN
# -------------------------------------------------

class ContactsScreen(Screen):

    ROW_HEIGHT = dp(42)

    COL_NAME = dp(150)
    COL_SURNAME = dp(150)
    COL_PHONE = dp(150)
    COL_EMAIL = dp(220)
    COL_ACTIONS = dp(160)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.all_contacts = []

        main = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(10)
        )

        main.add_widget(self.build_top_section())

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

        self.load_contacts()

    # -------------------------------------------------
    # TOP SECTION
    # -------------------------------------------------

    def build_top_section(self):

        container = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(8)
        )
        container.bind(minimum_height=container.setter("height"))

        # SEARCH + ADD ROW
        row = BoxLayout(
            size_hint_y=None,
            height=self.ROW_HEIGHT,
            spacing=dp(10)
        )

        self.search = TextInput(
            hint_text="Search contact...",
            size_hint=(1, None),
            height=self.ROW_HEIGHT,
            multiline=False
        )

        self.search.bind(text=self.on_search)

        add_btn = Button(
            text="Add Contact",
            size_hint=(None, None),
            size=(dp(140), self.ROW_HEIGHT)
        )

        add_btn.bind(on_release=self.go_to_add)

        row.add_widget(self.search)
        row.add_widget(add_btn)

        container.add_widget(row)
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

        header.add_widget(self.header_label("Name", self.COL_NAME))
        header.add_widget(self.header_label("Surname", self.COL_SURNAME))
        header.add_widget(self.header_label("Phone", self.COL_PHONE))
        header.add_widget(self.header_label("Email", self.COL_EMAIL))
        header.add_widget(self.header_label("Actions", self.COL_ACTIONS))

        return header

    def header_label(self, text, width):

        lbl = Label(
            text=text,
            size_hint_x=None,
            width=width,
            bold=True,
            halign="left",
            valign="middle",
            color=WHITE
        )
        lbl.bind(size=lbl.setter("text_size"))
        return lbl

    # -------------------------------------------------
    # LOAD CONTACTS
    # -------------------------------------------------

    def load_contacts(self):

        self.all_contacts = ContactController(Contact()).findAll()
        self.refresh_table(self.all_contacts)

    # -------------------------------------------------
    # SEARCH FILTER
    # -------------------------------------------------

    def on_search(self, instance, value):

        value = value.lower()

        filtered = []

        for contact in self.all_contacts:

            if (
                value in (contact.name or "").lower()
                or value in (contact.surname or "").lower()
                or value in (contact.phone or "").lower()
                or value in (contact.email or "").lower()
            ):
                filtered.append(contact)

        self.refresh_table(filtered)

    # -------------------------------------------------
    # REFRESH TABLE
    # -------------------------------------------------

    def refresh_table(self, contacts):

        self.table.clear_widgets()

        for contact in contacts:
            self.table.add_widget(self.build_row(contact))

    # -------------------------------------------------
    # ROW
    # -------------------------------------------------

    def build_row(self, contact):

        row = HoverRow(
            cols=5,
            size_hint_y=None,
            height=self.ROW_HEIGHT
        )

        row.add_widget(self.cell(contact.name, self.COL_NAME))
        row.add_widget(self.cell(contact.surname, self.COL_SURNAME))
        row.add_widget(self.cell(contact.phone, self.COL_PHONE))
        row.add_widget(self.cell(contact.email, self.COL_EMAIL))
        row.add_widget(self.actions(contact))

        return row

    def cell(self, text, width):

        lbl = Label(
            text=text or "",
            size_hint_x=None,
            width=width,
            halign="left",
            valign="middle",
            color=WHITE
        )
        lbl.bind(size=lbl.setter("text_size"))
        return lbl

    # -------------------------------------------------
    # ACTION BUTTONS
    # -------------------------------------------------

    def actions(self, contact):

        container = BoxLayout(
            size_hint_x=None,
            width=self.COL_ACTIONS,
            spacing=dp(5)
        )

        edit = Button(text="Edit", size_hint_x=None, width=dp(70))
        delete = Button(text="Delete", size_hint_x=None, width=dp(80))
        clear = Button(text="Clear", size_hint_x=None, width=dp(80))

        edit.bind(on_release=lambda x: self.edit_contact(contact))
        delete.bind(on_release=lambda x: self.delete_contact(contact))
        clear.bind(on_release=lambda x: self.clear_notifications(contact))

        container.add_widget(edit)
        container.add_widget(delete)
        container.add_widget(clear)

        return container

    # -------------------------------------------------
    # NAVIGATION
    # -------------------------------------------------

    def go_to_add(self, *args):
        App.get_running_app().layout.sm.current = "add_contact"

    def edit_contact(self, contact):

        app = App.get_running_app()

        edit_screen = app.layout.sm.get_screen("edit_contact")
        edit_screen.load_contact(contact)

        app.layout.sm.current = "edit_contact"

    def delete_contact(self, contact):

        ContactController(contact).delete()
        self.load_contacts()

    def clear_notifications(self,contact):
        n = NotificationController(Notification())
        n.clear_notifications_per_contact(contact)

    def reload(self):
        self.load_contacts()
        self.refresh_table(self.all_contacts)
