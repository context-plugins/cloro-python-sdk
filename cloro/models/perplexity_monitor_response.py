from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_perplexity_monitor_response import ResultPerplexityMonitorResponse, ResultPerplexityMonitorResponseDict


class PerplexityMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultPerplexityMonitorResponse
    """Perplexity response data"""


class PerplexityMonitorResponseDict(TypedDict):
    success: bool
    result: ResultPerplexityMonitorResponseDict
