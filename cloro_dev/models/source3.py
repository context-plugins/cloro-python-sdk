from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Source3(SdkBaseModel):
    position: int
    """1-based position of the source in this array"""

    label: str
    """Title of the source page. Can be an empty string."""

    url: str
    """URL of the source page"""


class Source3Dict(TypedDict):
    position: int
    label: str
    url: str
