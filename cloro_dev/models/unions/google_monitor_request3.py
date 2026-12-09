from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..google_monitor_request1 import GoogleMonitorRequest1, GoogleMonitorRequest1Dict
from ..google_monitor_request2 import GoogleMonitorRequest2, GoogleMonitorRequest2Dict
from ..google_monitor_request4 import GoogleMonitorRequest4, GoogleMonitorRequest4Dict

GoogleMonitorRequest3: TypeAlias = Annotated[
    GoogleMonitorRequest4 | GoogleMonitorRequest1 | GoogleMonitorRequest2 | Unknown, Field(union_mode="left_to_right")
]

GoogleMonitorRequest3Dict: TypeAlias = GoogleMonitorRequest4Dict | GoogleMonitorRequest1Dict | GoogleMonitorRequest2Dict
