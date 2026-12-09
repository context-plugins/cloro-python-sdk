from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BrandAd1(SdkBaseModel):
    name: str
    """Advertiser brand name"""

    url: str
    """Advertiser brand URL"""

    favicon: Optional[str] = UNSET
    """Advertiser brand favicon URL"""


class BrandAd1Dict(TypedDict):
    name: str
    url: str
    favicon: NotRequired[str]
