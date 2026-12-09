from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citation_pill2 import CitationPill2, CitationPill2Dict
from .source2 import Source2, Source2Dict


class AioverviewVariantBchiij(SdkBaseModel):
    text: str
    """AI Overview text, without the citation chips"""

    sources: list[Source2]
    """The references of the AI summary in Bing's order, then any other page that a citation chip links"""

    citation_pills: Optional[list[CitationPill2]] = Field(default=UNSET, alias="citationPills")
    """Inline citation chips in the AI summary. Each entry is one (chip, source) pair: when a chip cites N sources, the
    array has N entries with the same ``citationPillId``. Group by ``citationPillId`` to get the chips. Omitted when the
    summary has no chips."""

    markdown: Optional[str] = UNSET
    """The AI Overview formatted as Markdown, with each chip replaced by links to its sources. Only when
    ``include.aioverview.markdown`` is ``true``"""


class AioverviewVariantBchiijDict(TypedDict):
    text: str
    sources: list[Source2Dict]
    citation_pills: NotRequired[list[CitationPill2Dict]]
    markdown: NotRequired[str]
