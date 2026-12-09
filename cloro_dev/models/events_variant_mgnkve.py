from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item3 import Item3, Item3Dict


class EventsVariantMgnkve(SdkBaseModel):
    expanded: bool
    """``true`` if the block is open on the page. ``false`` when it is in a closed section that the user opens with a
    tap"""

    items: list[Item3]
    """The events, in page order, including the ones the user sees when scrolling the carousel or under "More". Dates,
    times and prices are text as shown, in the language of the SERP. A card has a ``title`` and a ``kgmid`` and no
    ``tickets``. A tour date has no ``title``. A list row has no ``description``. Fields other than ``position`` are
    present only when Google shows them."""


class EventsVariantMgnkveDict(TypedDict):
    expanded: bool
    items: list[Item3Dict]
