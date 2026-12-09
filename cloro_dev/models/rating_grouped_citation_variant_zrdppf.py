from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RatingGroupedCitationVariantZrdppf(SdkBaseModel):
    title: Optional[str] = UNSET
    """Source title"""

    url: Optional[str] = UNSET
    """Source URL"""

    supporting_websites: Optional[list[dict[str, Any]]] = UNSET
    """Array of supporting website references"""


class RatingGroupedCitationVariantZrdppfDict(TypedDict):
    title: NotRequired[str]
    url: NotRequired[str]
    supporting_websites: NotRequired[list[dict[str, Any]]]
