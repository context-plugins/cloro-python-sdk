from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .average_price_area import AveragePriceArea, AveragePriceAreaDict
from .hotel import Hotel, HotelDict


class Area(SdkBaseModel):
    name: str
    """Area"""

    average_price: Optional[AveragePriceArea] = Field(default=UNSET, alias="averagePrice")
    description: Optional[str] = UNSET
    """Line beside the average price ("Neighborhood", "Park and garden")"""

    expanded: bool
    """``true`` if the area is open on the page"""

    hotels: list[Hotel]
    """The hotels of the area, with the same fields as the hotels of the block"""


class AreaDict(TypedDict):
    name: str
    average_price: NotRequired[AveragePriceAreaDict]
    description: NotRequired[str]
    expanded: bool
    hotels: list[HotelDict]
