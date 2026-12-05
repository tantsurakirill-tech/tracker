class ShortNameUserError(Exception):
    def __init__(
        self,
        message: str = "Имя должно быть длиннее 5 символов",
    ):
        self.message = message
        super().__init__(self.message)


class LongNameUserError(Exception):
    def __init__(
        self,
        message: str = "Имя не может быть длиннее 50 символов",
    ):
        self.message = message
        super().__init__(self.message)


class IncorrectExperienceError(Exception):
    def __init__(
        self,
        message: str = "Введите уровень опыта от 1 до 10",
    ):
        self.message = message
        super().__init__(self.message)
