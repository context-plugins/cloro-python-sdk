from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .admission_knowledge_graph import AdmissionKnowledgeGraph, AdmissionKnowledgeGraphDict
from .artwork_knowledge_graph import ArtworkKnowledgeGraph, ArtworkKnowledgeGraphDict
from .attribute import Attribute, AttributeDict
from .contact_knowledge_graph import ContactKnowledgeGraph, ContactKnowledgeGraphDict
from .hotel_option_knowledge_graph import HotelOptionKnowledgeGraph, HotelOptionKnowledgeGraphDict
from .listen_on_knowledge_graph import ListenOnKnowledgeGraph, ListenOnKnowledgeGraphDict
from .merchant_video_knowledge_graph import MerchantVideoKnowledgeGraph, MerchantVideoKnowledgeGraphDict
from .notable_alumnus_knowledge_graph import NotableAlumnusKnowledgeGraph, NotableAlumnusKnowledgeGraphDict
from .people_also_search_for_knowledge_graph import (
    PeopleAlsoSearchForKnowledgeGraph,
    PeopleAlsoSearchForKnowledgeGraphDict,
)
from .profile_knowledge_graph import ProfileKnowledgeGraph, ProfileKnowledgeGraphDict
from .rating_knowledge_graph_variant_gtncie import (
    RatingKnowledgeGraphVariantGtncie,
    RatingKnowledgeGraphVariantGtncieDict,
)
from .rating_with_rating import RatingWithRating, RatingWithRatingDict
from .social_post_knowledge_graph import SocialPostKnowledgeGraph, SocialPostKnowledgeGraphDict
from .source_knowledge_graph_result import SourceKnowledgeGraphResult, SourceKnowledgeGraphResultDict
from .stats_card import StatsCard, StatsCardDict
from .streaming_option_knowledge_graph import StreamingOptionKnowledgeGraph, StreamingOptionKnowledgeGraphDict
from .things_to_know import ThingsToKnow, ThingsToKnowDict
from .trending_product_knowledge_graph import TrendingProductKnowledgeGraph, TrendingProductKnowledgeGraphDict
from .weather import Weather, WeatherDict
from .web_rating_knowledge_graph import WebRatingKnowledgeGraph, WebRatingKnowledgeGraphDict


class KnowledgeGraphResult(SdkBaseModel):
    """Google's Knowledge Graph panel for the queried entity. Omitted from ``result`` when no Knowledge Graph panel
    appears on the SERP — treat it as optional rather than expecting null."""

    title: Optional[str] = UNSET
    """Entity name as shown in the panel header"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Entity category label as rendered by Google (e.g. "American rapper", "French museum"). Free-form string, not an
    enum."""

    kgmid: Optional[str] = UNSET
    """Google Knowledge Graph ID for the entity"""

    description: Optional[str] = UNSET
    """Short description of the entity (may be sourced from Wikipedia or Google's own knowledge base)"""

    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    """URL of the entity's image as served by Google"""

    website: Optional[str] = UNSET
    """Official website URL for the entity"""

    menu: Optional[str] = UNSET
    """Menu URL — present for restaurants and food businesses"""

    trailer: Optional[str] = UNSET
    """Trailer URL — present for films and TV shows"""

    source: Optional[SourceKnowledgeGraphResult] = UNSET
    """Attribution source for the entity description (typically Wikipedia)"""

    attributes: Optional[list[Attribute]] = UNSET
    """Factual key-value pairs extracted from the panel (e.g. born, genre, label). Keys are free-form strings as
    rendered by Google."""

    profiles: Optional[list[ProfileKnowledgeGraph]] = UNSET
    """Social media and external profile links for the entity"""

    people_also_search_for: Optional[list[PeopleAlsoSearchForKnowledgeGraph]] = Field(
        default=UNSET, alias="peopleAlsoSearchFor"
    )
    """Related entities that users also search for"""

    things_to_know: Optional[list[ThingsToKnow]] = Field(default=UNSET, alias="thingsToKnow")
    """"Things to know" topic clusters extracted from the panel"""

    ratings: Optional[list[RatingKnowledgeGraphVariantGtncie]] = UNSET
    """Review platform ratings (e.g. Rotten Tomatoes, IMDb) — present for films and TV shows"""

    streaming_options: Optional[list[StreamingOptionKnowledgeGraph]] = Field(default=UNSET, alias="streamingOptions")
    """Streaming platform links for films and TV shows"""

    web_ratings: Optional[list[WebRatingKnowledgeGraph]] = Field(default=UNSET, alias="webRatings")
    """Web ratings from review platforms — present for local businesses (e.g. Google, Tripadvisor, Yelp)"""

    stats_card: Optional[StatsCard] = Field(default=UNSET, alias="statsCard")
    """Statistics card — present for sports teams, organizations, and similar entities"""

    social_posts: Optional[list[SocialPostKnowledgeGraph]] = Field(default=UNSET, alias="socialPosts")
    """Recent social media posts from the entity's official accounts"""

    notable_alumni: Optional[list[NotableAlumnusKnowledgeGraph]] = Field(default=UNSET, alias="notableAlumni")
    """Notable alumni — present for universities and educational institutions"""

    contact: Optional[list[ContactKnowledgeGraph]] = UNSET
    """Contact and ordering links — present for local businesses"""

    weather: Optional[Weather] = UNSET
    """Current weather — present for geographic entities (cities, regions)"""

    rating: Optional[RatingWithRating] = UNSET
    """Aggregate star rating — present for local businesses"""

    admission: Optional[list[AdmissionKnowledgeGraph]] = UNSET
    """Admission options — present for museums, parks, and ticketed venues"""

    artworks: Optional[list[ArtworkKnowledgeGraph]] = UNSET
    """Notable artworks — present for artists and art institutions"""

    has3d_model: Optional[bool] = Field(default=UNSET, alias="has3dModel")
    """True when Google surfaces a 3D model viewer for the entity"""

    hotel_options: Optional[list[HotelOptionKnowledgeGraph]] = Field(default=UNSET, alias="hotelOptions")
    """Hotel booking options — present for hotel entities"""

    trending_products: Optional[list[TrendingProductKnowledgeGraph]] = Field(default=UNSET, alias="trendingProducts")
    """Trending products — present for retail brands"""

    merchant_videos: Optional[list[MerchantVideoKnowledgeGraph]] = Field(default=UNSET, alias="merchantVideos")
    """Merchant or brand video content — present for retail businesses"""

    listen_on: Optional[list[ListenOnKnowledgeGraph]] = Field(default=UNSET, alias="listenOn")
    """Music streaming platform links — present for musicians and musical acts"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""


class KnowledgeGraphResultDict(TypedDict):
    title: NotRequired[str]
    type_: NotRequired[str]
    kgmid: NotRequired[str]
    description: NotRequired[str]
    image_url: NotRequired[str]
    website: NotRequired[str]
    menu: NotRequired[str]
    trailer: NotRequired[str]
    source: NotRequired[SourceKnowledgeGraphResultDict]
    attributes: NotRequired[list[AttributeDict]]
    profiles: NotRequired[list[ProfileKnowledgeGraphDict]]
    people_also_search_for: NotRequired[list[PeopleAlsoSearchForKnowledgeGraphDict]]
    things_to_know: NotRequired[list[ThingsToKnowDict]]
    ratings: NotRequired[list[RatingKnowledgeGraphVariantGtncieDict]]
    streaming_options: NotRequired[list[StreamingOptionKnowledgeGraphDict]]
    web_ratings: NotRequired[list[WebRatingKnowledgeGraphDict]]
    stats_card: NotRequired[StatsCardDict]
    social_posts: NotRequired[list[SocialPostKnowledgeGraphDict]]
    notable_alumni: NotRequired[list[NotableAlumnusKnowledgeGraphDict]]
    contact: NotRequired[list[ContactKnowledgeGraphDict]]
    weather: NotRequired[WeatherDict]
    rating: NotRequired[RatingWithRatingDict]
    admission: NotRequired[list[AdmissionKnowledgeGraphDict]]
    artworks: NotRequired[list[ArtworkKnowledgeGraphDict]]
    has3d_model: NotRequired[bool]
    hotel_options: NotRequired[list[HotelOptionKnowledgeGraphDict]]
    trending_products: NotRequired[list[TrendingProductKnowledgeGraphDict]]
    merchant_videos: NotRequired[list[MerchantVideoKnowledgeGraphDict]]
    listen_on: NotRequired[list[ListenOnKnowledgeGraphDict]]
    redirect_link: NotRequired[str]
