from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_batch_task_failure_result2 import ErrorBatchTaskFailureResult2, ErrorBatchTaskFailureResult2Dict


class BatchTaskFailureResult2(SdkBaseModel):
    success: Literal[False] = False
    """Indicates this task failed."""

    index: int
    """The zero-based position of this task in the original request array."""

    error: ErrorBatchTaskFailureResult2


class BatchTaskFailureResult2Dict(TypedDict):
    success: Literal[False]
    index: int
    error: ErrorBatchTaskFailureResult2Dict
