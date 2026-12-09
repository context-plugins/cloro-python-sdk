from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column1 import Column1, Column1Dict
from .row1 import Row1, Row1Dict


class Squad(SdkBaseModel):
    group: Optional[str] = UNSET
    """Position group of the table"""

    columns: list[Column1]
    """Stat columns, in page order. No markup tells which stat a column holds, and the column order changes by sport and
    league, so the columns keep the labels that Google shows."""

    rows: list[Row1]
    """One row for each player"""


class SquadDict(TypedDict):
    group: NotRequired[str]
    columns: list[Column1Dict]
    rows: list[Row1Dict]
