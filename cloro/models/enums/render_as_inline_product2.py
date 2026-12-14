from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RenderAsInlineProduct2(str, Enum):
    """How the product is rendered in the response. Absent for a gpt-6 product card."""

    INLINE = "inline"
    HERO = "hero"
    BLOCK = "block"

    __str__ = str.__str__


RenderAsInlineProduct2OrStr: TypeAlias = Annotated[
    RenderAsInlineProduct2 | str, open_enum_validator(RenderAsInlineProduct2)
]
