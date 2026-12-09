from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Row(SdkBaseModel):
    rank: Optional[float] = UNSET
    """Position in the table. A tied position ("T3") gives ``3``. Omitted when Google shows no position."""

    name: str
    """Team, driver or player"""

    team: Optional[str] = UNSET
    """Team shown under the name of a driver"""

    number: Optional[str] = UNSET
    """Car number of a driver, as written ("#12", "n.1")"""

    values: list[str | None]
    """One entry for each column, in the order of ``columns``, as shown ("9", "-12", "7-2-1"). An empty cell is
    ``null``."""

    form: Optional[list[str]] = UNSET
    """Labels of Google for the last results, in page order ("W", "Win")"""


class RowDict(TypedDict):
    rank: NotRequired[float]
    name: str
    team: NotRequired[str]
    number: NotRequired[str]
    values: list[str | None]
    form: NotRequired[list[str]]
