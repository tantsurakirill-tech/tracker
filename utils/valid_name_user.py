from exceptions.user import (
    ShortNameUserError,
    LongNameUserError,
)


def valid_name_user(name: str) -> None:
    name = name.strip()

    if len(name) < 5:
        raise ShortNameUserError

    if len(name) > 50:
        raise LongNameUserError
