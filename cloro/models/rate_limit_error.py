from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_variant_hhwupr import ErrorVariantHhwupr, ErrorVariantHhwuprDict


class RateLimitError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorVariantHhwupr] = UNSET


class RateLimitErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorVariantHhwuprDict]
