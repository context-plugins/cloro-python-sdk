from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item6 import Item6, Item6Dict


class TopSights(SdkBaseModel):
    """Google's "Top sights" block, on desktop and mobile: the sights to visit that Google shows on travel queries about
    a city or a place (e.g. "things to do in rome", "cliffs of moher"), also shown as "Things to do" or "Things to do
    nearby". The field is omitted from ``result`` when no such block appears on the SERP, so clients should treat it as
    optional."""

    title: Optional[str] = UNSET
    """Heading of the block as shown (e.g. "Top sights in Rome", "Things to do nearby"). Present only when the block
    shows a heading."""

    items: list[Item6]
    """The sights, in page order, including the ones behind the carousel's arrow. These sights are not in
    ``localResults``. Values are text as Google shows them, in the language of the SERP."""

    more_link: Optional[str] = Field(default=UNSET, alias="moreLink")
    """The "More things to do" link: Google's search for more things to do (absolute URL). Present only when the block
    shows the link."""


class TopSightsDict(TypedDict):
    title: NotRequired[str]
    items: list[Item6Dict]
    more_link: NotRequired[str]
