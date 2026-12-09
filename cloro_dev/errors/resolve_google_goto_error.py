from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.forbidden_error import ForbiddenError
from ..models.idempotency_conflict_error import IdempotencyConflictError
from ..models.internal_error import InternalError
from ..models.not_found_error import NotFoundError
from ..models.rate_limit_error import RateLimitError
from ..models.rate_limit_error1 import RateLimitError1

ResolveGoogleGotoErrorBody: TypeAlias = (
    RateLimitError
    | ForbiddenError
    | InternalError
    | RateLimitError1
    | IdempotencyConflictError
    | NotFoundError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ResolveGoogleGotoError:
    def map(self, status_code: int, content: bytes) -> ResolveGoogleGotoErrorBody:
        match status_code:
            case 400:
                return decode_json[RateLimitError](content)
            case 401:
                return decode_json[ForbiddenError](content)
            case 403:
                return decode_json[InternalError](content)
            case 429:
                return decode_json[RateLimitError1](content)
            case 500:
                return decode_json[IdempotencyConflictError](content)
            case 502:
                return decode_json[NotFoundError](content)
            case _:
                return RawError(status_code, content)


resolve_google_goto_error_mapper: Final[ErrorMapper[ResolveGoogleGotoErrorBody]] = _ResolveGoogleGotoError()
