from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Set(SdkBaseModel):
    games: str
    """Games in the set, as shown"""

    tiebreak: Optional[str] = UNSET
    """Points of the player in the tiebreak, as a string. Present only after a tiebreak."""


class SetDict(TypedDict):
    games: str
    tiebreak: NotRequired[str]
