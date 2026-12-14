from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskTypeBatchTaskRequest3(str, Enum):
    """The AI provider to use for this task."""

    AIMODE = "AIMODE"
    BING_AIMODE = "BING_AIMODE"
    GOOGLE = "GOOGLE"
    GOOGLE_NEWS = "GOOGLE_NEWS"
    GOOGLE_PRODUCT = "GOOGLE_PRODUCT"
    GEMINI = "GEMINI"
    CHATGPT = "CHATGPT"

    __str__ = str.__str__


TaskTypeBatchTaskRequest3OrStr: TypeAlias = Annotated[
    TaskTypeBatchTaskRequest3 | str, open_enum_validator(TaskTypeBatchTaskRequest3)
]
