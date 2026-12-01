from models import Task
from repositories import TaskRepository
from exceptions.task import (
    TaskNotFoundError,
    ShortTaskNameError,
    LongTaskNameError,
)


class TaskService:
    def __init__(self, task_repo: TaskRepository):
        self.task_repo = task_repo

    def rename_task(self, id: int, new_name: str) -> Task:
        new_name = new_name.strip()

        if len(new_name) < 3:
            raise ShortTaskNameError()
        if len(new_name) > 100:
            raise LongTaskNameError()

        task = self.task_repo.update_name(
            id, new_name, commit=True
        )

        if task is None:
            raise TaskNotFoundError()

        return task
