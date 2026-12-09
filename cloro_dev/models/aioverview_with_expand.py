from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class AioverviewWithExpand(SdkBaseModel):
    markdown: bool = False
    """Include AI Overview formatted as markdown in ``result.aioverview.markdown``. Only ``true`` turns it on."""

    expand: bool = False
    """Expand the AI Overview in the ``include.html`` page, as if **Show more** were clicked. Desktop only: on phones,
    Show more opens AI Mode. ``result.aioverview`` holds the full answer with or without the flag."""


class AioverviewWithExpandDict(TypedDict):
    markdown: NotRequired[bool]
    expand: NotRequired[bool]
