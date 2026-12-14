from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttributeShoppingProduct2(SdkBaseModel):
    label: str
    value: str


class AttributeShoppingProduct2Dict(TypedDict):
    label: str
    value: str
