from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .product_result import ProductResult, ProductResultDict


class Result6(SdkBaseModel):
    product_results: list[ProductResult] = Field(alias="productResults")
    """One entry: the product panel of the card that issued the token. Same shape as Google Search and AI Mode
    ``productResults``. Only ``title`` is always present."""


class Result6Dict(TypedDict):
    product_results: list[ProductResultDict]
