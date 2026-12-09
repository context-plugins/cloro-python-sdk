from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KeyStat(SdkBaseModel):
    key: str
    """Label as shown, in the language of the SERP (e.g. "Open", "Mkt cap", "P/E ratio")"""

    value: str
    """Value as shown (e.g. "344.94", "5.08T", "0.31%")"""


class KeyStatDict(TypedDict):
    key: str
    value: str
