from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Model(str, Enum):
    AIMODE = "aimode"
    AIOVERVIEW = "aioverview"
    BING = "bing"
    BING_AIMODE = "bing_aimode"
    CHATGPT = "chatgpt"
    GEMINI = "gemini"
    GOOGLE = "google"
    META_AI = "meta_ai"

    __str__ = str.__str__


ModelOrStr: TypeAlias = Annotated[Model | str, open_enum_validator(Model)]
