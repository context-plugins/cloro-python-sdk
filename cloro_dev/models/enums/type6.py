from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type6(str, Enum):
    """Sub-type discriminator. TEXT ads carry ``domain`` + ``description``; SHOPPING ads carry ``price`` + ``store`` (+
    optional ``old_price``). Always present."""

    TEXT = "TEXT"
    SHOPPING = "SHOPPING"

    __str__ = str.__str__


Type6OrStr: TypeAlias = Annotated[Type6 | str, open_enum_validator(Type6)]
