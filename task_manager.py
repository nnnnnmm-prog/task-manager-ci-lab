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
        # БАГ: удаляет первую задачу вместо совпадающей
        if title in self.tasks:
            self.tasks.remove(title)
            return True
        return False

    def count_tasks(self) -> int:
        """Возвращает количество задач."""
        # БАГ: Захардкоженный результат
        return len(self.tasks)

    def get_task(self, index: int) -> str:
        """Возвращает задачу по индексу.
        При неверном индексе должен выбрасывать IndexError."""
        # БАГ: Вместо исключения возвращает None
        if index < 0 or index >= len(self.tasks):
            raise IndexError("Task index out of range")
        return self.tasks[index]