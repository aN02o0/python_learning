from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

from app.screens.home import HomeScreen
from app.screens.lessons import LessonsScreen
from app.screens.lesson import LessonScreen
from app.services.progress import ProgressService


class PythonLearningApp(App):

    def build(self):
        self.progress_service = ProgressService()
        self.progress_service.load()

        screen_manager = ScreenManager()

        screen_manager.add_widget(HomeScreen(name="home"))
        screen_manager.add_widget(LessonsScreen(name="lessons"))
        screen_manager.add_widget(LessonScreen(name="lesson"))

        return screen_manager


if __name__ == "__main__":
    PythonLearningApp().run()
