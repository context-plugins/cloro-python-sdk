from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Background(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    primary: Optional[str] = UNSET
    secondary: Optional[str] = UNSET


class BackgroundDict(TypedDict):
    type_: NotRequired[str]
    primary: NotRequired[str]
    secondary: NotRequired[str]
