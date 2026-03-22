from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from views.HomeScreen import HomeScreen
from views.AddContactScreen import AddContactScreen
from views.ContactsScreen import ContactsScreen
from views.ContactsEditScreen import ContactEditScreen
from views.AddNotificationScreen import AddNotificationScreen
from views.NotificationsScreen import NotificationsScreen
from views.SettingsScreen import SettingsScreen
from views.notificationTextScreen import NotificationTextsScreen
from views.AddNotificationTextScreen import AddNotificationTextScreen
from views.EditNotificationTextScreen import EditNotificationTextScreen
class NavButton(Button):
    pass




from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle


SIDEBAR_BG = (0.12, 0.12, 0.12, 1)
ACTIVE_BG = (0.2, 0.6, 1, 1)
INACTIVE_BG = (0.18, 0.18, 0.18, 1)


class SidebarNav(BoxLayout):

    def __init__(self, screen_manager, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.size_hint_x = None
        self.width = dp(200)
        self.spacing = dp(5)
        self.padding = dp(10)

        self.sm = screen_manager
        self.buttons = {}

        # background
        with self.canvas.before:
            Color(*SIDEBAR_BG)
            self.rect = Rectangle(pos=self.pos, size=self.size)

        self.bind(pos=self.update_rect, size=self.update_rect)

        # Navigation buttons
        self.add_nav_button("home", "Home")
        self.add_nav_button("notifications", "Notifications")
        self.add_nav_button("contacts", "Contacts")
        self.add_nav_button("notification_texts", "Texts")
        self.add_nav_button("settings_screen", "Settings")

        # spacer pushes items to top
        self.add_widget(BoxLayout())

        self.set_active("home")

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

    def add_nav_button(self, screen_name, text):

        btn = Button(
            text=text,
            size_hint_y=None,
            height=dp(45),
            background_normal="",
            background_color=INACTIVE_BG
        )

        btn.bind(on_release=lambda x: self.switch(screen_name))

        self.buttons[screen_name] = btn

        self.add_widget(btn)

    def switch(self, screen_name):

        app = App.get_running_app()
        screen = app.layout.sm.get_screen(screen_name)
        screen.reload()


        self.sm.current = screen_name

        self.set_active(screen_name)

    def set_active(self, active):

        for name, btn in self.buttons.items():

            if name == active:
                btn.background_color = ACTIVE_BG
            else:
                btn.background_color = INACTIVE_BG

class MainLayout(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "horizontal"

        self.sm = ScreenManager()
        self.sm.transition = FadeTransition()

        self.sm.add_widget(HomeScreen(name="home"))
        self.sm.add_widget(AddContactScreen(name="add_contact"))
        self.sm.add_widget(ContactsScreen(name="contacts"))
        self.sm.add_widget(ContactEditScreen(name="edit_contact"))
        self.sm.add_widget(NotificationsScreen(name="notifications"))
        self.sm.add_widget(AddNotificationScreen(name="add_notification"))
        self.sm.add_widget(SettingsScreen(name="settings_screen"))
        self.sm.add_widget(NotificationTextsScreen(name='notification_texts'))
        self.sm.add_widget(AddNotificationTextScreen(name='add_notification_text'))
        self.sm.add_widget(EditNotificationTextScreen(name='edit_notification_text'))

        # ADD SIDEBAR FIRST
        self.sidebar = SidebarNav(self.sm)

        self.add_widget(self.sidebar)

        # THEN MAIN CONTENT
        self.add_widget(self.sm)

class MyApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = MainLayout()


    def build(self):
        return self.layout



def job():
    print("I'm working...")

if __name__ == "__main__":

    MyApp().run()