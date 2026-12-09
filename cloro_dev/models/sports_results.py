from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game import Game, GameDict
from .leader import Leader, LeaderDict
from .squad import Squad, SquadDict
from .standing import Standing, StandingDict


class SportsResults(SdkBaseModel):
    """Google's sports block for a league, a team, a player or a tournament, with standings tables, games, a squad or
    stat leaders. The key is omitted from ``result`` when the SERP has no sports block. The block has at least one of
    ``standings``, ``games``, ``squad`` and ``leaders``. A field that is not in a ``required`` list is present only when
    Google shows it."""

    title: Optional[str] = UNSET
    """Heading of the block: the league, the team or the tournament"""

    subtitle: Optional[str] = UNSET
    """Line under the title of a single-competitor block, for example the dates of a tournament or the country of a
    player"""

    season: Optional[str] = UNSET
    """Season shown in the season selector of the block"""

    standings: Optional[list[Standing]] = UNSET
    """Standings tables. Google serves the visible part of a table: the rows near the top, or near the team."""

    games: Optional[list[Game]] = UNSET
    """Games and matches. On mobile, a match page (``chiefs vs bills``) gives only that game and no ``title``, and gives
    the standings of the two teams in ``standings`` when Google shows them."""

    squad: Optional[list[Squad]] = UNSET
    """Squad tab of a team page: one table for each position group. Google serves the selected group only. Each row is a
    player with ``name``, ``number`` (the jersey number as written) and ``description``."""

    leaders: Optional[list[Leader]] = UNSET
    """Stat leaders tab of a league: one table for each stat. Each row has ``rank``, ``name``, ``team`` and
    ``values``."""


class SportsResultsDict(TypedDict):
    title: NotRequired[str]
    subtitle: NotRequired[str]
    season: NotRequired[str]
    standings: NotRequired[list[StandingDict]]
    games: NotRequired[list[GameDict]]
    squad: NotRequired[list[SquadDict]]
    leaders: NotRequired[list[LeaderDict]]
