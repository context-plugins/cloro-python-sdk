from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Sitelink(SdkBaseModel):
    url: str
    """The page that the link opens"""

    title: Optional[str] = UNSET
    """Link text"""


class SitelinkDict(TypedDict):
    url: str
    title: NotRequired[str]
