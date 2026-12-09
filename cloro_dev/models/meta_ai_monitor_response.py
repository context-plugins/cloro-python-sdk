from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_meta_ai_monitor_response import ResultMetaAiMonitorResponse, ResultMetaAiMonitorResponseDict


class MetaAiMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultMetaAiMonitorResponse


class MetaAiMonitorResponseDict(TypedDict):
    success: bool
    result: ResultMetaAiMonitorResponseDict
