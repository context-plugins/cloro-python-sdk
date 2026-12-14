from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ads_result_ai_mode_monitor_response2 import AdsResultAiModeMonitorResponse2, AdsResultAiModeMonitorResponse2Dict
from .citation_pill_with_redirect_link_with_optional_position import (
    CitationPillWithRedirectLinkWithOptionalPosition,
    CitationPillWithRedirectLinkWithOptionalPositionDict,
)
from .google_map_place import GoogleMapPlace, GoogleMapPlaceDict
from .google_place import GooglePlace, GooglePlaceDict
from .inline_product_result_ai_mode_monitor_response2 import (
    InlineProductResultAiModeMonitorResponse2,
    InlineProductResultAiModeMonitorResponse2Dict,
)
from .shopping_card_result_ai_mode_monitor_response2 import (
    ShoppingCardResultAiModeMonitorResponse2,
    ShoppingCardResultAiModeMonitorResponse2Dict,
)
from .source_variant_kiaqso import SourceVariantKiaqso, SourceVariantKiaqsoDict
from .video_with_link import VideoWithLink, VideoWithLinkDict


class ResultAiModeMonitorResponse2(SdkBaseModel):
    """AI Mode response data"""

    text: Optional[str] = UNSET
    """AI Mode's response text"""

    html: Optional[str] = UNSET
    """A URL to the full HTML of the response."""

    sources: Optional[list[SourceVariantKiaqso]] = UNSET
    """Array of sources referenced in the response"""

    citation_pills: Optional[list[CitationPillWithRedirectLinkWithOptionalPosition]] = Field(
        default=UNSET, alias="citationPills"
    )
    """Inline citation pills extracted from the AI Mode answer. Each entry is one (pill, source) pair: when a pill cites
    N sources (Google's ``[Label +N]`` chips), the array contains N entries sharing the same ``citationPillId`` but
    carrying per-source ``label``, ``url``, and ``domain``. Group by ``citationPillId`` to recover the pill-level
    structure. Omitted from ``result`` when the answer carries no pills."""

    markdown: Optional[str] = UNSET
    """AI Mode's response formatted in Markdown (included when include.markdown is true). Converted from Google's live
    page, so element order can shift as Google updates its markup."""

    places: Optional[list[GooglePlace]] = UNSET
    """Inline place cards extracted from the response"""

    shopping_cards: Optional[list[ShoppingCardResultAiModeMonitorResponse2]] = Field(
        default=UNSET, alias="shoppingCards"
    )
    """Shopping product information extracted from the response"""

    ads: Optional[AdsResultAiModeMonitorResponse2] = UNSET
    """Sponsored ad section extracted from the response"""

    inline_products: Optional[list[InlineProductResultAiModeMonitorResponse2]] = Field(
        default=UNSET, alias="inlineProducts"
    )
    """Inline product cards found within the AI response text"""

    videos: Optional[list[VideoWithLink]] = UNSET
    """Inline video cards embedded in the AI response (currently YouTube)"""

    map: Optional[list[GoogleMapPlace]] = UNSET
    """GPS-enriched location data extracted from the response"""


class ResultAiModeMonitorResponse2Dict(TypedDict):
    text: NotRequired[str]
    html: NotRequired[str]
    sources: NotRequired[list[SourceVariantKiaqsoDict]]
    citation_pills: NotRequired[list[CitationPillWithRedirectLinkWithOptionalPositionDict]]
    markdown: NotRequired[str]
    places: NotRequired[list[GooglePlaceDict]]
    shopping_cards: NotRequired[list[ShoppingCardResultAiModeMonitorResponse2Dict]]
    ads: NotRequired[AdsResultAiModeMonitorResponse2Dict]
    inline_products: NotRequired[list[InlineProductResultAiModeMonitorResponse2Dict]]
    videos: NotRequired[list[VideoWithLinkDict]]
    map: NotRequired[list[GoogleMapPlaceDict]]
