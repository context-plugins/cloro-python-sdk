from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskType1(str, Enum):
    """The AI provider for this task."""

    AIMODE = "AIMODE"
    BING_AIMODE = "BING_AIMODE"
    BING = "BING"
    GOOGLE = "GOOGLE"
    GOOGLE_NEWS = "GOOGLE_NEWS"
    GOOGLE_PRODUCT = "GOOGLE_PRODUCT"
    GEMINI = "GEMINI"
    CHATGPT = "CHATGPT"
    META_AI = "META_AI"

    __str__ = str.__str__


TaskType1OrStr: TypeAlias = Annotated[TaskType1 | str, open_enum_validator(TaskType1)]
