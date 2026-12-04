class TaskNotFoundError(Exception):
    def __init__(self, id: int):
        self.message = f"Задача с id = {id} не найдена"
        super().__init__(self.message)


class ShortTaskNameError(Exception):
    def __init__(
        self,
        message: str = "Введенное имя должно быть длиннее 3х символов",
    ):
        self.message = message
        super().__init__(self.message)


class LongTaskNameError(Exception):
    def __init__(
        self,
        message: str = "Введенное имя должно быть короче 100 символов",
    ):
        self.message = message
        super().__init__(self.message)


class TaskAlreadyCompletedError(Exception):
    def __init__(self, id: int):
        self.message = f"Задача с id = {id} уже выполнена"
        super().__init__(self.message)


class DateTimeError(Exception):
    def __init__(
        self,
        message: str = 'Введите корректный срок выполнения задачи: "г-м-д ч:м:с"',
    ):
        self.message = message
        super().__init__(self.message)


class PriorityError(Exception):
    def __init__(
        self,
        message: str = 'Приоритет может быть только: "low", "medium", "high"',
    ):
        self.message = message
        super().__init__(self.message)
