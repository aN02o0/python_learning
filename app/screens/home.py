from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen


class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20,
        )

        title = Label(
            text="Python Learning",
            font_size="32sp",
        )

        description = Label(
            text="Изучай Python шаг за шагом",
            font_size="20sp",
        )

        lessons_button = Button(
            text="Начать обучение",
            size_hint_y=None,
            height=60,
        )

        lessons_button.bind(
            on_press=self.open_lessons
        )

        layout.add_widget(title)
        layout.add_widget(description)
        layout.add_widget(lessons_button)

        self.add_widget(layout)

    def open_lessons(self, instance):
        self.manager.current = "lessons"
