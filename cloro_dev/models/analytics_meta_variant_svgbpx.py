from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyticsMetaVariantSvgbpx(SdkBaseModel):
    product_event_uuid: Optional[str] = UNSET
    """UUID for product analytics event"""


class AnalyticsMetaVariantSvgbpxDict(TypedDict):
    product_event_uuid: NotRequired[str]
