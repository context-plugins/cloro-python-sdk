from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Position(SdkBaseModel):
    x: float
    y: float


class PositionDict(TypedDict):
    x: float
    y: float
