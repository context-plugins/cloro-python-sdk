from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .expanded import Expanded, ExpandedDict
from .inline import Inline, InlineDict


class Sitelinks(SdkBaseModel):
    """Sitelinks displayed under the main result. Present only when Google shows them."""

    inline: Optional[list[Inline]] = UNSET
    """A row of links under the result, or link cards on mobile"""

    expanded: Optional[list[Expanded]] = UNSET
    """Larger links under the result, each with a snippet. Desktop only"""


class SitelinksDict(TypedDict):
    inline: NotRequired[list[InlineDict]]
    expanded: NotRequired[list[ExpandedDict]]
