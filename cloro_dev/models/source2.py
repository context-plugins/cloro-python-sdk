from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Source2(SdkBaseModel):
    position: int
    """1-based position of the source in this array"""

    label: str
    """Title of the source page"""

    url: str
    """URL of the source page"""

    description: str | None
    """Snippet that Bing shows for the source. ``null`` when Bing shows none."""


class Source2Dict(TypedDict):
    position: int
    label: str
    url: str
    description: str | None
