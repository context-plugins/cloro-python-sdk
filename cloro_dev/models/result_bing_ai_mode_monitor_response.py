from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ad import Ad, AdDict
from .citation_pill import CitationPill, CitationPillDict
from .place import Place, PlaceDict
from .source import Source, SourceDict


class ResultBingAiModeMonitorResponse(SdkBaseModel):
    text: str
    """Bing AI Mode's answer as plain text, without citation chips"""

    sources: list[Source]
    """Sources for the answer: first the pages Bing read, then any other page that a citation chip links. Empty when the
    answer has no sources."""

    citation_pills: list[CitationPill] = Field(alias="citationPills")
    """Inline citation chips in the answer. Each entry is one (chip, source) pair: when a chip cites N sources, the
    array has N entries with the same ``citationPillId``. Group by ``citationPillId`` to get the chips. Empty when the
    answer has no chips."""

    places: Optional[list[Place]] = UNSET
    """Businesses that Bing writes from its own place data for a local prompt, in answer order. Omitted when the answer
    has no places."""

    ads: Optional[list[Ad]] = UNSET
    """The sponsored products and text ads that Bing shows above the answer: first the product cards of the carousel,
    then the text ads. Only when ``include.ads`` is ``true``. Omitted when Bing shows no ads for the prompt."""

    markdown: Optional[str] = UNSET
    """The answer formatted in Markdown, with citations as links (included when include.markdown is true)"""

    html: Optional[str] = UNSET
    """A URL to the full HTML of the page that Bing rendered (included when include.html is true)."""


class ResultBingAiModeMonitorResponseDict(TypedDict):
    text: str
    sources: list[SourceDict]
    citation_pills: list[CitationPillDict]
    places: NotRequired[list[PlaceDict]]
    ads: NotRequired[list[AdDict]]
    markdown: NotRequired[str]
    html: NotRequired[str]
