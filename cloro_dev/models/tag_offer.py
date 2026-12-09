from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagOffer(SdkBaseModel):
    text: Optional[str] = UNSET
    """Tag text"""


class TagOfferDict(TypedDict):
    text: NotRequired[str]
