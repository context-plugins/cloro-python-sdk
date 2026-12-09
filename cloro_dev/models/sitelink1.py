from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Sitelink1(SdkBaseModel):
    url: str
    """Sitelink landing page"""

    title: Optional[str] = UNSET
    """Sitelink title"""

    description: Optional[str] = UNSET
    """Text under the sitelink title. Omitted when Bing shows none"""


class Sitelink1Dict(TypedDict):
    url: str
    title: NotRequired[str]
    description: NotRequired[str]
