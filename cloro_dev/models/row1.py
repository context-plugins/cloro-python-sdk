from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Row1(SdkBaseModel):
    name: str
    """Player"""

    number: Optional[str] = UNSET
    """Jersey number of the player, as written"""

    description: Optional[str] = UNSET
    """The nationality of the player, or the position on North American rosters. Only squad rows have this field."""

    values: list[str | None]
    """One entry for each column, in the order of ``columns``, as shown ("9", "-12", "7-2-1"). An empty cell is
    ``null``."""


class Row1Dict(TypedDict):
    name: str
    number: NotRequired[str]
    description: NotRequired[str]
    values: list[str | None]
