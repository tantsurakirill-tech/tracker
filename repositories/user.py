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
