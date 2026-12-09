from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1MonitorGoogleGotoRequest(SdkBaseModel):
    url: str
    """URL to receive the webhook POST request when the task completes."""


class V1MonitorGoogleGotoRequestDict(TypedDict):
    url: str
