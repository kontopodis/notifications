from kivy.uix.screenmanager import Screen
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.metrics import dp

from controllers.database.notificationTextController import NotificationTextController
from models.notificationText import NotificationText

import uuid


class EditNotificationTextScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.text_id = str(uuid.uuid4())
        # Main container (TOP aligned)
        root = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(15),
            size_hint=(1, None),
        )
        root.bind(minimum_height=root.setter("height"))

        # Form layout
        form = GridLayout(
            cols=2,
            spacing=dp(10),
            size_hint_y=None,
            row_default_height=dp(40),
        )
        form.bind(minimum_height=form.setter("height"))

        # -------------------
        # TITLE
        # -------------------
        form.add_widget(
            Label(
                text="Title:",
                size_hint_x=None,
                width=dp(120),
                halign="left",
                valign="middle",
            )
        )

        self.title_input = TextInput(
            multiline=False,
            size_hint_x=1,
        )

        form.add_widget(self.title_input)

        # -------------------
        # TEXT
        # -------------------
        form.add_widget(
            Label(
                text="Text:",
                size_hint_x=None,
                width=dp(120),
                halign="left",
                valign="top",
            )
        )

        self.text_input = TextInput(
            multiline=True,
            size_hint_y=None,
            height=dp(150),
        )

        form.add_widget(self.text_input)

        # -------------------
        # BUTTON ROW
        # -------------------
        button_row = BoxLayout(
            orientation="horizontal",
            spacing=dp(10),
            size_hint_y=None,
            height=dp(40),
        )

        button_row.add_widget(Label())  # spacer

        self.cancel_button = Button(
            text="Cancel",
            size_hint=(None, None),
            size=(dp(100), dp(40)),
        )

        self.save_button = Button(
            text="Save",
            size_hint=(None, None),
            size=(dp(100), dp(40)),
        )

        button_row.add_widget(self.cancel_button)
        button_row.add_widget(self.save_button)

        root.add_widget(form)
        root.add_widget(button_row)

        # Top anchor container
        container = BoxLayout(
            orientation="vertical",
            size_hint=(1, 1),
        )

        container.add_widget(root)
        container.add_widget(Label())  # pushes form to top

        self.add_widget(container)

        # -------------------
        # FOCUS ORDER (TAB support)
        # -------------------
        self.title_input.focus_next = self.text_input
        self.text_input.focus_previous = self.title_input

        # ENTER on title moves to text
        self.title_input.bind(on_text_validate=self.focus_text)

        # Buttons
        self.save_button.bind(on_press=self.save)
        self.cancel_button.bind(on_press=self.cancel)

        # Keyboard handling (Ctrl+Enter and Esc)
        Window.bind(on_key_down=self.on_key_down)

        # Initial focus
        self.title_input.focus = True

    # -------------------
    # Focus next field
    # -------------------
    def focus_text(self, instance):
        self.text_input.focus = True

    # -------------------
    # Keyboard handling
    # -------------------
    def on_key_down(self, window, key, scancode, codepoint, modifiers):

        # Ctrl + Enter = Save
        if key == 13 and "ctrl" in modifiers:
            self.save()
            return True

        # ESC = Cancel
        if key == 27:
            self.cancel()
            return True

        return False

    # -------------------
    # Save logic
    # -------------------
    def save(self, *args):

        title = self.title_input.text.strip()
        text = self.text_input.text.strip()
        print(title, text)
        if not title or not text:
            self.show_error()
            return

        n = NotificationTextController(
            NotificationText(
                text_id=self.text_id,
                title=title,
                text=text
            )
        )

        n.update()

        app = App.get_running_app()
        notifications_screen = app.layout.sm.get_screen("notification_texts")

        notifications_screen.load_texts()
        notifications_screen.refresh_table()

        app.layout.sm.current = "notification_texts"

    # -------------------
    # Cancel logic
    # -------------------
    def cancel(self, *args):

        app = App.get_running_app()
        app.layout.sm.current = "notification_texts"

    # -------------------
    # Error highlight
    # -------------------
    def show_error(self):

        if not self.title_input.text.strip():
            self.title_input.background_color = (1, 0.8, 0.8, 1)
        else:
            self.title_input.background_color = (1, 1, 1, 1)

        if not self.text_input.text.strip():
            self.text_input.background_color = (1, 0.8, 0.8, 1)
        else:
            self.text_input.background_color = (1, 1, 1, 1)
    def load_text(self, notification_text):
        if isinstance(notification_text, NotificationText):
            self.text_input.text = notification_text.text
            self.title_input.text = notification_text.title
            self.text_id = notification_text.text_id
        else:
            raise Exception('notification_text is not a Notification Instance')