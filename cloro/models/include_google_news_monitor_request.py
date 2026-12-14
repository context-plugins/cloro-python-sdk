from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class IncludeGoogleNewsMonitorRequest(SdkBaseModel):
    """Optional flags for including additional response data"""

    model_config = ConfigDict(extra="forbid")

    html: bool = False
    """Include raw HTML response from Google News"""


class IncludeGoogleNewsMonitorRequestDict(TypedDict):
    html: NotRequired[bool]
