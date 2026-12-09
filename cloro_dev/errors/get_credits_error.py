from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.idempotency_conflict_error import IdempotencyConflictError
from ..models.internal_error import InternalError
from ..models.rate_limit_error1 import RateLimitError1

GetCreditsErrorBody: TypeAlias = InternalError | RateLimitError1 | IdempotencyConflictError | RawError


@dataclass(frozen=True, slots=True)
class _GetCreditsError:
    def map(self, status_code: int, content: bytes) -> GetCreditsErrorBody:
        match status_code:
            case 401:
                return decode_json[InternalError](content)
            case 429:
                return decode_json[RateLimitError1](content)
            case 500:
                return decode_json[IdempotencyConflictError](content)
            case _:
                return RawError(status_code, content)


get_credits_error_mapper: Final[ErrorMapper[GetCreditsErrorBody]] = _GetCreditsError()
