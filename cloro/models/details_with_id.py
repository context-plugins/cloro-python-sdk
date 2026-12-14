from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetailsWithId(SdkBaseModel):
    id: Optional[str] = UNSET


class DetailsWithIdDict(TypedDict):
    id: NotRequired[str]
