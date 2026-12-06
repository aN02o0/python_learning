from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen


class LessonScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=20,
        )

        self.title = Label(
            text="",
            font_size="28sp",
            size_hint_y=None,
            height=70,
        )

        self.description = Label(
            text="",
            font_size="19sp",
        )

        back_button = Button(
            text="К урокам",
            size_hint_y=None,
            height=55,
        )

        back_button.bind(
            on_press=self.go_back
        )

        self.layout.add_widget(self.title)
        self.layout.add_widget(self.description)
        self.layout.add_widget(back_button)

        self.add_widget(self.layout)

    def load_lesson(self, lesson):
        self.title.text = lesson["title"]
        self.description.text = lesson["description"]

    def go_back(self, instance):
        self.manager.current = "lessons"
