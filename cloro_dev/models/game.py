from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .team import Team, TeamDict


class Game(SdkBaseModel):
    teams: list[Team]
    """Teams or players, in the order shown"""

    status: Optional[str] = UNSET
    """State of the game as shown ("Final", "Q2 - 06:18", "Completed")"""

    date: Optional[str] = UNSET
    """Day label as shown ("Yesterday")"""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """Start time (ISO 8601), on games of the match list"""

    group: Optional[str] = UNSET
    """Tennis: the draw on a tournament page, or the tournament on a player page"""

    round: Optional[str] = UNSET
    """Tennis: the round ("Round of 32")"""


class GameDict(TypedDict):
    teams: list[TeamDict]
    status: NotRequired[str]
    date: NotRequired[str]
    start_time: NotRequired[str]
    group: NotRequired[str]
    round: NotRequired[str]
