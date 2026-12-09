from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class IncludeWithoutMarkdown(SdkBaseModel):
    html: bool = False
    """Include raw HTML response from Google News"""


class IncludeWithoutMarkdownDict(TypedDict):
    html: NotRequired[bool]
