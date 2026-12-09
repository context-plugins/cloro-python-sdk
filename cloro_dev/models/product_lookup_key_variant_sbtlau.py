from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProductLookupKeyVariantSbtlau(SdkBaseModel):
    data: Optional[str] = UNSET
    """JSON-encoded product lookup data"""


class ProductLookupKeyVariantSbtlauDict(TypedDict):
    data: NotRequired[str]
