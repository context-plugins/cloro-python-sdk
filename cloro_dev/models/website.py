from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_with_required_value import PriceWithRequiredValue, PriceWithRequiredValueDict


class Website(SdkBaseModel):
    operator: Optional[str] = UNSET
    """Operator"""

    price: Optional[PriceWithRequiredValue] = UNSET
    duration: Optional[str] = UNSET
    """Duration of that trip as shown"""

    changes: Optional[str] = UNSET
    """Changes of that trip as shown"""

    link: Optional[str] = UNSET
    """Google's link to the site of the operator"""


class WebsiteDict(TypedDict):
    operator: NotRequired[str]
    price: NotRequired[PriceWithRequiredValueDict]
    duration: NotRequired[str]
    changes: NotRequired[str]
    link: NotRequired[str]
