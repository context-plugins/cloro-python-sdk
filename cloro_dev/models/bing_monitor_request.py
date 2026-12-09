from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.country_code5 import CountryCode5OrStr
from .include_bing_monitor_request import IncludeBingMonitorRequest, IncludeBingMonitorRequestDict


class BingMonitorRequest(SdkBaseModel):
    query: str
    """The search query. Bing puts the query in the page URL, so the limit is 3,500 characters after URL encoding. A
    letter, digit or space counts as 1, most punctuation as 3, an accented or Cyrillic letter as 6, and a Chinese,
    Japanese or Korean character as 9. A longer query returns a 400 error: "Query is too long (max 3,500 characters,
    fewer for non-Latin scripts)"."""

    country: CountryCode5OrStr
    pages: int = 1
    """Number of results pages to scrape (1-10). Paid add-on: +2 credits per page after the first (`pricing
    </guides/providers#provider-list-and-base-costs>`__)."""

    first: int = 1
    """The result to start at, as in Bing's own ``first`` parameter (1 is the first result). ``position`` counts from
    it. Bing shows no AI summary after its first page."""

    include: Optional[IncludeBingMonitorRequest] = UNSET


class BingMonitorRequestDict(TypedDict):
    query: str
    country: CountryCode5OrStr
    pages: NotRequired[int]
    first: NotRequired[int]
    include: NotRequired[IncludeBingMonitorRequestDict]
