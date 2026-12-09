from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReadMore(SdkBaseModel):
    """The "Read more" link that Google shows at the end of some snippets. Present only when the snippet has the
    link."""

    link: Optional[str] = UNSET
    """Destination of the link, usually the result's page with a ``#:~:text=`` fragment that points to the quoted
    passage. Empty when the link is not resolved yet: pass ``redirectLink`` to ``POST /v1/monitor/google/goto``."""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect."""


class ReadMoreDict(TypedDict):
    link: NotRequired[str]
    redirect_link: NotRequired[str]
