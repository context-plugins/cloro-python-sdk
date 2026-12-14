from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SitelinksWithUrl(SdkBaseModel):
    url: Optional[str] = UNSET
    """Sitelink URL"""

    title: Optional[str] = UNSET
    """Sitelink title"""

    description: Optional[str] = UNSET
    """Sitelink description"""


class SitelinksWithUrlDict(TypedDict):
    url: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
