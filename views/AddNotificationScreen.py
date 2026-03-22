# =========================
# Python standard library
# =========================
import datetime
import uuid

# =========================
# Kivy core
# =========================
from kivy.app import App
from kivy.metrics import dp


# =========================
# Kivy UI components
# =========================
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.popup import Popup

from views.components.CalendarPopup import CalendarPopup

# =========================
# Your models
# =========================
from models.contact import Contact
from models.notification import Notification
from models.notificationText import NotificationText


# =========================
# Your controllers
# =========================
from controllers.database.contactController import ContactController
from controllers.database.notificationController import NotificationController
from controllers.database.notificationTextController import NotificationTextController
from controllers.TimeController import TimeController



# ============================================================
# ADD NOTIFICATION SCREEN
# ============================================================
class AddNotificationScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # =========================
        # STATE
        # =========================
        self.contacts = ContactController(Contact()).findAll()

        self.contact_id = None
        self.selected_date = None
        self.selected_text_id = None
        self.selected_text = ""
        self.selected_method = ''

        # =========================
        # MAIN LAYOUT
        # =========================
        main = BoxLayout(
            orientation="horizontal",
            spacing=dp(15),
            padding=dp(15)
        )

        # ==================================================
        # LEFT SIDE
        # ==================================================
        left = BoxLayout(
            orientation="vertical",
            size_hint_x=0.67,
            spacing=dp(10)
        )

        # ==================================================
        # TEXT PANEL
        # ==================================================
        text_panel = BoxLayout(
            orientation="vertical",
            size_hint_y=0.5,
            spacing=dp(5)
        )

        text_panel.add_widget(Label(
            text="Notification Text",
            size_hint_y=None,
            height=25
        ))

        self.text_search_input = TextInput(
            hint_text="Search text...",
            size_hint_y=None,
            height=40,
            multiline=False
        )

        self.text_search_input.bind(text=self.filter_texts)

        text_panel.add_widget(self.text_search_input)

        text_scroll = ScrollView()

        self.text_box = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=5
        )

        self.text_box.bind(
            minimum_height=self.text_box.setter("height")
        )

        text_scroll.add_widget(self.text_box)
        text_panel.add_widget(text_scroll)

        self.load_texts()

        left.add_widget(text_panel)

        # ==================================================
        # FORM PANEL
        # ==================================================
        form_panel = BoxLayout(
            orientation="vertical",
            size_hint_y=0.5,
            spacing=dp(10)
        )

        # METHOD
        form_panel.add_widget(Label(text="Send Via", size_hint_y=None, height=25))

        method_box = BoxLayout(size_hint_y=None, height=40, spacing=10)

        self.email_radio = ToggleButton(text="Email", group="method", state="down")
        self.phone_radio = ToggleButton(text="Phone", group="method")

        method_box.add_widget(self.email_radio)
        method_box.add_widget(self.phone_radio)

        form_panel.add_widget(method_box)

        # DATE TIME
        form_panel.add_widget(Label(text="Date Time", size_hint_y=None, height=25))

        time_box = BoxLayout(size_hint_y=None, height=40, spacing=10)

        self.date_btn = Button(text="Select Date")
        self.date_btn.bind(on_press=self.open_calendar)

        time_box.add_widget(self.date_btn)

        form_panel.add_widget(time_box)

        # ==================================================
        # REPEAT SETTINGS (NEW)
        # ==================================================
        repeat_box = BoxLayout(
            size_hint_y=None,
            height=40,
            spacing=10
        )

        repeat_box.add_widget(Label(
            text="Repeat",
            size_hint_x=None,
            width=60
        ))

        self.repeat_input = TextInput(
            multiline=False,
            input_filter="int",
            hint_text="Number",
            size_hint=(None, 1),
            width=100
        )

        repeat_box.add_widget(self.repeat_input)

        repeat_box.add_widget(Label(
            text="Every",
            size_hint_x=None,
            width=60
        ))

        self.every_spinner = Spinner(
            text="1 month",
            values=(
                "1 month",
                "3 months",
                "6 months",
                "12 months",
                "24 months"
            ),
            size_hint=(None, 1),
            width=140
        )

        repeat_box.add_widget(self.every_spinner)

        form_panel.add_widget(repeat_box)

        # SAVE BUTTONS
        btn_row = BoxLayout(size_hint_y=None, height=45, spacing=10)

        btn_row.add_widget(Label())

        save_btn = Button(text="Save", size_hint=(None, 1), width=120)
        cancel_btn = Button(text="Cancel", size_hint=(None, 1), width=120)

        save_btn.bind(on_press=self.save_notification)
        cancel_btn.bind(on_press=self.cancel)

        btn_row.add_widget(cancel_btn)
        btn_row.add_widget(save_btn)

        form_panel.add_widget(btn_row)

        left.add_widget(form_panel)

        # ==================================================
        # RIGHT SIDE CONTACTS
        # ==================================================
        right = BoxLayout(
            orientation="vertical",
            size_hint_x=0.33,
            spacing=dp(10)
        )

        right.add_widget(Label(text="Contacts", size_hint_y=None, height=30))

        self.search_input = TextInput(
            hint_text="Search contact...",
            size_hint_y=None,
            height=40
        )

        self.search_input.bind(text=self.filter_contacts)

        right.add_widget(self.search_input)

        scroll = ScrollView()

        self.contact_box = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=5
        )

        self.contact_box.bind(minimum_height=self.contact_box.setter("height"))

        scroll.add_widget(self.contact_box)

        right.add_widget(scroll)

        self.populate_contacts(self.contacts)

        main.add_widget(left)
        main.add_widget(right)

        self.add_widget(main)

    # ==================================================
    # TEXT FUNCTIONS
    # ==================================================
    def load_texts(self):

        self.texts = NotificationTextController(
            NotificationText()
        ).findAll()

        self.populate_texts(self.texts)

    def populate_texts(self, texts):

        self.text_box.clear_widgets()

        for txt in texts:

            btn = ToggleButton(
                text=txt.title,
                group="texts",
                size_hint_y=None,
                height=40
            )

            btn.text_id = txt.text_id
            btn.full_text = txt.text

            btn.bind(on_press=self.select_text)

            self.text_box.add_widget(btn)

    def select_text(self, instance):

        self.selected_text_id = instance.text_id
        self.selected_text = instance.full_text

    def filter_texts(self, instance, value):

        value = value.lower()

        filtered = [
            t for t in self.texts
            if value in t.title.lower()
            or value in t.text.lower()
        ]

        self.populate_texts(filtered)

    # ==================================================
    # CONTACT FUNCTIONS
    # ==================================================
    def populate_contacts(self, contacts):

        self.contact_box.clear_widgets()

        for person in contacts:

            btn = ToggleButton(
                text=f"{person.name} {person.surname}",
                group="contacts",
                size_hint_y=None,
                height=40
            )

            btn.contact_id = person.contact_id

            btn.bind(on_press=self.select_contact)

            self.contact_box.add_widget(btn)

    def select_contact(self, instance):
        self.contact_id = instance.contact_id

    def reload(self):
        self.contacts = ContactController(Contact()).findAll()
        self.populate_contacts(self.contacts)
        self.load_texts()

    def filter_contacts(self, instance, text):

        text = text.lower()

        filtered = [
            c for c in self.contacts
            if text in c.name.lower()
            or text in c.surname.lower()
        ]

        self.populate_contacts(filtered)

    # ==================================================
    # DATE
    # ==================================================
    def open_calendar(self, *args):
        CalendarPopup(self.set_date).open()

    def set_date(self, selected_date):
        self.selected_date = selected_date
        self.date_btn.text = selected_date.strftime("%Y-%m-%d")

    # ==================================================
    # SAVE / CANCEL
    # ==================================================
    def save_notification(self, *args):

        repeat_value = self.repeat_input.text
        every_value = self.every_spinner.text

        print("Repeat:", repeat_value)
        print("Every:", every_value)
        if self.phone_radio.state == 'down':
            self.selected_method = 'phone'
        else:
            self.selected_method = 'email'

        if self.selected_date is None:
            self.selected_date = datetime.date.today()
        contact_ob = ContactController(Contact(contact_id=str(self.contact_id))).findOne()
        text_ob = NotificationTextController(NotificationText(text_id=self.selected_text_id)).findOne()
        notification = Notification(

            contact=contact_ob,
            notification_id=str(uuid.uuid4()),
            text=text_ob,
            time=self.selected_date,
            communication_method=self.selected_method,
            completed=False

        )
        if notification.time == datetime.date.today():
            self.save_loop(int(repeat_value),every_value,notification)
        else:
            n = NotificationController(notification)
            n.add()


        self.cancel()

    def cancel(self, *args):

        self.selected_date = None
        self.date_btn.text = 'Select Date'
        app = App.get_running_app()
        screen = app.layout.sm.get_screen("notifications")
        screen.view_all()
        screen.refresh_table()
        app.layout.sm.current = "notifications"

    def save_loop(self,repeat,time,notification):
        t = TimeController(notification.time)

        for i in range(repeat):

            if time == '1 month':
                notification.notification_id = str(uuid.uuid4())
                notification.time = t.get_1_month_date()
                save = NotificationController(notification)
                save.add()
                t.time = notification.time
                print(t.time)

            if time == '3 months':
                notification.notification_id = str(uuid.uuid4())
                notification.time = t.get_3_month_date()
                save = NotificationController(notification)
                save.add()
                t.time = notification.time
                print(t.time)

            if time == '6 months':
                notification.notification_id = str(uuid.uuid4())
                notification.time = t.get_6_month_date()
                save = NotificationController(notification)
                save.add()
                t.time = notification.time
                print(t.time)

            if time == '12 months':
                notification.notification_id = str(uuid.uuid4())
                notification.time = t.get_12_month_date()
                save = NotificationController(notification)
                save.add()
                t.time = notification.time
                print(t.time)

            if time == '24 months':
                notification.notification_id = str(uuid.uuid4())
                notification.time = t.get_24_month_date()
                save = NotificationController(notification)
                save.add()
                t.time = notification.time
                print(t.time)

