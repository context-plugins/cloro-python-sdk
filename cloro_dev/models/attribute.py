from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Attribute(SdkBaseModel):
    label: str
    value: str


class AttributeDict(TypedDict):
    label: str
    value: str
