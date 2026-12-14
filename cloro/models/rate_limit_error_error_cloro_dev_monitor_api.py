from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_variant_nzsovq import ErrorVariantNzsovq, ErrorVariantNzsovqDict


class RateLimitErrorErrorCloroDevMonitorApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorVariantNzsovq] = UNSET


class RateLimitErrorErrorCloroDevMonitorApiDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorVariantNzsovqDict]
