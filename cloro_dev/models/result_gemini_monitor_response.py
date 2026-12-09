from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citation_pill4 import CitationPill4, CitationPill4Dict
from .image import Image, ImageDict
from .place1 import Place1, Place1Dict
from .shopping_card1 import ShoppingCard1, ShoppingCard1Dict
from .source4 import Source4, Source4Dict
from .video import Video, VideoDict


class ResultGeminiMonitorResponse(SdkBaseModel):
    text: Optional[str] = UNSET
    """Gemini's response text"""

    markdown: Optional[str] = UNSET
    """Gemini's response in Markdown format"""

    html: Optional[str] = UNSET
    """A URL to the full HTML of the response. Expires 24 hours after generation."""

    sources: Optional[list[Source4]] = UNSET
    """Sources cited by Gemini"""

    citation_pills: Optional[list[CitationPill4]] = Field(default=UNSET, alias="citationPills")
    """Inline citation pills extracted from the Gemini answer. Each entry is one (pill, source) pair: when a chip cites
    N sources (Gemini's ``+N`` analog or section-summary chips), the array contains N entries sharing the same
    ``citationPillId`` but with per-source ``label``, ``url``, and ``domain``. Group by ``citationPillId`` to recover
    the pill-level structure. ``label`` is always present on the wire; it can be an empty string when the rail has no
    title for a source. Omitted from ``result`` when the answer carries no pills."""

    places: Optional[list[Place1]] = UNSET
    """Place cards returned for lodging and local answers"""

    shopping_cards: Optional[list[ShoppingCard1]] = Field(default=UNSET, alias="shoppingCards")
    """Product cards Gemini shows on shopping answers, in display order. Field names follow AI Mode's ``shoppingCards``.
    Omitted from ``result`` when the answer carries no product cards."""

    videos: Optional[list[Video]] = UNSET
    """Video cards Gemini shows in the answer (currently YouTube), in the order shown"""

    images: Optional[list[Image]] = UNSET
    """Image cards Gemini shows in the answer, in the order shown"""

    raw_response: Optional[list[Any]] = Field(default=UNSET, alias="rawResponse")
    """Raw upstream provider stream captured during the request. Each item is one chunk from the provider's wire
    protocol (SSE event, batchexecute frame, etc.). Format is provider-specific, undocumented, and may change without
    notice — use it for debugging or to access data not yet surfaced in the structured fields above."""


class ResultGeminiMonitorResponseDict(TypedDict):
    text: NotRequired[str]
    markdown: NotRequired[str]
    html: NotRequired[str]
    sources: NotRequired[list[Source4Dict]]
    citation_pills: NotRequired[list[CitationPill4Dict]]
    places: NotRequired[list[Place1Dict]]
    shopping_cards: NotRequired[list[ShoppingCard1Dict]]
    videos: NotRequired[list[VideoDict]]
    images: NotRequired[list[ImageDict]]
    raw_response: NotRequired[list[Any]]
