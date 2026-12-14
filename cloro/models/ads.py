from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ads_with_url import AdsWithUrl, AdsWithUrlDict


class Ads(SdkBaseModel):
    """Sponsored ad section extracted from the response"""

    title: Optional[str] = UNSET
    """Section title for the ads"""

    ads: Optional[list[AdsWithUrl]] = UNSET
    """Array of sponsored ads"""


class AdsDict(TypedDict):
    title: NotRequired[str]
    ads: NotRequired[list[AdsWithUrlDict]]
