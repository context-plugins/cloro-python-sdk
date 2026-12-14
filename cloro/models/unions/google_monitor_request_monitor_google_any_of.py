from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..google_monitor_request import GoogleMonitorRequest, GoogleMonitorRequestDict
from ..google_monitor_request_monitor_google import (
    GoogleMonitorRequestMonitorGoogle,
    GoogleMonitorRequestMonitorGoogleDict,
)
from ..google_monitor_request_monitor_google_with_optional_query import (
    GoogleMonitorRequestMonitorGoogleWithOptionalQuery,
    GoogleMonitorRequestMonitorGoogleWithOptionalQueryDict,
)

GoogleMonitorRequestMonitorGoogleAnyOf: TypeAlias = Annotated[
    (
        GoogleMonitorRequest
        | GoogleMonitorRequestMonitorGoogle
        | GoogleMonitorRequestMonitorGoogleWithOptionalQuery
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

GoogleMonitorRequestMonitorGoogleAnyOfDict: TypeAlias = (
    GoogleMonitorRequestDict
    | GoogleMonitorRequestMonitorGoogleDict
    | GoogleMonitorRequestMonitorGoogleWithOptionalQueryDict
)
