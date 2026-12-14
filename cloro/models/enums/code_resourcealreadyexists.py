from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeResourcealreadyexists(str, Enum):
    RESOURCE_ALREADY_EXISTS = "RESOURCE_ALREADY_EXISTS"

    __str__ = str.__str__


CodeResourcealreadyexistsOrStr: TypeAlias = Annotated[
    CodeResourcealreadyexists | str, open_enum_validator(CodeResourcealreadyexists)
]
