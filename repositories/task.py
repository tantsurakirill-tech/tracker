from datetime import datetime

from models import Task


class TaskRepository:
    def __init__(self, session):
        self.session = session

    def all(self) -> list[Task]:
        return self.session.query(Task).all()

    def get_by_id(self, id: int) -> Task | None:
        return self.session.get(Task, id)

    def create(
        self,
        name: str,
        user_id: int | None = None,
        deadline: str | None = None,
        category_id: int | None = None,
        priority: str = "low",
        commit: bool = False,
    ) -> Task:
        task = Task(
            name=name,
            user_id=user_id,
            deadline=deadline,
            category_id=category_id,
            priority=priority,
        )
        self.session.add(task)

        self._commit_or_flush(commit)

        return task

    def update_name(
        self, id: int, new_name: str, commit: bool = False
    ) -> Task | None:
        task = self.get_by_id(id)

        if task is None:
            return None

        task.name = new_name

        self._commit_or_flush(commit)
        return task

    def complete(
        self, id: int, commit: bool = False
    ) -> Task | None:
        task = self.get_by_id(id)

        if task is None:
            return None

        task.is_closed = True

        self._commit_or_flush(commit)
        return task

    def delete(self, id: int, commit: bool = False) -> bool:
        task = self.get_by_id(id)

        if task is None:
            return False

        self.session.delete(task)

        self._commit_or_flush(commit)

        return True

    def get_by_user(self, user_id: int) -> list[Task]:
        return (
            self.session.query(Task)
            .filter_by(user_id=user_id)
            .order_by(Task.id)
            .all()
        )

    def get_completed(self) -> list[Task]:
        return (
            self.session.query(Task)
            .filter_by(is_closed=True)
            .order_by(Task.id)
            .all()
        )

    def get_uncompleted_by_user(
        self, user_id: int
    ) -> list[Task]:
        return (
            self.session.query(Task)
            .filter_by(user_id=user_id, is_closed=True)
            .order_by(Task.id)
            .all()
        )

    def _commit_or_flush(
        self, commit: bool = False
    ) -> None:
        if commit:
            self.session.commit()
        else:
            self.session.flush()
