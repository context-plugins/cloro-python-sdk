from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GpsCoordinatesGoogleMapPlace(SdkBaseModel):
    latitude: Optional[float] = UNSET
    """Latitude coordinate"""

    longitude: Optional[float] = UNSET
    """Longitude coordinate"""


class GpsCoordinatesGoogleMapPlaceDict(TypedDict):
    latitude: NotRequired[float]
    longitude: NotRequired[float]
