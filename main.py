from datetime import datetime

from repositories import TaskRepository
from services import TaskService
from settings import Session


with Session() as session:
    task_repo = TaskRepository(session)
    task_service = TaskService(task_repo)

    task = task_service.get_task(4)
    print(task.is_closed)
    # task_service.rename_task(4, "Задача_1")
    # print(task.name)
    # task_service.complete_task(0)
    print(task.is_closed)
    # task_service.delete_task(4)
    task_service.create_task(
        name="З",
        deadline="2026-12-23 12:30:00",
        priority="high",
    )
    task = task_repo.all()
    print(task)

    for taska in task:
        print(taska.id)

    task_1 = task_service.get_task(9)
    print(task_1.name)
