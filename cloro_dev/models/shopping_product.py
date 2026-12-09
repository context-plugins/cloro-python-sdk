from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .analytics_meta_variant_svgbpx import AnalyticsMetaVariantSvgbpx, AnalyticsMetaVariantSvgbpxDict
from .attribute import Attribute, AttributeDict
from .cta_link import CtaLink, CtaLinkDict
from .enums.kind import KindOrStr
from .product_details_variant_ohrifp import ProductDetailsVariantOhrifp, ProductDetailsVariantOhrifpDict
from .product_lookup_data_variant_macssy import ProductLookupDataVariantMacssy, ProductLookupDataVariantMacssyDict
from .product_lookup_key_variant_sbtlau import ProductLookupKeyVariantSbtlau, ProductLookupKeyVariantSbtlauDict
from .rating_grouped_citation_variant_zrdppf import (
    RatingGroupedCitationVariantZrdppf,
    RatingGroupedCitationVariantZrdppfDict,
)
from .shopping_offer import ShoppingOffer, ShoppingOfferDict
from .showcase_metadata_variant_hlobdb import ShowcaseMetadataVariantHlobdb, ShowcaseMetadataVariantHlobdbDict


class ShoppingProduct(SdkBaseModel):
    """Individual product information"""

    title: Optional[str] = UNSET
    """Product name"""

    position: Optional[int] = UNSET
    """1-indexed rank across all products in all shopping cards in the response (flat, not reset per card)."""

    url: Optional[str] = UNSET
    """Product page URL"""

    description: Optional[str] = UNSET
    """Product description"""

    subtitle: Optional[str] = UNSET
    """gpt-6 product card with no listing: the line under the card title"""

    attributes: Optional[list[Attribute]] = UNSET
    """gpt-6 product card: the "Label: value" lines of the card, such as "Best for: ..."
    """

    citation_pill_ids: Optional[list[int]] = Field(default=UNSET, alias="citationPillIds")
    """gpt-6 product card: the ``citationPillId`` of each citation chip in the card. The pills are in
    ``result.citationPills``; look them up by ``citationPillId``. Omitted when the card has no citation."""

    kind: Optional[KindOrStr] = UNSET
    entity_category: OptionalNullable[str] = Field(default=UNSET, alias="entityCategory")
    """Inline product: the category that ChatGPT gives to the entity in the card title, such as ``brand``, ``software``,
    ``local_business`` or ``tv_show``. ChatGPT sets the values, and new values can occur. ``null`` when the card title
    has no entity. Not on shopping card products."""

    cta_links: Optional[list[CtaLink]] = Field(default=UNSET, alias="ctaLinks")
    """Inline product: the merchant links on the call-to-action lines of the gpt-6 product card, such as "Acheter chez
    TennisPro". A citation chip, an offer of the product sheet and a link in the card text are not call-to-action links.
    An empty array when the card has no call-to-action line, and on an inline product that is not a gpt-6 card. Not on
    shopping card products."""

    price: Optional[str] = UNSET
    """Current price. On a gpt-6 card with no listing, the price text of the card. A line with no currency, such as a
    rating or an address, is not a price."""

    featured_tag: Optional[str] = UNSET
    """Product category or style tag"""

    rating: Optional[float] = UNSET
    """Product rating (0-5)"""

    num_reviews: Optional[int] = UNSET
    """Number of reviews"""

    image_urls: Optional[list[str]] = UNSET
    """Product image URLs"""

    id: Optional[str] = UNSET
    """Product identifier"""

    variants: Optional[Any] = UNSET
    """Product variants (size, color, etc.)"""

    offers: Optional[list[ShoppingOffer]] = UNSET
    """Shopping offers with pricing details from different merchants"""

    rating_grouped_citation: Optional[RatingGroupedCitationVariantZrdppf] = UNSET
    provider: Optional[str] = UNSET
    """Data provider identifier"""

    providers: Optional[list[str]] = UNSET
    """List of data providers"""

    product_lookup_key: Optional[ProductLookupKeyVariantSbtlau] = UNSET
    product_lookup_data: Optional[ProductLookupDataVariantMacssy] = UNSET
    showcase_metadata: Optional[ShowcaseMetadataVariantHlobdb] = UNSET
    show_price_disclosure: Optional[bool] = UNSET
    """Whether to show price disclosure"""

    analytics_meta: Optional[AnalyticsMetaVariantSvgbpx] = UNSET
    metadata_sources: Optional[list[str]] = UNSET
    """Sources of product metadata"""

    product_event_uuid: Optional[str] = UNSET
    """UUID for product event tracking"""

    generated_product_query: Optional[str] = Field(default=UNSET, alias="generatedProductQuery")
    """Broad shopping query ChatGPT generated for this product (extracted from product_lookup_key.data). Useful for
    understanding the search intent behind the recommendation."""

    product_details: Optional[ProductDetailsVariantOhrifp] = Field(default=UNSET, alias="productDetails")


class ShoppingProductDict(TypedDict):
    title: NotRequired[str]
    position: NotRequired[int]
    url: NotRequired[str]
    description: NotRequired[str]
    subtitle: NotRequired[str]
    attributes: NotRequired[list[AttributeDict]]
    citation_pill_ids: NotRequired[list[int]]
    kind: NotRequired[KindOrStr]
    entity_category: NotRequired[str | None]
    cta_links: NotRequired[list[CtaLinkDict]]
    price: NotRequired[str]
    featured_tag: NotRequired[str]
    rating: NotRequired[float]
    num_reviews: NotRequired[int]
    image_urls: NotRequired[list[str]]
    id: NotRequired[str]
    variants: NotRequired[Any]
    offers: NotRequired[list[ShoppingOfferDict]]
    rating_grouped_citation: NotRequired[RatingGroupedCitationVariantZrdppfDict]
    provider: NotRequired[str]
    providers: NotRequired[list[str]]
    product_lookup_key: NotRequired[ProductLookupKeyVariantSbtlauDict]
    product_lookup_data: NotRequired[ProductLookupDataVariantMacssyDict]
    showcase_metadata: NotRequired[ShowcaseMetadataVariantHlobdbDict]
    show_price_disclosure: NotRequired[bool]
    analytics_meta: NotRequired[AnalyticsMetaVariantSvgbpxDict]
    metadata_sources: NotRequired[list[str]]
    product_event_uuid: NotRequired[str]
    generated_product_query: NotRequired[str]
    product_details: NotRequired[ProductDetailsVariantOhrifpDict]
