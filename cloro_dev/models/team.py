from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .set import Set, SetDict


class Team(SdkBaseModel):
    name: str
    """Team or player name"""

    score: Optional[str] = UNSET
    """Score as a string, as shown. A tennis player has ``sets`` instead."""

    sets: Optional[list[Set]] = UNSET
    """Tennis: one entry for each set"""

    winner: Optional[bool] = UNSET
    """Always ``true`` when present: the player that Google marks as the winner. Omitted on the other player."""


class TeamDict(TypedDict):
    name: str
    score: NotRequired[str]
    sets: NotRequired[list[SetDict]]
    winner: NotRequired[bool]
