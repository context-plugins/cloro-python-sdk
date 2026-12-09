from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.country_code3 import CountryCode3OrStr
from .enums.device1 import Device1OrStr
from .include_without_markdown import IncludeWithoutMarkdown, IncludeWithoutMarkdownDict


class GoogleNewsMonitorRequest3(SdkBaseModel):
    query: Optional[str] = UNSET
    """The search query to execute on Google News"""

    country: CountryCode3OrStr
    gl: Optional[str] = UNSET
    """Alternative to ``country``, using Google's own parameter name for the result geography. Same ISO 3166-1 alpha-2
    codes, accepted in either case (``us`` or ``US``), and must be a country the endpoint supports — see ``GET
    /v1/countries``. Provide ``country`` or ``gl``; sending both with different values is a ``400``."""

    hl: Optional[str] = UNSET
    """Interface language, as Google's own ``hl`` parameter (e.g. ``en``, ``de``, ``pt-BR``). Free-form and
    case-insensitive — Google owns the list of codes. Overrides the language cloro derives from the country, so the
    interface language and the result geography can differ."""

    device: Optional[Device1OrStr] = UNSET
    pages: int = 1
    """Number of news results pages to scrape (1-10). Paid add-on: +2 credits per page after the first (`pricing
    </guides/providers#google-search-multi-page-pricing>`__)."""

    include: Optional[IncludeWithoutMarkdown] = UNSET


class GoogleNewsMonitorRequest3Dict(TypedDict):
    query: NotRequired[str]
    country: CountryCode3OrStr
    gl: NotRequired[str]
    hl: NotRequired[str]
    device: NotRequired[Device1OrStr]
    pages: NotRequired[int]
    include: NotRequired[IncludeWithoutMarkdownDict]
