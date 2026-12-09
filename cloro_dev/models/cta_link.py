from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CtaLink(SdkBaseModel):
    label: str
    url: str


class CtaLinkDict(TypedDict):
    label: str
    url: str
