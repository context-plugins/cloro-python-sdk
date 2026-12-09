from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delta_raw_response import DeltaRawResponse, DeltaRawResponseDict
from .message_raw_response import MessageRawResponse, MessageRawResponseDict


class RawResponse(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Event type identifier"""

    token: Optional[str] = UNSET
    """Resume token used to continue the ChatGPT conversation"""

    conversation_id: Optional[str] = UNSET
    """ChatGPT conversation identifier"""

    message: Optional[MessageRawResponse] = UNSET
    delta: Optional[DeltaRawResponse] = UNSET
    reason: Optional[str] = UNSET
    """Why ChatGPT stopped streaming"""


class RawResponseDict(TypedDict):
    type_: NotRequired[str]
    token: NotRequired[str]
    conversation_id: NotRequired[str]
    message: NotRequired[MessageRawResponseDict]
    delta: NotRequired[DeltaRawResponseDict]
    reason: NotRequired[str]
