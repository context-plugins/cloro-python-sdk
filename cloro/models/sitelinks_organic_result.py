from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inline_sitelinks import InlineSitelinks, InlineSitelinksDict


class SitelinksOrganicResult(SdkBaseModel):
    """Sitelinks displayed under the main result"""

    inline: Optional[list[InlineSitelinks]] = UNSET
    """Inline sitelinks"""


class SitelinksOrganicResultDict(TypedDict):
    inline: NotRequired[list[InlineSitelinksDict]]
