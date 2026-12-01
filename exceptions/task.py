class TaskNotFoundError(Exception):
    def __init__(
        self,
        message: str = "Такой задачи не существует",
    ):
        self.message = message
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
