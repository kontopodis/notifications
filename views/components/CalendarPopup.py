from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from datetime import date, timedelta
from calendar import monthrange

class CalendarPopup(Popup):

    def __init__(self, on_select, **kwargs):
        super().__init__(**kwargs)

        self.title = "Select Date"
        self.size_hint = (0.9, 0.8)

        self.on_select = on_select
        self.current = date.today()

        root = BoxLayout(
            orientation="vertical",
            spacing=5,
            padding=10
        )

        header = BoxLayout(size_hint_y=None, height=40)

        prev_btn = Button(text="<")
        next_btn = Button(text=">")
        self.month_label = Label()

        prev_btn.bind(on_press=self.prev_month)
        next_btn.bind(on_press=self.next_month)

        header.add_widget(prev_btn)
        header.add_widget(self.month_label)
        header.add_widget(next_btn)

        self.grid = BoxLayout(
            orientation="vertical",
            spacing=5
        )

        root.add_widget(header)
        root.add_widget(self.grid)

        self.add_widget(root)

        self.build_calendar()

    def build_calendar(self):

        self.grid.clear_widgets()
        self.month_label.text = self.current.strftime("%B %Y")

        header = BoxLayout(size_hint_y=None, height=30)

        for d in ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]:
            header.add_widget(Label(text=d))

        self.grid.add_widget(header)

        first_weekday, days = monthrange(
            self.current.year,
            self.current.month
        )

        first_weekday = (first_weekday + 6) % 7

        row = BoxLayout(size_hint_y=None, height=40)

        for _ in range(first_weekday):
            row.add_widget(Label())

        for day in range(1, days + 1):

            btn = Button(text=str(day))
            btn.bind(on_press=self.select_day)

            row.add_widget(btn)

            if len(row.children) == 7:
                self.grid.add_widget(row)
                row = BoxLayout(size_hint_y=None, height=40)

        if row.children:

            while len(row.children) < 7:
                row.add_widget(Label())

            self.grid.add_widget(row)

    def select_day(self, btn):

        selected = date(
            self.current.year,
            self.current.month,
            int(btn.text)
        )

        self.on_select(selected)
        self.dismiss()

    def prev_month(self, *args):

        first = self.current.replace(day=1)
        self.current = first - timedelta(days=1)

        self.build_calendar()

    def next_month(self, *args):

        days = monthrange(
            self.current.year,
            self.current.month
        )[1]

        self.current = (
            self.current.replace(day=days)
            + timedelta(days=1)
        )

        self.build_calendar()
