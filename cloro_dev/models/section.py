from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Section(SdkBaseModel):
    title: str
    markdown: str


class SectionDict(TypedDict):
    title: str
    markdown: str
