from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item import Item, ItemDict


class RelatedWebsites(SdkBaseModel):
    """Google's carousel of site cards: "Related websites", "Find results on", a list of pages on other sites under a
    heading of its own ("Job sites", "Place sites"), or the websites of the places next to the EU places unit. The field
    is omitted from ``result`` when the SERP has no such carousel."""

    heading: Optional[str] = UNSET
    """Label of the carousel as shown, in the language of the SERP. Present only when Google shows one."""

    items: list[Item]
    """Site cards, in the order shown"""


class RelatedWebsitesDict(TypedDict):
    heading: NotRequired[str]
    items: list[ItemDict]
