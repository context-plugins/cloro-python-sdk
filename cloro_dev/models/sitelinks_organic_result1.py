from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .expanded import Expanded, ExpandedDict
from .inline import Inline, InlineDict


class SitelinksOrganicResult1(SdkBaseModel):
    inline: Optional[list[Inline]] = UNSET
    """A row of links under the result, or link cards on mobile"""

    expanded: Optional[list[Expanded]] = UNSET
    """Larger links under the result, each with a snippet. Desktop only"""


class SitelinksOrganicResult1Dict(TypedDict):
    inline: NotRequired[list[InlineDict]]
    expanded: NotRequired[list[ExpandedDict]]
