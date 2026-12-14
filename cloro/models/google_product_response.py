from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_with_product_results import ResultWithProductResults, ResultWithProductResultsDict


class GoogleProductResponse(SdkBaseModel):
    success: bool
    result: ResultWithProductResults


class GoogleProductResponseDict(TypedDict):
    success: bool
    result: ResultWithProductResultsDict
