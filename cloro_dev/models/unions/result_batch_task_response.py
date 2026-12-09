from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..batch_task_failure_result import BatchTaskFailureResult, BatchTaskFailureResultDict
from ..batch_task_success_result import BatchTaskSuccessResult, BatchTaskSuccessResultDict

ResultBatchTaskResponse: TypeAlias = Annotated[
    BatchTaskSuccessResult | BatchTaskFailureResult | Unknown, Field(union_mode="left_to_right")
]

ResultBatchTaskResponseDict: TypeAlias = BatchTaskSuccessResultDict | BatchTaskFailureResultDict
