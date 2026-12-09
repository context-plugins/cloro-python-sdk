from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelGetCountries(str, Enum):
    """Filter countries available for a specific model. Omit to return all supported countries."""

    AIMODE = "aimode"
    AIOVERVIEW = "aioverview"
    BING = "bing"
    BING_AIMODE = "bing_aimode"
    CHATGPT = "chatgpt"
    GEMINI = "gemini"
    GOOGLE = "google"
    META_AI = "meta_ai"

    __str__ = str.__str__


ModelGetCountriesOrStr: TypeAlias = Annotated[ModelGetCountries | str, open_enum_validator(ModelGetCountries)]
