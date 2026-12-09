from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Item(SdkBaseModel):
    position: float
    """Position within the carousel (1-indexed)"""

    source: str
    """Site name as shown. In the EU places unit, the website label of the place."""

    title: Optional[str] = UNSET
    """Page title on "Find results on", job sites and place sites cards. The place name in the EU places unit. Present
    only when Google shows one."""

    link: str
    """URL of the page. Empty when cloro did not resolve the link"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""

    hours: Optional[str] = UNSET
    """Opening-hours text as shown on the card. Only on cards of the EU places unit."""

    price: Optional[str] = UNSET
    """Price band as shown on the card. Only on cards of the EU places unit."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Business category as shown on the card. Only on cards of the EU places unit."""

    address: Optional[str] = UNSET
    """Address as shown on the card. Only on cards of the EU places unit."""

    phone: Optional[str] = UNSET
    """Phone number as shown on the card. Only on cards of the EU places unit."""


class ItemDict(TypedDict):
    position: float
    source: str
    title: NotRequired[str]
    link: str
    redirect_link: NotRequired[str]
    hours: NotRequired[str]
    price: NotRequired[str]
    type_: NotRequired[str]
    address: NotRequired[str]
    phone: NotRequired[str]
