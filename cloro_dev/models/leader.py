from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column import Column, ColumnDict
from .row2 import Row2, Row2Dict


class Leader(SdkBaseModel):
    group: Optional[str] = UNSET
    """Stat of the table"""

    columns: list[Column]
    """Stat columns, in page order. No markup tells which stat a column holds, and the column order changes by sport and
    league, so the columns keep the labels that Google shows."""

    rows: list[Row2]
    """One row for each leader"""


class LeaderDict(TypedDict):
    group: NotRequired[str]
    columns: list[ColumnDict]
    rows: list[Row2Dict]
