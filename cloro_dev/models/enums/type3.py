from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type3(str, Enum):
    """``RESULT`` for a text ad. ``SHOPPING_CARD`` for a card in a shopping carousel or in a side-rail carousel (for
    example tours or vehicles)"""

    RESULT = "RESULT"
    SHOPPING_CARD = "SHOPPING_CARD"

    __str__ = str.__str__


Type3OrStr: TypeAlias = Annotated[Type3 | str, open_enum_validator(Type3)]
