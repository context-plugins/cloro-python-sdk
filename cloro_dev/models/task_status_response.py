from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credits import Credits, CreditsDict
from .task import Task, TaskDict
from .webhook_task_status_response import WebhookTaskStatusResponse, WebhookTaskStatusResponseDict


class TaskStatusResponse(SdkBaseModel):
    task: Task
    credits: Credits
    webhook: Optional[WebhookTaskStatusResponse] = UNSET
    response: Optional[dict[str, Any]] = UNSET
    """Present only when the task is ``COMPLETED`` or ``FAILED``. For a ``COMPLETED`` task it is the provider's result;
    for a ``FAILED`` task it is the error, ``{ "error": { "code", "message", "details" } }``, with ``details`` only when
    there is extra context."""


class TaskStatusResponseDict(TypedDict):
    task: TaskDict
    credits: CreditsDict
    webhook: NotRequired[WebhookTaskStatusResponseDict]
    response: NotRequired[dict[str, Any]]
