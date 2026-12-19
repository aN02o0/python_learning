import json
import os

from kivy.app import App

from app.models.progress import Progress


class ProgressService:
    FILE_NAME = "progress.json"

    def __init__(self):
        self.progress = Progress()

    @property
    def file_path(self) -> str:
        return os.path.join(App.get_running_app().user_data_dir, self.FILE_NAME)

    def load(self) -> Progress:
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            completed_lessons = data.get("completed_lessons", [])

            self.progress = Progress(
                completed_lessons=[
                    int(lesson_id) for lesson_id in completed_lessons
                ]
            )

        except (FileNotFoundError, json.JSONDecodeError, ValueError, TypeError):
            self.progress = Progress()

        return self.progress

    def save(self) -> None:
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

        data = {
            "completed_lessons": self.progress.completed_lessons
        }

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def complete_lesson(self, lesson_id: int) -> None:
        self.progress.complete_lesson(lesson_id)
        self.save()

    def is_completed(self, lesson_id: int) -> bool:
        return self.progress.is_completed(lesson_id)

    @property
    def completed_count(self) -> int:
        return self.progress.completed_count
