from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .placement import Placement, PlacementDict
from .position import Position, PositionDict


class ShowcaseSlot(SdkBaseModel):
    """Single visual slot inside a product showcase"""

    fit: Optional[str] = UNSET
    position: Optional[Position] = UNSET
    zoom: Optional[float] = UNSET
    placement: Optional[Placement] = UNSET
    image_blend_mode: Optional[str] = Field(default=UNSET, alias="imageBlendMode")


class ShowcaseSlotDict(TypedDict):
    fit: NotRequired[str]
    position: NotRequired[PositionDict]
    zoom: NotRequired[float]
    placement: NotRequired[PlacementDict]
    image_blend_mode: NotRequired[str]
