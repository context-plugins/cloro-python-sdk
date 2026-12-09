from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unions.aioverview_include5 import AioverviewInclude5, AioverviewInclude5Dict


class Include5(SdkBaseModel):
    """Optional flags for including additional response data"""

    html: bool = False
    """Include a URL to the full HTML of the results page that Bing rendered"""

    aioverview: Optional[AioverviewInclude5] = UNSET
    """Include the AI Overview, Bing's AI summary at the top of the results page, as ``result.aioverview``. ``true``,
    ``{}`` and ``{"markdown": false}`` return it without ``markdown``. Send ``{"markdown": true}`` to also get
    ``result.aioverview.markdown``. Paid add-on: +2 credits (`pricing
    </guides/providers#provider-list-and-base-costs>`__)."""


class Include5Dict(TypedDict):
    html: NotRequired[bool]
    aioverview: NotRequired[AioverviewInclude5Dict]
