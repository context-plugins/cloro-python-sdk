from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Answer1(SdkBaseModel):
    """The web answer (a passage, a list or a table from a website) that Google shows when the user expands the facet.
    Present only when Google sends it with the page. Most answers are not returned, because Google loads them only when
    the user expands the facet."""

    title: str
    """Title of the source page"""

    link: str
    """URL of the source page"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""

    displayed_link: Optional[str] = Field(default=UNSET, alias="displayedLink")
    """The source's URL as Google shows it"""

    heading: Optional[str] = UNSET
    """A short answer, or the title of a list or table"""

    snippet: Optional[str] = UNSET
    """The passage"""

    list_: Optional[list[str]] = Field(default=UNSET, alias="list")
    """The items, when the answer is a list"""

    table: Optional[list[list[str]]] = UNSET
    """The rows, header row first, when the answer is a table"""

    date: Optional[str] = UNSET
    """The date Google shows for the source, as shown"""


class Answer1Dict(TypedDict):
    title: str
    link: str
    redirect_link: NotRequired[str]
    displayed_link: NotRequired[str]
    heading: NotRequired[str]
    snippet: NotRequired[str]
    list_: NotRequired[list[str]]
    table: NotRequired[list[list[str]]]
    date: NotRequired[str]
