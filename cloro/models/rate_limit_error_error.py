from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_variant_hhwupr import ErrorVariantHhwupr, ErrorVariantHhwuprDict


class RateLimitErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorVariantHhwupr] = UNSET


class RateLimitErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorVariantHhwuprDict]
