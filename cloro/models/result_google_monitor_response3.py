from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ads_with_position import AdsWithPosition, AdsWithPositionDict
from .aioverview_result_google_monitor_response3 import (
    AioverviewResultGoogleMonitorResponse3,
    AioverviewResultGoogleMonitorResponse3Dict,
)
from .knowledge_graph_result import KnowledgeGraphResult, KnowledgeGraphResultDict
from .local_result_result import LocalResultResult, LocalResultResultDict
from .organic_result_result import OrganicResultResult, OrganicResultResultDict
from .people_also_ask_result import PeopleAlsoAskResult, PeopleAlsoAskResultDict
from .people_are_saying_result import PeopleAreSayingResult, PeopleAreSayingResultDict
from .product_result2 import ProductResult2, ProductResult2Dict
from .recipe import Recipe, RecipeDict
from .related_search import RelatedSearch, RelatedSearchDict
from .shopping_card_result_google_monitor_response2 import (
    ShoppingCardResultGoogleMonitorResponse2,
    ShoppingCardResultGoogleMonitorResponse2Dict,
)


class ResultGoogleMonitorResponse3(SdkBaseModel):
    """Google search results data"""

    organic_results: Optional[list[OrganicResultResult]] = Field(default=UNSET, alias="organicResults")
    """Organic search results from Google"""

    people_also_ask: Optional[list[PeopleAlsoAskResult]] = Field(default=UNSET, alias="peopleAlsoAsk")
    """People Also Ask questions from Google"""

    people_are_saying: Optional[list[PeopleAreSayingResult]] = Field(default=UNSET, alias="peopleAreSaying")
    """Cards from Google's "What people are saying" / "Trending posts and discussions" SERP module. The field is omitted
    from ``result`` when no such module appears on the SERP, so clients should treat it as optional rather than
    expecting an empty array."""

    recipes: Optional[list[Recipe]] = UNSET
    """Cards from Google's Recipes carousel, on desktop and mobile. Only the cards in the page as first loaded are
    returned. The field is omitted from ``result`` when no Recipes carousel appears on the SERP, so clients should treat
    it as optional rather than expecting an empty array."""

    local_results: Optional[list[LocalResultResult]] = Field(default=UNSET, alias="localResults")
    """Places from Google's local pack (the map-backed "3-pack" of local businesses on local-intent queries, e.g. "best
    pizza in new york city"). The field is omitted from ``result`` when no local pack appears on the SERP, so clients
    should treat it as optional rather than expecting an empty array. Returned on desktop and mobile. Google's separate
    hotels/travel pack is not surfaced."""

    local_results_more_link: Optional[str] = Field(default=UNSET, alias="localResultsMoreLink")
    """Absolute URL of the local pack's "More places" / "More businesses" control — Google's expanded Local Finder for
    the query. Returned only alongside ``localResults`` when the SERP renders the control."""

    related_searches: Optional[list[RelatedSearch]] = Field(default=UNSET, alias="relatedSearches")
    """Related search suggestions"""

    ads: Optional[list[AdsWithPosition]] = UNSET
    """Sponsored ad results from Google search, including text ads (``type: RESULT``) and shopping-style sponsored cards
    (``type: SHOPPING_CARD``) from the right-hand-side and top-of-page carousels."""

    aioverview: Optional[AioverviewResultGoogleMonitorResponse3] = UNSET
    """Google AI Overview data (if requested). Omitted when Google shows no AI Overview for the query."""

    shopping_cards: Optional[list[ShoppingCardResultGoogleMonitorResponse2]] = Field(
        default=UNSET, alias="shoppingCards"
    )
    """Shopping product cards extracted from the SERP's organic shopping grids ("Popular products" / "More products").
    The field is omitted from ``result`` when no shopping section is present, so clients should treat it as optional
    rather than expecting an empty array. Cards carry no product URL: they open a Google-side overlay rather than an
    external page."""

    knowledge_graph: Optional[KnowledgeGraphResult] = Field(default=UNSET, alias="knowledgeGraph")
    """Google's Knowledge Graph panel for the queried entity. Omitted from ``result`` when no Knowledge Graph panel
    appears on the SERP — treat it as optional rather than expecting null."""

    product_results: Optional[list[ProductResult2]] = Field(default=UNSET, alias="productResults")
    """Merchant offers from the right-rail product panel. At most one entry, present only when Google shows the panel;
    no request flag needed. See `product results </api-reference/endpoint/google/product-results>`__."""

    html: Optional[list[str]] = UNSET
    """Raw HTML from Google search page (if requested)"""


class ResultGoogleMonitorResponse3Dict(TypedDict):
    organic_results: NotRequired[list[OrganicResultResultDict]]
    people_also_ask: NotRequired[list[PeopleAlsoAskResultDict]]
    people_are_saying: NotRequired[list[PeopleAreSayingResultDict]]
    recipes: NotRequired[list[RecipeDict]]
    local_results: NotRequired[list[LocalResultResultDict]]
    local_results_more_link: NotRequired[str]
    related_searches: NotRequired[list[RelatedSearchDict]]
    ads: NotRequired[list[AdsWithPositionDict]]
    aioverview: NotRequired[AioverviewResultGoogleMonitorResponse3Dict]
    shopping_cards: NotRequired[list[ShoppingCardResultGoogleMonitorResponse2Dict]]
    knowledge_graph: NotRequired[KnowledgeGraphResultDict]
    product_results: NotRequired[list[ProductResult2Dict]]
    html: NotRequired[list[str]]
