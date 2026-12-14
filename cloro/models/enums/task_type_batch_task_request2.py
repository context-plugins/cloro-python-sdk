from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskTypeBatchTaskRequest2(str, Enum):
    """The AI provider to use for this task."""

    AIMODE = "AIMODE"
    GOOGLE = "GOOGLE"
    GOOGLE_NEWS = "GOOGLE_NEWS"
    GOOGLE_PRODUCT = "GOOGLE_PRODUCT"
    GEMINI = "GEMINI"
    CHATGPT = "CHATGPT"
    COPILOT = "COPILOT"
    PERPLEXITY = "PERPLEXITY"

    __str__ = str.__str__


TaskTypeBatchTaskRequest2OrStr: TypeAlias = Annotated[
    TaskTypeBatchTaskRequest2 | str, open_enum_validator(TaskTypeBatchTaskRequest2)
]
