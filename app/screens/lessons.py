from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen

from app.data.lessons import LESSONS


class LessonsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=10,
        )

        title = Label(
            text="Уроки Python",
            font_size="28sp",
            size_hint_y=None,
            height=60,
        )

        self.layout.add_widget(title)

        for lesson in LESSONS:
            button = Button(
                text=f"{lesson['id']}. {lesson['title']}",
                size_hint_y=None,
                height=55,
            )

            button.bind(
                on_press=lambda instance, lesson=lesson:
                self.open_lesson(lesson)
            )

            self.layout.add_widget(button)

        back_button = Button(
            text="Назад",
            size_hint_y=None,
            height=55,
        )

        back_button.bind(
            on_press=self.go_home
        )

        self.layout.add_widget(back_button)

        self.add_widget(self.layout)

    def open_lesson(self, lesson):
        screen = self.manager.get_screen("lesson")
        screen.load_lesson(lesson)
        self.manager.current = "lesson"

    def go_home(self, instance):
        self.manager.current = "home"
