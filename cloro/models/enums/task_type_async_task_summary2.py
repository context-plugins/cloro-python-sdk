from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskTypeAsyncTaskSummary2(str, Enum):
    """The AI provider for this task."""

    AIMODE = "AIMODE"
    GOOGLE = "GOOGLE"
    GOOGLE_NEWS = "GOOGLE_NEWS"
    GOOGLE_PRODUCT = "GOOGLE_PRODUCT"
    GEMINI = "GEMINI"
    CHATGPT = "CHATGPT"
    COPILOT = "COPILOT"
    PERPLEXITY = "PERPLEXITY"

    __str__ = str.__str__


TaskTypeAsyncTaskSummary2OrStr: TypeAlias = Annotated[
    TaskTypeAsyncTaskSummary2 | str, open_enum_validator(TaskTypeAsyncTaskSummary2)
]
