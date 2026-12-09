from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Column1(SdkBaseModel):
    label: str
    """Column header as shown"""


class Column1Dict(TypedDict):
    label: str
