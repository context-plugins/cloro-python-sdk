from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item import Item, ItemDict


class RelatedWebsitesVariantJlbjib(SdkBaseModel):
    heading: Optional[str] = UNSET
    """Label of the carousel as shown, in the language of the SERP. Present only when Google shows one."""

    items: list[Item]
    """Site cards, in the order shown"""


class RelatedWebsitesVariantJlbjibDict(TypedDict):
    heading: NotRequired[str]
    items: list[ItemDict]
