from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Row2(SdkBaseModel):
    rank: Optional[float] = UNSET
    """Position in the table. A tied position ("T3") gives ``3``. Omitted when Google shows no position."""

    name: str
    """Player"""

    team: Optional[str] = UNSET
    """Team of the leader"""

    number: Optional[str] = UNSET
    """Second text under the name of the leader, after the team, as written"""

    values: list[str | None]
    """One entry for each column, in the order of ``columns``, as shown ("9", "-12", "7-2-1"). An empty cell is
    ``null``."""


class Row2Dict(TypedDict):
    rank: NotRequired[float]
    name: str
    team: NotRequired[str]
    number: NotRequired[str]
    values: list[str | None]
