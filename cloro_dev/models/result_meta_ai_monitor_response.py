from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citation_pill3 import CitationPill3, CitationPill3Dict
from .source3 import Source3, Source3Dict


class ResultMetaAiMonitorResponse(SdkBaseModel):
    text: str
    """Meta AI's answer as plain text, without citation chips"""

    sources: list[Source3]
    """The web pages that Meta AI found for the answer, one entry per URL, in Meta's order. Empty when the answer has no
    sources."""

    citation_pills: list[CitationPill3] = Field(alias="citationPills")
    """Inline citation chips in the answer. Each entry is one (chip, source) pair: when a chip cites N sources, the
    array has N entries with the same ``citationPillId``. Group by ``citationPillId`` to get the chips. Empty when the
    answer has no chips."""

    markdown: Optional[str] = UNSET
    """The answer formatted in Markdown, as Meta AI writes it, without citation chips (included when include.markdown is
    true)"""

    html: Optional[str] = UNSET
    """A URL to the page that Meta AI drew for the answer (included when include.html is true)."""


class ResultMetaAiMonitorResponseDict(TypedDict):
    text: str
    sources: list[Source3Dict]
    citation_pills: list[CitationPill3Dict]
    markdown: NotRequired[str]
    html: NotRequired[str]
