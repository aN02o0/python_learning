from dataclasses import dataclass, field


@dataclass
class Progress:
    completed_lessons: list[int] = field(default_factory=list)

    def is_completed(self, lesson_id: int) -> bool:
        return lesson_id in self.completed_lessons

    def complete_lesson(self, lesson_id: int) -> None:
        if lesson_id not in self.completed_lessons:
            self.completed_lessons.append(lesson_id)

    @property
    def completed_count(self) -> int:
        return len(self.completed_lessons)
