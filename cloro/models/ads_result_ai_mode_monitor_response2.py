from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ads_ads_result_ai_mode_monitor_response2 import (
    AdsAdsResultAiModeMonitorResponse2,
    AdsAdsResultAiModeMonitorResponse2Dict,
)


class AdsResultAiModeMonitorResponse2(SdkBaseModel):
    """Sponsored ad section extracted from the response"""

    title: Optional[str] = UNSET
    """Section title for the ads"""

    ads: Optional[list[AdsAdsResultAiModeMonitorResponse2]] = UNSET
    """Array of sponsored ads"""


class AdsResultAiModeMonitorResponse2Dict(TypedDict):
    title: NotRequired[str]
    ads: NotRequired[list[AdsAdsResultAiModeMonitorResponse2Dict]]
