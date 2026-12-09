from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class IncludeMetaAiMonitorRequest(SdkBaseModel):
    html: bool = False
    """Include a URL to the page that Meta AI drew for the answer"""

    markdown: bool = False
    """Include the answer formatted in Markdown in the result. ``result.markdown`` is returned only when this is
    ``true``."""


class IncludeMetaAiMonitorRequestDict(TypedDict):
    html: NotRequired[bool]
    markdown: NotRequired[bool]
