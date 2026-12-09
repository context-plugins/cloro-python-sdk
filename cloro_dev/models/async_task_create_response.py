from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .credits import Credits, CreditsDict
from .task import Task, TaskDict


class AsyncTaskCreateResponse(SdkBaseModel):
    success: bool
    task: Task
    credits: Credits


class AsyncTaskCreateResponseDict(TypedDict):
    success: bool
    task: TaskDict
    credits: CreditsDict
