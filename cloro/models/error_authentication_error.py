from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code_missingapikey import CodeMissingapikeyOrStr


class ErrorAuthenticationError(SdkBaseModel):
    code: Optional[CodeMissingapikeyOrStr] = UNSET
    message: Optional[str] = UNSET
    timestamp: Optional[RFC3339DateTime] = UNSET


class ErrorAuthenticationErrorDict(TypedDict):
    code: NotRequired[CodeMissingapikeyOrStr]
    message: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
