from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .news_result_result import NewsResultResult, NewsResultResultDict


class ResultGoogleNewsMonitorResponse2(SdkBaseModel):
    """Google News results data"""

    news_results: Optional[list[NewsResultResult]] = Field(default=UNSET, alias="newsResults")
    """News articles from Google News"""

    html: Optional[list[str]] = UNSET
    """Raw HTML from Google News pages (if requested)"""


class ResultGoogleNewsMonitorResponse2Dict(TypedDict):
    news_results: NotRequired[list[NewsResultResultDict]]
    html: NotRequired[list[str]]
