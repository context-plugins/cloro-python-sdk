from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item5 import Item5, Item5Dict


class Stores(SdkBaseModel):
    """Google's Stores block, on desktop and mobile: the merchants that Google shows on shopping queries (e.g. "air
    fryer") in EU countries. The field is omitted from ``result`` when no Stores block appears on the SERP, so clients
    should treat it as optional."""

    items: list[Item5]
    """Every merchant of the block, in page order: the ones that the page shows, then the ones behind "Show more", with
    ``expanded: false``. Text fields are as Google shows them, in the language of the SERP."""


class StoresDict(TypedDict):
    items: list[Item5Dict]
