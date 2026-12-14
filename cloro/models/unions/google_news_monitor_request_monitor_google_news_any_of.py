from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..google_news_monitor_request import GoogleNewsMonitorRequest, GoogleNewsMonitorRequestDict
from ..google_news_monitor_request_monitor_google_news import (
    GoogleNewsMonitorRequestMonitorGoogleNews,
    GoogleNewsMonitorRequestMonitorGoogleNewsDict,
)

GoogleNewsMonitorRequestMonitorGoogleNewsAnyOf: TypeAlias = Annotated[
    GoogleNewsMonitorRequest | GoogleNewsMonitorRequestMonitorGoogleNews | Unknown, Field(union_mode="left_to_right")
]

GoogleNewsMonitorRequestMonitorGoogleNewsAnyOfDict: TypeAlias = (
    GoogleNewsMonitorRequestDict | GoogleNewsMonitorRequestMonitorGoogleNewsDict
)
