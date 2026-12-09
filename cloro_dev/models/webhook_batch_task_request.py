from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WebhookBatchTaskRequest(SdkBaseModel):
    url: str
    """URL to receive the webhook POST request when the task completes."""


class WebhookBatchTaskRequestDict(TypedDict):
    url: str
