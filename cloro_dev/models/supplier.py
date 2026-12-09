from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Supplier(SdkBaseModel):
    """The site that lists the place. Only in the EU places unit, where Google shows a list of suppliers (Google,
    TheFork, UberEats, ...) instead of the local pack. Places from suppliers other than Google have no ``placeId``."""

    name: Optional[str] = UNSET
    """Supplier name"""

    expanded: Optional[bool] = UNSET
    """``true`` if this supplier is open on the page"""

    domain: Optional[str] = UNSET
    """Supplier's domain"""

    link: Optional[str] = UNSET
    """The supplier's "See more on ..." page"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""


class SupplierDict(TypedDict):
    name: NotRequired[str]
    expanded: NotRequired[bool]
    domain: NotRequired[str]
    link: NotRequired[str]
    redirect_link: NotRequired[str]
