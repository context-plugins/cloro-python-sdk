from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item5 import Item5, Item5Dict


class StoresVariantTfprou(SdkBaseModel):
    items: list[Item5]
    """Every merchant of the block, in page order: the ones that the page shows, then the ones behind "Show more", with
    ``expanded: false``. Text fields are as Google shows them, in the language of the SERP."""


class StoresVariantTfprouDict(TypedDict):
    items: list[Item5Dict]
