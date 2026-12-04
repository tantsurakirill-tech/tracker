from exceptions.task import (
    ShortTaskNameError,
    LongTaskNameError,
)


def validate_name(name: str) -> str:
    name = name.strip()

    if len(name) < 3:
        raise ShortTaskNameError
    if len(name) > 100:
        raise LongTaskNameError

    return name