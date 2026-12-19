from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen


class LessonScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        self.title_label = Label(
            text="Урок",
            font_size=28
        )

        self.description_label = Label(
            text="",
            font_size=18
        )

        self.complete_button = Button(
            text="Отметить урок как пройденный",
            size_hint_y=None,
            height=60
        )

        self.back_button = Button(
            text="К урокам",
            size_hint_y=None,
            height=60
        )

        layout.add_widget(self.title_label)
        layout.add_widget(self.description_label)
        layout.add_widget(self.complete_button)
        layout.add_widget(self.back_button)

        self.add_widget(layout)

        self.complete_button.bind(
            on_press=self.complete_lesson
        )

        self.back_button.bind(
            on_press=self.go_to_lessons
        )

        self.current_lesson = None

    def load_lesson(self, lesson):
        self.current_lesson = lesson

        self.title_label.text = lesson["title"]
        self.description_label.text = lesson["description"]

        progress_service = App.get_running_app().progress_service

        if progress_service.is_completed(lesson["id"]):
            self.complete_button.text = "Урок пройден ✓"
            self.complete_button.disabled = True
        else:
            self.complete_button.text = "Отметить урок как пройденный"
            self.complete_button.disabled = False

    def complete_lesson(self, instance):
        if self.current_lesson is None:
            return

        app = App.get_running_app()

        app.progress_service.complete_lesson(
            self.current_lesson["id"]
        )

        self.complete_button.text = "Урок пройден ✓"
        self.complete_button.disabled = True

    def go_to_lessons(self, instance):
        self.manager.current = "lessons"
