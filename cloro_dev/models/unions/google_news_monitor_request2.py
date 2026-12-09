from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..google_news_monitor_request1 import GoogleNewsMonitorRequest1, GoogleNewsMonitorRequest1Dict
from ..google_news_monitor_request3 import GoogleNewsMonitorRequest3, GoogleNewsMonitorRequest3Dict

GoogleNewsMonitorRequest2: TypeAlias = Annotated[
    GoogleNewsMonitorRequest3 | GoogleNewsMonitorRequest1 | Unknown, Field(union_mode="left_to_right")
]

GoogleNewsMonitorRequest2Dict: TypeAlias = GoogleNewsMonitorRequest3Dict | GoogleNewsMonitorRequest1Dict
