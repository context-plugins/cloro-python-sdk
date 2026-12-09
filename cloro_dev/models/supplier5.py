from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Supplier5(SdkBaseModel):
    """The comparison site. It has the same fields as the ``supplier`` of a place in the EU places unit of
    ``localResults``."""

    name: str
    """Comparison site name (e.g. "beslist.nl", "Google")"""

    expanded: bool
    """``true`` if this site is open on the page"""

    domain: Optional[str] = UNSET
    """Site's domain as shown"""

    link: Optional[str] = UNSET
    """The site's "Visit site" or "See more" link, after its products. For Google, the Shopping results on Google."""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""


class Supplier5Dict(TypedDict):
    name: str
    expanded: bool
    domain: NotRequired[str]
    link: NotRequired[str]
    redirect_link: NotRequired[str]
