from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type5(str, Enum):
    """Discriminates plain text ads (``RESULT``) from shopping-style sponsored cards (``SHOPPING_CARD``). Shopping cards
    appear in the right-hand-side PLA carousel, the top-of-page PLA carousel, the top-of-page sponsored shopping-card
    carousels (vehicles, products, hotels, …), and the hotel-card carousels inside some text ads."""

    RESULT = "RESULT"
    SHOPPING_CARD = "SHOPPING_CARD"

    __str__ = str.__str__


Type5OrStr: TypeAlias = Annotated[Type5 | str, open_enum_validator(Type5)]
