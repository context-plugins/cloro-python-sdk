from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """``SHOPPING_CARD`` for a card of the sponsored product carousel, ``RESULT`` for a text ad"""

    SHOPPING_CARD = "SHOPPING_CARD"
    RESULT = "RESULT"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
