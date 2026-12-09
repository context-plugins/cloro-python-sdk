from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daily import Daily, DailyDict
from .hourly import Hourly, HourlyDict


class Weather1(SdkBaseModel):
    """Google's weather card, on weather queries (e.g. "weather new york") and in the header of some places. Each field
    is present only when the card shows it, and the field is omitted from ``result`` when the SERP has no weather
    card."""

    location: Optional[str] = UNSET
    """The place the forecast is for, as shown, in the language of the SERP"""

    unit: Optional[str] = UNSET
    """Temperature unit (``°C`` or ``°F``). Absent when the card does not show it, as on most mobile cards"""

    current: Optional[Daily] = UNSET
    hourly: Optional[list[Hourly]] = UNSET
    """The hourly forecast, in order. On desktop, each hour names its day ("Wednesday 9:00 AM") and the list covers the
    days of the forecast. On mobile and in the AI Overview, the list is the next 24 hours, starting now ("Now", "2 AM"),
    and the day changes after midnight without a label."""

    daily: Optional[list[Daily]] = UNSET
    """The daily forecast, in order, starting today. A day shows its weekday ("Thu"), not a date. Over 10 days a weekday
    can appear two times, so read the list by position: the first item is today."""


class Weather1Dict(TypedDict):
    location: NotRequired[str]
    unit: NotRequired[str]
    current: NotRequired[DailyDict]
    hourly: NotRequired[list[HourlyDict]]
    daily: NotRequired[list[DailyDict]]
