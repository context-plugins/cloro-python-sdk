from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CitationPill2(SdkBaseModel):
    label: str
    """Title of the cited source, the same as its ``label`` in ``sources``"""

    citation_pill_id: int = Field(alias="citationPillId")
    """1-based ordinal that all entries from the same chip share"""

    url: str
    """Direct URL of the cited source"""

    domain: str
    """Host extracted from ``url``, for grouping and display"""

    position: int
    """1-based position of this source in the sibling ``sources`` array"""


class CitationPill2Dict(TypedDict):
    label: str
    citation_pill_id: int
    url: str
    domain: str
    position: int
