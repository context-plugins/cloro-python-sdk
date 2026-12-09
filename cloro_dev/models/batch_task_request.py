from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.task_type import TaskTypeOrStr
from .webhook_batch_task_request import WebhookBatchTaskRequest, WebhookBatchTaskRequestDict


class BatchTaskRequest(SdkBaseModel):
    task_type: TaskTypeOrStr = Field(alias="taskType")
    payload: dict[str, Any]
    """The provider's request body, validated against the same schema as its sync endpoint (for example
    ``ChatGPTMonitorRequest``). That makes ``country`` required here too, or ``gl`` on the Google endpoints. For
    ``GOOGLE_PRODUCT``, send only ``productResultToken``."""

    priority: int = 1
    """Task priority level (1-10). Higher numbers are processed first. Defaults to 1."""

    idempotency_key: Optional[str] = Field(default=UNSET, alias="idempotencyKey")
    """Unique string to prevent duplicate task creation. Must be unique across your account."""

    webhook: Optional[WebhookBatchTaskRequest] = UNSET


class BatchTaskRequestDict(TypedDict):
    task_type: TaskTypeOrStr
    payload: dict[str, Any]
    priority: NotRequired[int]
    idempotency_key: NotRequired[str]
    webhook: NotRequired[WebhookBatchTaskRequestDict]
