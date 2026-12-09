from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Column(SdkBaseModel):
    label: str
    """Column header as shown"""

    name: Optional[str] = UNSET
    """Full name of the column, when Google gives one"""


class ColumnDict(TypedDict):
    label: str
    name: NotRequired[str]
