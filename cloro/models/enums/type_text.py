from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeText(str, Enum):
    """Sub-type discriminator. TEXT ads carry ``domain`` + ``description``; SHOPPING ads carry ``price`` + ``store`` (+
    optional ``old_price``). Always present."""

    TEXT = "TEXT"
    SHOPPING = "SHOPPING"

    __str__ = str.__str__


TypeTextOrStr: TypeAlias = Annotated[TypeText | str, open_enum_validator(TypeText)]
