from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlockPosition1(str, Enum):
    """Where the ad appeared on the SERP. ``top``/``bottom`` are text-ad blocks, ``middle`` covers direct/in-content
    ads, ``rhs`` is the right-hand-side sponsored-products carousel. A hotel card inside a text ad has the
    ``blockPosition`` of that text ad."""

    TOP = "top"
    BOTTOM = "bottom"
    MIDDLE = "middle"
    RHS = "rhs"

    __str__ = str.__str__


BlockPosition1OrStr: TypeAlias = Annotated[BlockPosition1 | str, open_enum_validator(BlockPosition1)]
