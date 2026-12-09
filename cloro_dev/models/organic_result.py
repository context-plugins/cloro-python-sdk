from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrganicResult(SdkBaseModel):
    position: float
    """Position in search results (1-indexed)"""

    title: str
    """Title of the search result"""

    link: str
    """URL of the search result, not Bing's click-tracking URL"""

    displayed_link: str = Field(alias="displayedLink")
    """URL as Bing displays it in the results"""

    snippet: str
    """Text snippet under the result, without the date"""

    date: Optional[str] = UNSET
    """Date that Bing shows before the snippet. Omitted when Bing shows none."""

    page: float
    """Results page of this result. Always 1"""


class OrganicResultDict(TypedDict):
    position: float
    title: str
    link: str
    displayed_link: str
    snippet: str
    date: NotRequired[str]
    page: float
