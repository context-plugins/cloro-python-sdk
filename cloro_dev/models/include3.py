from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Include3(SdkBaseModel):
    """Optional flags for including additional response data"""

    html: bool = False
    """Include raw HTML response from Google News"""


class Include3Dict(TypedDict):
    html: NotRequired[bool]
