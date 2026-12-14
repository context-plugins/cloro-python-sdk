from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..batch_task_failure_result import BatchTaskFailureResult, BatchTaskFailureResultDict
from ..batch_task_success_result import BatchTaskSuccessResult, BatchTaskSuccessResultDict

ResultCloroDevAsyncApi: TypeAlias = Annotated[
    Annotated[BatchTaskSuccessResult, Tag("true")] | Annotated[BatchTaskFailureResult, Tag("false")] | Unknown,
    WireDiscriminator("success"),
]

ResultCloroDevAsyncApiDict: TypeAlias = BatchTaskSuccessResultDict | BatchTaskFailureResultDict
