from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Udm(int, Enum):
    """Google's results tab to search. The only accepted value is ``14``, the Web tab, which lists web links only. Any
    other value returns a ``400``. Omit it for the default results page. With 'url', a ``udm=14`` in the URL does the
    same."""

    VALUE_14 = 14

    __str__ = str.__str__


UdmOrInt: TypeAlias = Annotated[Udm | int, open_enum_validator(Udm)]
