from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .ad1 import Ad1, Ad1Dict
from .citation_pill1 import CitationPill1, CitationPill1Dict
from .entity import Entity, EntityDict
from .inline_product import InlineProduct, InlineProductDict
from .map import Map, MapDict
from .maps_sidebar import MapsSidebar, MapsSidebarDict
from .raw_response import RawResponse, RawResponseDict
from .shopping_card import ShoppingCard, ShoppingCardDict
from .source1 import Source1, Source1Dict


class ChatGptResult(SdkBaseModel):
    """ChatGPT's response to one prompt"""

    text: Optional[str] = UNSET
    """ChatGPT's response text"""

    sources: Optional[list[Source1]] = UNSET
    """Array of sources referenced in the response. Returns empty array when no sources are available."""

    html: Optional[str] = UNSET
    """A URL to the full HTML of the response (included when include.html is true)"""

    markdown: Optional[str] = UNSET
    """ChatGPT's response formatted in Markdown (included when include.markdown is true)"""

    raw_response: Optional[list[RawResponse]] = Field(default=UNSET, alias="rawResponse")
    """Array of streaming events returned by ChatGPT (included when include.rawResponse is true). With
    ``include.shopping`` on as well, it includes the ``product_update`` events fetched for each inline product and
    shopping-card product."""

    search_queries: Optional[list[str]] = Field(default=UNSET, alias="searchQueries")
    """Array of query fan-out ChatGPT used to generate the response (included when include.searchQueries is true)"""

    map_search_queries: Optional[list[str]] = Field(default=UNSET, alias="mapSearchQueries")
    """Queries ChatGPT sent to its maps tool to build the ``map`` entries, deduplicated in first-seen order (included
    when include.searchQueries is true). Distinct from ``searchQueries``, the web-search fan-out. Empty on responses
    served through OpenAI's mobile-web format; see ``legacy``."""

    model: OptionalNullable[str] = UNSET
    """The ChatGPT model used to generate the response. ``null`` on responses served through OpenAI's mobile-web
    format."""

    shopping_cards: Optional[list[ShoppingCard]] = Field(default=UNSET, alias="shoppingCards")
    """Array of shopping/product cards extracted from the response. The field is omitted entirely from ``result`` when
    ``include.shopping`` is ``false`` or unset — clients should treat it as optional rather than expecting an empty
    array."""

    inline_products: Optional[list[InlineProduct]] = Field(default=UNSET, alias="inlineProducts")
    """Array of inline products with pricing and offers. The field is omitted entirely from ``result`` when
    ``include.shopping`` is ``false`` or unset — clients should treat it as optional rather than expecting an empty
    array."""

    entities: Optional[list[Entity]] = UNSET
    """Array of entities extracted from the response (when available)"""

    map: Optional[list[Map]] = UNSET
    """Array of business/place map entries extracted from the response (when available). Items come from ChatGPT's
    enriched providers (Yelp, Google Business) and use camelCase field names. The full field set is documented at
    /api-reference/endpoint/chatgpt/map; only the most commonly populated fields are listed here."""

    maps_sidebars: Optional[list[MapsSidebar]] = Field(default=UNSET, alias="mapsSidebars")
    """One place profile per map entry: the text ChatGPT shows when a place card is opened. Included when both
    ``include.maps`` and ``legacy`` are true. A profile that could not be fetched is left out, so the array can be
    shorter than ``map``."""

    citation_pills: Optional[list[CitationPill1]] = Field(default=UNSET, alias="citationPills")
    """Array of inline citation pills extracted from the response. These are citations that appear inline within the
    text. Each entry is one (pill, source) pair; group by ``citationPillId`` to recover pill-level structure. An empty
    array when the answer has no pills."""

    ads: Optional[list[Ad1]] = UNSET
    """Array of ads served in the ChatGPT response (included when include.ads is true). OpenAI serves candidate ads but
    the interface renders at most one; use ``rendered`` to identify which were actually shown."""

    follow_up_form: Optional[Any] = Field(default=UNSET, alias="followUpForm")


class ChatGptResultDict(TypedDict):
    text: NotRequired[str]
    sources: NotRequired[list[Source1Dict]]
    html: NotRequired[str]
    markdown: NotRequired[str]
    raw_response: NotRequired[list[RawResponseDict]]
    search_queries: NotRequired[list[str]]
    map_search_queries: NotRequired[list[str]]
    model: NotRequired[str | None]
    shopping_cards: NotRequired[list[ShoppingCardDict]]
    inline_products: NotRequired[list[InlineProductDict]]
    entities: NotRequired[list[EntityDict]]
    map: NotRequired[list[MapDict]]
    maps_sidebars: NotRequired[list[MapsSidebarDict]]
    citation_pills: NotRequired[list[CitationPill1Dict]]
    ads: NotRequired[list[Ad1Dict]]
    follow_up_form: NotRequired[Any]
