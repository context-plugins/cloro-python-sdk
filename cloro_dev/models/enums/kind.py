from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind(str, Enum):
    """Inline product: what the card is. ``product``: a shop product. It has a listing (``id``, ``offers``) or a product
    reference in the ChatGPT answer. ``entity``: a card whose title is a named entity in the ChatGPT answer, such as a
    brand, a company, a software or a TV show. ``row``: any other card, such as "Coffee capsules". Not on shopping card
    products."""

    PRODUCT = "product"
    ENTITY = "entity"
    ROW = "row"

    __str__ = str.__str__


KindOrStr: TypeAlias = Annotated[Kind | str, open_enum_validator(Kind)]
