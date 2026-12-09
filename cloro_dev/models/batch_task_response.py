from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .summary_batch_task_response import SummaryBatchTaskResponse, SummaryBatchTaskResponseDict
from .unions.result_batch_task_response import ResultBatchTaskResponse, ResultBatchTaskResponseDict


class BatchTaskResponse(SdkBaseModel):
    success: bool
    """Always true for a successfully processed batch (individual tasks may still fail)."""

    summary: SummaryBatchTaskResponse
    results: list[ResultBatchTaskResponse]
    """Per-task results preserving the original input order by index."""


class BatchTaskResponseDict(TypedDict):
    success: bool
    summary: SummaryBatchTaskResponseDict
    results: list[ResultBatchTaskResponseDict]
