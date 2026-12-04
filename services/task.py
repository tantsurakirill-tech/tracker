from datetime import datetime

from models import Task
from repositories import TaskRepository
from exceptions.task import (
    TaskNotFoundError,
    TaskAlreadyCompletedError,
    DateTimeError,
    PriorityError,
)
from utils import validate_name


class TaskService:
    def __init__(self, task_repo: TaskRepository):
        self.task_repo = task_repo

    def get_task(self, id: int) -> Task:
        task = self.task_repo.get_by_id(id)

        if task is None:
            raise TaskNotFoundError(id)

        return task

    def create_task(
        self,
        name: str,
        user_id: int | None = None,
        deadline: str | None = None,
        category_id: int | None = None,
        priority: str = "low",
    ) -> Task:

        validate_name(name)

        if deadline != str(deadline):
            raise DateTimeError
        deadline = datetime.strptime(
            deadline, "%Y-%m-%d %H:%M:%S"
        )

        if priority not in ["low", "medium", "high"]:
            raise PriorityError

        task = self.task_repo.create(
            name=name,
            user_id=user_id,
            deadline=deadline,
            category_id=category_id,
            priority=priority,
            commit=True,
        )
        return task

    def complete_task(self, id: int) -> Task:
        task = self.get_task(id)

        if task.is_closed:
            raise TaskAlreadyCompletedError(id)
        self.task_repo.complete(id, commit=True)

        return task

    def delete_task(self, id: int) -> None:
        task = self.get_task(id)

        if task.is_closed:
            raise TaskAlreadyCompletedError(id)
        self.task_repo.delete(id, commit=True)

    def rename_task(self, id: int, new_name: str) -> Task:
        validate_name(new_name)

        task = self.task_repo.update_name(
            id, new_name, commit=True
        )

        if task is None:
            raise TaskNotFoundError(id)

        return task
