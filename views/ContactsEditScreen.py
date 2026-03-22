from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.metrics import dp
from kivy.clock import Clock

from controllers.database.contactController import ContactController
from models.contact import Contact

import re


WHITE = (1, 1, 1, 1)
RED = (1, 0.2, 0.2, 1)


class ContactEditScreen(Screen):

    FIELD_HEIGHT = dp(40)
    LABEL_WIDTH = dp(120)
    MAX_FORM_WIDTH = dp(500)

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.contact = None
        self.fields = {}
        self.error_labels = {}

        root = AnchorLayout(anchor_x="center", anchor_y="top", padding=dp(30))

        self.container = BoxLayout(
            orientation="vertical",
            size_hint=(None, None),
            width=self.MAX_FORM_WIDTH,
            spacing=dp(20)
        )

        self.container.bind(minimum_height=self.container.setter("height"))

        self.grid = GridLayout(
            cols=2,
            spacing=dp(10),
            row_force_default=True,
            row_default_height=self.FIELD_HEIGHT,
            size_hint_y=None
        )

        self.grid.bind(minimum_height=self.grid.setter("height"))

        # Fields
        self.create_field("name", "Name")
        self.create_field("surname", "Surname")
        self.create_field("phone", "Phone", numeric=True)
        self.create_field("email", "Email")

        self.configure_focus()

        self.container.add_widget(self.grid)
        self.container.add_widget(self.create_buttons())

        root.add_widget(self.container)
        self.add_widget(root)

    # -------------------------
    # FIELD CREATION
    # -------------------------

    def create_field(self, key, label_text, numeric=False):

        label = Label(
            text=label_text,
            size_hint_x=None,
            width=self.LABEL_WIDTH,
            halign="left",
            valign="middle",
            color=WHITE
        )

        label.bind(size=label.setter("text_size"))

        input_field = TextInput(
            multiline=False,
            write_tab=False
        )

        if numeric:
            input_field.input_filter = "int"

        input_field.bind(on_text_validate=self.on_enter_key)
        input_field.bind(text=lambda instance, value: self.clear_error(key))

        self.fields[key] = input_field

        self.grid.add_widget(label)
        self.grid.add_widget(input_field)

    # -------------------------
    # BUTTONS
    # -------------------------

    def create_buttons(self):

        container = AnchorLayout(anchor_x="right", size_hint_y=None, height=dp(50))

        buttons = BoxLayout(
            size_hint=(None, None),
            size=(dp(300), dp(40)),
            spacing=dp(10)
        )

        save_btn = Button(text="Save")
        delete_btn = Button(text="Delete")
        cancel_btn = Button(text="Cancel")

        save_btn.bind(on_release=self.save_contact)
        delete_btn.bind(on_release=self.delete_contact)
        cancel_btn.bind(on_release=self.cancel_edit)

        buttons.add_widget(save_btn)
        buttons.add_widget(delete_btn)
        buttons.add_widget(cancel_btn)

        container.add_widget(buttons)

        return container

    # -------------------------
    # LOAD CONTACT
    # -------------------------

    def load_contact(self, contact):

        self.contact = contact

        self.fields["name"].text = contact.name or ""
        self.fields["surname"].text = contact.surname or ""
        self.fields["phone"].text = contact.phone or ""
        self.fields["email"].text = contact.email or ""

        Clock.schedule_once(lambda dt: setattr(self.fields["name"], "focus", True))

    # -------------------------
    # FOCUS CONFIG
    # -------------------------

    def configure_focus(self):

        order = ["name", "surname", "phone", "email"]

        for i, key in enumerate(order):

            field = self.fields[key]

            if i < len(order) - 1:
                field.focus_next = self.fields[order[i + 1]]

            if i > 0:
                field.focus_previous = self.fields[order[i - 1]]

    # -------------------------
    # ENTER NAVIGATION
    # -------------------------

    def on_enter_key(self, instance):

        if instance.focus_next:
            instance.focus = False
            instance.focus_next.focus = True
        else:
            self.save_contact()

    # -------------------------
    # VALIDATION
    # -------------------------

    def validate(self):

        valid = True

        if not self.fields["name"].text.strip():
            self.show_error("name", "Name required")
            valid = False

        if not self.fields["phone"].text.strip():
            self.show_error("phone", "Phone required")
            valid = False

        email = self.fields["email"].text.strip()

        if email and not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
            self.show_error("email", "Invalid email")
            valid = False

        return valid

    # -------------------------
    # ERROR UI
    # -------------------------

    def show_error(self, key, message):

        field = self.fields[key]
        field.background_color = (1, 0.8, 0.8, 1)

        if key not in self.error_labels:

            label = Label(
                text=message,
                color=RED,
                size_hint_y=None,
                height=dp(20)
            )

            self.error_labels[key] = label
            self.container.add_widget(label)

    def clear_error(self, key):

        field = self.fields[key]
        field.background_color = (1, 1, 1, 1)

        if key in self.error_labels:
            self.container.remove_widget(self.error_labels[key])
            del self.error_labels[key]

    # -------------------------
    # SAVE
    # -------------------------

    def save_contact(self, *args):

        if not self.validate():
            return

        updated = Contact(
            contact_id=self.contact.contact_id,
            name=self.fields["name"].text,
            surname=self.fields["surname"].text,
            phone=self.fields["phone"].text,
            email=self.fields["email"].text
        )

        ContactController(updated).update()

        app = App.get_running_app()
        contact_screen = app.layout.sm.get_screen("contacts")

        contact_screen.contacts = ContactController(Contact()).findAll()
        contact_screen.build_table()

        app.layout.sm.current = "contacts"

    # -------------------------
    # DELETE
    # -------------------------

    def delete_contact(self, *args):

        ContactController(self.contact).delete()

        app = App.get_running_app()
        contact_screen = app.layout.sm.get_screen("contacts")

        contact_screen.contacts = ContactController(Contact()).findAll()
        contact_screen.build_table()

        app.layout.sm.current = "contacts"

    # -------------------------
    # CANCEL
    # -------------------------

    def cancel_edit(self, *args):

        App.get_running_app().layout.sm.current = "contacts"