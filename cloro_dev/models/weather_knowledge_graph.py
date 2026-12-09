from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WeatherKnowledgeGraph(SdkBaseModel):
    temperature: Optional[str] = UNSET
    """Temperature as displayed"""

    condition: Optional[str] = UNSET
    """Weather condition"""


class WeatherKnowledgeGraphDict(TypedDict):
    temperature: NotRequired[str]
    condition: NotRequired[str]
