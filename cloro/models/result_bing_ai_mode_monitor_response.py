from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citation_pill_result_bing_ai_mode_monitor_response import (
    CitationPillResultBingAiModeMonitorResponse,
    CitationPillResultBingAiModeMonitorResponseDict,
)
from .source_result_bing_ai_mode_monitor_response import (
    SourceResultBingAiModeMonitorResponse,
    SourceResultBingAiModeMonitorResponseDict,
)


class ResultBingAiModeMonitorResponse(SdkBaseModel):
    """Bing AI Mode response data"""

    text: str
    """Bing AI Mode's answer as plain text, without citation chips"""

    sources: list[SourceResultBingAiModeMonitorResponse]
    """Sources for the answer: first the pages Bing read, then any other page that a citation chip links. Empty when the
    answer has no sources."""

    citation_pills: list[CitationPillResultBingAiModeMonitorResponse] = Field(alias="citationPills")
    """Inline citation chips in the answer. Each entry is one (chip, source) pair: when a chip cites N sources, the
    array has N entries with the same ``citationPillId``. Group by ``citationPillId`` to get the chips. Empty when the
    answer has no chips."""

    markdown: Optional[str] = UNSET
    """The answer formatted in Markdown, with citations as links (included when include.markdown is true)"""

    html: Optional[str] = UNSET
    """A URL to the full HTML of the page that Bing rendered (included when include.html is true)."""


class ResultBingAiModeMonitorResponseDict(TypedDict):
    text: str
    sources: list[SourceResultBingAiModeMonitorResponseDict]
    citation_pills: list[CitationPillResultBingAiModeMonitorResponseDict]
    markdown: NotRequired[str]
    html: NotRequired[str]
