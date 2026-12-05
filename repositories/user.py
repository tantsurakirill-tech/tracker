from models import User


class UserRepository:
    def __init__(self, session):
        self.session = session

    def create(
        self,
        name: str,
        experience: int,
        commit: bool = False,
    ) -> User:

        user = User(
            name=name,
            experience=experience,
        )

        self.session.add(user)

        if commit:
            self.session.commit()

        else:
            self.session.flush()

        return user

    def get_user_by_id(self, id: int) -> User | None:
        return self.session.get(User, id)

    def delete(self, id: int, commit: bool = False) -> bool:
        user = self.get_user_by_id(id)

        if user is None:
            return False

        self.session.delete(user)

        if commit:
            self.session.commit()
        return True

    def user_rename(
        self, id: int, name: str, commit: bool = False
    ) -> bool:
        user = self.get_user_by_id(id)

        if user is None:
            return False

        user.name = name

        if commit:
            self.session.commit()

        return True
