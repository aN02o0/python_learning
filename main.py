from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

from app.screens.home import HomeScreen
from app.screens.lessons import LessonsScreen
from app.screens.lesson import LessonScreen


class PythonLearningApp(App):
    def build(self):
        manager = ScreenManager()

        manager.add_widget(HomeScreen(name="home"))
        manager.add_widget(LessonsScreen(name="lessons"))
        manager.add_widget(LessonScreen(name="lesson"))

        return manager


if __name__ == "__main__":
    PythonLearningApp().run()
