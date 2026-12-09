from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_with_description import ProductWithDescription, ProductWithDescriptionDict


class Entity(SdkBaseModel):
    type_: str = Field(alias="type")
    """Entity type identifier"""

    name: str
    """Entity name"""

    product: Optional[ProductWithDescription] = UNSET


class EntityDict(TypedDict):
    type_: str
    name: str
    product: NotRequired[ProductWithDescriptionDict]
