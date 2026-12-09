from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column import Column, ColumnDict
from .row import Row, RowDict


class Standing(SdkBaseModel):
    group: Optional[str] = UNSET
    """Heading of the table: a division, a group or a conference when the block has several tables, or the selected tab
    when the block shows one table for each tab (a conference, drivers or constructors, singles)"""

    columns: list[Column]
    """Stat columns, in page order. No markup tells which stat a column holds, and the column order changes by sport and
    league, so the columns keep the labels that Google shows."""

    rows: list[Row]
    """One row for each team, driver or player"""


class StandingDict(TypedDict):
    group: NotRequired[str]
    columns: list[ColumnDict]
    rows: list[RowDict]
