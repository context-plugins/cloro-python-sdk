from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CitationPill3(SdkBaseModel):
    position: Optional[int] = UNSET
    """1-based position of this source in the sibling ``result.sources`` array. Omitted when the page is not in
    ``result.sources``."""

    label: str
    """Title of the cited source. Can be an empty string."""

    url: str
    """Direct URL of the cited source."""

    domain: str
    """Host extracted from ``url``, for grouping and display."""

    citation_pill_id: int = Field(alias="citationPillId")
    """1-based ordinal that all entries from the same chip share, in the order the answer cites them."""


class CitationPill3Dict(TypedDict):
    position: NotRequired[int]
    label: str
    url: str
    domain: str
    citation_pill_id: int
