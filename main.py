from datetime import datetime

from repositories import TaskRepository
from repositories import UserRepository
from settings import Session


with Session() as session:
    user_repo = UserRepository(session)
    task_repo = TaskRepository(session)
    #
    # user = user_repo.create(
    #     name="Гоча", experience=1, commit=True
    # )
    #
    # task = task_repo.create(
    #     name="Task_1",
    #     user_id=user.id,
    #     deadline=datetime.now(),
    #     commit=True,
    # )

    task = task_repo.get_by_id(3)
    print(task.name)

    task_repo.update_name(task.id, "Task 4", commit=True)

    task = task_repo.get_by_id(task.id)
    print(task.name)
