from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ad3 import Ad3, Ad3Dict
from .aioverview1 import Aioverview1, Aioverview1Dict
from .comparison_shopping_sites_variant_xblicb import (
    ComparisonShoppingSitesVariantXblicb,
    ComparisonShoppingSitesVariantXblicbDict,
)
from .discussions_and_forums_variant_jssvup import (
    DiscussionsAndForumsVariantJssvup,
    DiscussionsAndForumsVariantJssvupDict,
)
from .events_variant_mgnkve import EventsVariantMgnkve, EventsVariantMgnkveDict
from .finance_quote_variant_nugppl import FinanceQuoteVariantNugppl, FinanceQuoteVariantNugpplDict
from .flight import Flight, FlightDict
from .hotel_result import HotelResult, HotelResultDict
from .inline_images_variant_damros import InlineImagesVariantDamros, InlineImagesVariantDamrosDict
from .knowledge_graph_variant_zgpizo import KnowledgeGraphVariantZgpizo, KnowledgeGraphVariantZgpizoDict
from .latest_posts_variant_yhkgts import LatestPostsVariantYhkgts, LatestPostsVariantYhkgtsDict
from .local_result import LocalResult, LocalResultDict
from .organic_result1 import OrganicResult1, OrganicResult1Dict
from .people_also_ask import PeopleAlsoAsk, PeopleAlsoAskDict
from .people_are_saying import PeopleAreSaying, PeopleAreSayingDict
from .product_result import ProductResult, ProductResultDict
from .recipe import Recipe, RecipeDict
from .related_search import RelatedSearch, RelatedSearchDict
from .related_websites_variant_jlbjib import RelatedWebsitesVariantJlbjib, RelatedWebsitesVariantJlbjibDict
from .shopping_card2 import ShoppingCard2, ShoppingCard2Dict
from .short_videos_variant_thynjr import ShortVideosVariantThynjr, ShortVideosVariantThynjrDict
from .sports_results_variant_jeeixr import SportsResultsVariantJeeixr, SportsResultsVariantJeeixrDict
from .stores_variant_tfprou import StoresVariantTfprou, StoresVariantTfprouDict
from .things_to_know1 import ThingsToKnow1, ThingsToKnow1Dict
from .top_sights_variant_twoirq import TopSightsVariantTwoirq, TopSightsVariantTwoirqDict
from .top_story import TopStory, TopStoryDict
from .transit_results_variant_hfodjm import TransitResultsVariantHfodjm, TransitResultsVariantHfodjmDict
from .videos_variant_adkpxy import VideosVariantAdkpxy, VideosVariantAdkpxyDict
from .weather_with_location import WeatherWithLocation, WeatherWithLocationDict


class ResultGoogleMonitorResponse(SdkBaseModel):
    organic_results: Optional[list[OrganicResult1]] = Field(default=UNSET, alias="organicResults")
    """Organic search results from Google"""

    people_also_ask: Optional[list[PeopleAlsoAsk]] = Field(default=UNSET, alias="peopleAlsoAsk")
    """People Also Ask questions from Google"""

    people_are_saying: Optional[list[PeopleAreSaying]] = Field(default=UNSET, alias="peopleAreSaying")
    """Cards from Google's "What people are saying" / "Trending posts and discussions" SERP module. The field is omitted
    from ``result`` when no such module appears on the SERP, so clients should treat it as optional rather than
    expecting an empty array."""

    top_stories: Optional[list[TopStory]] = Field(default=UNSET, alias="topStories")
    """The news articles of Google's "Top stories" block, on desktop and mobile, in page order. Google names the block
    for the language and the query ("Top stories", "News", "Schlagzeilen"). On mobile, the cards of the story rows that
    open with a tap are not returned. The field is omitted from ``result`` when the block does not appear on the SERP,
    so clients should treat it as optional rather than expecting an empty array."""

    recipes: Optional[list[Recipe]] = UNSET
    """Cards from Google's Recipes carousel, on desktop and mobile. Only the cards in the page as first loaded are
    returned. The field is omitted from ``result`` when no Recipes carousel appears on the SERP, so clients should treat
    it as optional rather than expecting an empty array."""

    local_results: Optional[list[LocalResult]] = Field(default=UNSET, alias="localResults")
    """Places from Google's local pack (the map-backed "3-pack" of local businesses on local-intent queries, e.g. "best
    pizza in new york city"). The field is omitted from ``result`` when no local pack appears on the SERP, so clients
    should treat it as optional rather than expecting an empty array. Returned on desktop and mobile. Google's separate
    hotels/travel pack is not surfaced."""

    local_results_more_link: Optional[str] = Field(default=UNSET, alias="localResultsMoreLink")
    """Absolute URL of the local pack's "More places" / "More businesses" control — Google's expanded Local Finder for
    the query. Returned only alongside ``localResults`` when the SERP renders the control."""

    related_searches: Optional[list[RelatedSearch]] = Field(default=UNSET, alias="relatedSearches")
    """Related search suggestions"""

    ads: Optional[list[Ad3]] = UNSET
    """Sponsored ad results from Google search, including text ads (``type: RESULT``) and shopping-style sponsored cards
    (``type: SHOPPING_CARD``) from the right-hand-side and top-of-page carousels and from hotel cards inside text
    ads."""

    aioverview: Optional[Aioverview1] = UNSET
    """Google AI Overview data (if requested). Omitted when Google shows no AI Overview for the query."""

    shopping_cards: Optional[list[ShoppingCard2]] = Field(default=UNSET, alias="shoppingCards")
    """Shopping product cards extracted from the SERP's organic shopping grids ("Popular products" / "More products").
    The field is omitted from ``result`` when no shopping section is present, so clients should treat it as optional
    rather than expecting an empty array. Cards carry no product URL: they open a Google-side overlay rather than an
    external page."""

    knowledge_graph: Optional[KnowledgeGraphVariantZgpizo] = Field(default=UNSET, alias="knowledgeGraph")
    product_results: Optional[list[ProductResult]] = Field(default=UNSET, alias="productResults")
    """Merchant offers from the right-rail product panel. At most one entry, present only when Google shows the panel;
    no request flag needed. See `product results </api-reference/endpoint/google/product-results>`__."""

    sports_results: Optional[SportsResultsVariantJeeixr] = Field(default=UNSET, alias="sportsResults")
    related_websites: Optional[RelatedWebsitesVariantJlbjib] = Field(default=UNSET, alias="relatedWebsites")
    inline_images: Optional[InlineImagesVariantDamros] = Field(default=UNSET, alias="inlineImages")
    videos: Optional[VideosVariantAdkpxy] = UNSET
    short_videos: Optional[ShortVideosVariantThynjr] = Field(default=UNSET, alias="shortVideos")
    weather: Optional[WeatherWithLocation] = UNSET
    latest_posts: Optional[LatestPostsVariantYhkgts] = Field(default=UNSET, alias="latestPosts")
    finance_quote: Optional[FinanceQuoteVariantNugppl] = Field(default=UNSET, alias="financeQuote")
    events: Optional[EventsVariantMgnkve] = UNSET
    discussions_and_forums: Optional[DiscussionsAndForumsVariantJssvup] = Field(
        default=UNSET, alias="discussionsAndForums"
    )
    things_to_know: Optional[list[ThingsToKnow1]] = Field(default=UNSET, alias="thingsToKnow")
    """Google's "Things to know" blocks, in page order, on desktop and mobile. Each block lists facets of the query's
    topic, each a label with a question under it. The field is omitted from ``result`` when no such block appears on the
    SERP, so clients should treat it as optional rather than expecting an empty array."""

    transit_results: Optional[TransitResultsVariantHfodjm] = Field(default=UNSET, alias="transitResults")
    flights: Optional[list[Flight]] = UNSET
    """Google's flights blocks, one item for each block, in page order: the Google Flights widget and the airline
    options, airline websites, route and origins blocks. The key is omitted from ``result`` when the SERP has no flights
    block."""

    hotel_results: Optional[list[HotelResult]] = Field(default=UNSET, alias="hotelResults")
    """Google's hotel blocks, in page order: the hotel pack, More hotels carousels, Hotels in popular areas, and the EU
    hotel unit and hotel websites (hotels in a sponsored carousel come in ``ads``). The key is omitted from ``result``
    when the SERP has no hotel block."""

    stores: Optional[StoresVariantTfprou] = UNSET
    comparison_shopping_sites: Optional[ComparisonShoppingSitesVariantXblicb] = Field(
        default=UNSET, alias="comparisonShoppingSites"
    )
    top_sights: Optional[TopSightsVariantTwoirq] = Field(default=UNSET, alias="topSights")
    html: Optional[list[str]] = UNSET
    """Raw HTML from Google search page (if requested)"""


class ResultGoogleMonitorResponseDict(TypedDict):
    organic_results: NotRequired[list[OrganicResult1Dict]]
    people_also_ask: NotRequired[list[PeopleAlsoAskDict]]
    people_are_saying: NotRequired[list[PeopleAreSayingDict]]
    top_stories: NotRequired[list[TopStoryDict]]
    recipes: NotRequired[list[RecipeDict]]
    local_results: NotRequired[list[LocalResultDict]]
    local_results_more_link: NotRequired[str]
    related_searches: NotRequired[list[RelatedSearchDict]]
    ads: NotRequired[list[Ad3Dict]]
    aioverview: NotRequired[Aioverview1Dict]
    shopping_cards: NotRequired[list[ShoppingCard2Dict]]
    knowledge_graph: NotRequired[KnowledgeGraphVariantZgpizoDict]
    product_results: NotRequired[list[ProductResultDict]]
    sports_results: NotRequired[SportsResultsVariantJeeixrDict]
    related_websites: NotRequired[RelatedWebsitesVariantJlbjibDict]
    inline_images: NotRequired[InlineImagesVariantDamrosDict]
    videos: NotRequired[VideosVariantAdkpxyDict]
    short_videos: NotRequired[ShortVideosVariantThynjrDict]
    weather: NotRequired[WeatherWithLocationDict]
    latest_posts: NotRequired[LatestPostsVariantYhkgtsDict]
    finance_quote: NotRequired[FinanceQuoteVariantNugpplDict]
    events: NotRequired[EventsVariantMgnkveDict]
    discussions_and_forums: NotRequired[DiscussionsAndForumsVariantJssvupDict]
    things_to_know: NotRequired[list[ThingsToKnow1Dict]]
    transit_results: NotRequired[TransitResultsVariantHfodjmDict]
    flights: NotRequired[list[FlightDict]]
    hotel_results: NotRequired[list[HotelResultDict]]
    stores: NotRequired[StoresVariantTfprouDict]
    comparison_shopping_sites: NotRequired[ComparisonShoppingSitesVariantXblicbDict]
    top_sights: NotRequired[TopSightsVariantTwoirqDict]
    html: NotRequired[list[str]]
