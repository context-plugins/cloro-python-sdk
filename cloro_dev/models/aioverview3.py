from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Aioverview3(SdkBaseModel):
    markdown: bool = False
    """Include the AI Overview formatted as Markdown in ``result.aioverview.markdown``. Only ``true`` turns it on."""


class Aioverview3Dict(TypedDict):
    markdown: NotRequired[bool]
