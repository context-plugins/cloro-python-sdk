from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code2(str, Enum):
    INSUFFICIENT_CREDITS = "INSUFFICIENT_CREDITS"

    __str__ = str.__str__


Code2OrStr: TypeAlias = Annotated[Code2 | str, open_enum_validator(Code2)]
