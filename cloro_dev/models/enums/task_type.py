from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskType(str, Enum):
    """The AI provider to use for this task."""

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


TaskTypeOrStr: TypeAlias = Annotated[TaskType | str, open_enum_validator(TaskType)]
