from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Answer(SdkBaseModel):
    snippet: str
    """The text of the answer, or the excerpt of the thread, as shown"""

    top_answer: Optional[bool] = Field(default=UNSET, alias="topAnswer")
    """``true`` when Google labels the answer "Top answer". Omitted otherwise"""

    extensions: Optional[list[str]] = UNSET
    """The line under the answer, as shown. Omitted when there is none"""


class AnswerDict(TypedDict):
    snippet: str
    top_answer: NotRequired[bool]
    extensions: NotRequired[list[str]]
