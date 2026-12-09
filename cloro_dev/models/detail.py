from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Detail(SdkBaseModel):
    label: str
    """The line's label, without the colon"""

    value: str
    """The rest of the line"""


class DetailDict(TypedDict):
    label: str
    value: str
