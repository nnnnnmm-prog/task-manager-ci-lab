# task_manager.py
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title: str) -> bool:
        """Добавляет задачу в список. Возвращает True при успехе."""
        if not title or not title.strip():
            return False
        self.tasks.append(title)
        return True

    def remove_task(self, title: str) -> bool:
        """Удаляет задачу по названию. Возвращает True, если задача была удалена."""
        # БАГ ДЛЯ СТУДЕНТОВ: удаляет первую задачу вместо совпадающей
        if self.tasks:
            self.tasks.pop(0)
            return True
        return False

    def count_tasks(self) -> int:
        """Возвращает количество задач."""
        # БАГ ДЛЯ СТУДЕНТОВ: Захардкоженный результат
        return 5

    def get_task(self, index: int) -> str:
        """Возвращает задачу по индексу.
        При неверном индексе должен выбрасывать IndexError."""
        # БАГ ДЛЯ СТУДЕНТОВ: Вместо исключения возвращает None
        if index < len(self.tasks):
            return self.tasks[index]
        return None