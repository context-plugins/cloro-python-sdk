from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.canceled_error import CanceledError
from ..models.concurrent_limit_error import ConcurrentLimitError
from ..models.forbidden_error import ForbiddenError
from ..models.idempotency_conflict_error import IdempotencyConflictError
from ..models.internal_error import InternalError
from ..models.rate_limit_error import RateLimitError

MonitorBingAiModeErrorBody: TypeAlias = (
    RateLimitError
    | ForbiddenError
    | InternalError
    | ConcurrentLimitError
    | CanceledError
    | IdempotencyConflictError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _MonitorBingAiModeError:
    def map(self, status_code: int, content: bytes) -> MonitorBingAiModeErrorBody:
        match status_code:
            case 400:
                return decode_json[RateLimitError](content)
            case 401:
                return decode_json[ForbiddenError](content)
            case 403:
                return decode_json[InternalError](content)
            case 429:
                return decode_json[ConcurrentLimitError](content)
            case 499:
                return decode_json[CanceledError](content)
            case 500:
                return decode_json[IdempotencyConflictError](content)
            case _:
                return RawError(status_code, content)


monitor_bing_ai_mode_error_mapper: Final[ErrorMapper[MonitorBingAiModeErrorBody]] = _MonitorBingAiModeError()
