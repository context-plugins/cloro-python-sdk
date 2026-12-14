from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_variant_nzsovq import ErrorVariantNzsovq, ErrorVariantNzsovqDict


class RateLimitErrorCloroDevMonitorApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorVariantNzsovq] = UNSET


class RateLimitErrorCloroDevMonitorApiDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorVariantNzsovqDict]
