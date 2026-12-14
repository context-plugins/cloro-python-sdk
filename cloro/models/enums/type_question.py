from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeQuestion(str, Enum):
    """The control that ChatGPT shows for the question."""

    RADIO = "radio"
    CHECKBOX = "checkbox"
    SELECT = "select"
    TEXT = "text"
    TEXTAREA = "textarea"
    DATE = "date"

    __str__ = str.__str__


TypeQuestionOrStr: TypeAlias = Annotated[TypeQuestion | str, open_enum_validator(TypeQuestion)]
