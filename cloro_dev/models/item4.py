from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .answer import Answer, AnswerDict


class Item4(SdkBaseModel):
    position: float
    """Position within the block (1-indexed)"""

    title: str
    """Title of the thread as shown"""

    link: str
    """URL of the thread"""

    source: Optional[str] = UNSET
    """Site of the thread as shown (e.g. "Reddit", "Quora", "Facebook")"""

    extensions: Optional[list[str]] = UNSET
    """The line under the source, as shown, in page order. It usually holds the community, the number of comments or
    answers and the date. Google leaves out each item it has no value for, and the page does not label the items, so the
    place of an item in the list does not tell what it is (e.g. ``["30+ answers", "2 years ago"]``, ``["2 months
    ago"]``). The items keep the language and format of the SERP (e.g. "3y" on mobile)."""

    expanded: bool
    """Whether the page shows the thread open"""

    answers: Optional[list[Answer]] = UNSET
    """What Google shows when the thread is opened, in page order: the top answers of the thread, or, when Google has
    none to show, one excerpt of the thread. Google cuts long text with "..."."""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""


class Item4Dict(TypedDict):
    position: float
    title: str
    link: str
    source: NotRequired[str]
    extensions: NotRequired[list[str]]
    expanded: bool
    answers: NotRequired[list[AnswerDict]]
    redirect_link: NotRequired[str]
