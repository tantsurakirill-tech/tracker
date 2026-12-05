from exceptions.user import IncorrectExperienceError
from models import User
from repositories import UserRepository
from utils import valid_name_user


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def get_user_by_id(self, user_id: int) -> User | None:
        return self.user_repository.get_user_by_id(user_id)

    def create_user(
        self,
        name: str,
        experience: int,
        commit: bool = False,
    ) -> User:
        valid_name_user(name)

        if experience < 1 and experience > 10:
            raise IncorrectExperienceError

        user = self.user_repository.create(
            name, experience, commit
        )
        return user