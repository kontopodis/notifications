import os.path

from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import Screen
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle


class Card(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.padding = dp(15)
        self.spacing = dp(10)

        with self.canvas.before:
            Color(0.15, 0.15, 0.18, 1)
            self.rect = RoundedRectangle(radius=[dp(12)])

        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class SettingsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # ROOT LAYOUT
        root = BoxLayout(
            orientation='vertical',
            padding=dp(20),
            spacing=dp(20)
        )

        # TITLE
        title = Label(
            text="Settings",
            size_hint_y=None,
            height=dp(50),
            font_size="26sp",
            bold=True,
            halign="left",
            valign="middle"
        )
        title.bind(size=title.setter('text_size'))

        root.add_widget(title)

        # CARD SECTION
        gmail_card = Card(
            orientation='vertical',
            size_hint_y=None,
            height=dp(140)
        )

        # LABEL
        gmail_label = Label(
            text="Gmail Credentials",
            size_hint_y=None,
            height=dp(25),
            halign="left",
            valign="middle",
            font_size="16sp"
        )
        gmail_label.bind(size=gmail_label.setter('text_size'))

        gmail_card.add_widget(gmail_label)

        # INPUT ROW
        input_row = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(45),
            spacing=dp(10)
        )

        self.gmail_data = TextInput(
            multiline=False,
            hint_text="Enter credential file path...",
            padding=[dp(10), dp(10)],
            background_normal='',
            background_color=(0.2, 0.2, 0.24, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 1, 1, 1)
        )

        self.gmail_btn = Button(
            text="Save",
            size_hint_x=None,
            width=dp(90),
            background_normal='',
            background_color=(0.2, 0.55, 0.9, 1),
            bold=True
        )

        self.gmail_btn.bind(on_release=self.save_gmail)

        input_row.add_widget(self.gmail_data)
        input_row.add_widget(self.gmail_btn)

        gmail_card.add_widget(input_row)

        root.add_widget(gmail_card)

        # spacer
        root.add_widget(Widget())

        self.add_widget(root)

        self.load_gmail()

    def save_gmail(self, *args):
        with open('gmail_credentials.json', 'w') as file:
            file.write(self.gmail_data.text)

    def load_gmail(self):
        if os.path.exists('gmail_credentials.json'):
            with open('gmail_credentials.json') as file:
                self.gmail_data.text = file.read()
        else:
            with open('gmail_credentials.json', 'w') as file:
                file.write("")

    def reload(self):
        pass