from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlockPosition(str, Enum):
    """Where the ad block is: above the results (``top``, which includes the shopping carousel), between them
    (``middle``), below them (``bottom``), or in the side rail (``rhs``)"""

    TOP = "top"
    MIDDLE = "middle"
    BOTTOM = "bottom"
    RHS = "rhs"

    __str__ = str.__str__


BlockPositionOrStr: TypeAlias = Annotated[BlockPosition | str, open_enum_validator(BlockPosition)]
