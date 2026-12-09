from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RatingKnowledgeGraph(SdkBaseModel):
    rating: Optional[str] = UNSET
    """Star rating value"""

    count: Optional[str] = UNSET
    """Number of reviews"""


class RatingKnowledgeGraphDict(TypedDict):
    rating: NotRequired[str]
    count: NotRequired[str]
