from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Current(SdkBaseModel):
    """The top of the card: the conditions now, or the day or hour the query asks for (e.g. "weather tomorrow")"""

    time: Optional[str] = UNSET
    """The time or day, as shown (e.g. "Wednesday 9:00 AM", "Now", "Thu")"""

    condition: Optional[str] = UNSET
    """The sky, as shown (e.g. "Partly sunny")"""

    temperature: Optional[float] = UNSET
    """Temperature, in ``unit``. On ``current`` and each hour"""

    feels_like: Optional[float] = Field(default=UNSET, alias="feelsLike")
    """Felt temperature, in ``unit``. Present when the card shows it"""

    high: Optional[float] = UNSET
    """High of the day, in ``unit``. On each day, and on ``current`` when it shows a day"""

    low: Optional[float] = UNSET
    """Low of the day, in ``unit``. On each day, and on ``current`` when it shows a day"""

    precipitation: Optional[str] = UNSET
    """Chance of precipitation, as shown (e.g. "4%")"""

    humidity: Optional[str] = UNSET
    """Humidity, as shown (e.g. "58%")"""

    wind: Optional[str] = UNSET
    """Wind speed, as shown (e.g. "5 mph")"""


class CurrentDict(TypedDict):
    time: NotRequired[str]
    condition: NotRequired[str]
    temperature: NotRequired[float]
    feels_like: NotRequired[float]
    high: NotRequired[float]
    low: NotRequired[float]
    precipitation: NotRequired[str]
    humidity: NotRequired[str]
    wind: NotRequired[str]
