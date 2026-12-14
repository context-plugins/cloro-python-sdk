from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..google_monitor_request2_with_required_query import (
    GoogleMonitorRequest2WithRequiredQuery,
    GoogleMonitorRequest2WithRequiredQueryDict,
)
from ..google_monitor_request3_google_monitor_request2 import (
    GoogleMonitorRequest3GoogleMonitorRequest2,
    GoogleMonitorRequest3GoogleMonitorRequest2Dict,
)
from ..google_monitor_request3_google_monitor_request2_with_optional_query import (
    GoogleMonitorRequest3GoogleMonitorRequest2WithOptionalQuery,
    GoogleMonitorRequest3GoogleMonitorRequest2WithOptionalQueryDict,
)

GoogleMonitorRequest2: TypeAlias = Annotated[
    (
        GoogleMonitorRequest2WithRequiredQuery
        | GoogleMonitorRequest3GoogleMonitorRequest2
        | GoogleMonitorRequest3GoogleMonitorRequest2WithOptionalQuery
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

GoogleMonitorRequest2Dict: TypeAlias = (
    GoogleMonitorRequest2WithRequiredQueryDict
    | GoogleMonitorRequest3GoogleMonitorRequest2Dict
    | GoogleMonitorRequest3GoogleMonitorRequest2WithOptionalQueryDict
)
