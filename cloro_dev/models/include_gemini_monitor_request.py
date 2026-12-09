from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class IncludeGeminiMonitorRequest(SdkBaseModel):
    markdown: bool = False
    """Include markdown-formatted response in the result"""

    html: bool = False
    """Include HTML-formatted response in the result"""

    raw_response: bool = Field(default=False, alias="rawResponse")
    """Include raw streaming response events"""


class IncludeGeminiMonitorRequestDict(TypedDict):
    markdown: NotRequired[bool]
    html: NotRequired[bool]
    raw_response: NotRequired[bool]
