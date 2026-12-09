from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.authentication_error import AuthenticationError
from ..models.idempotency_conflict_error import IdempotencyConflictError
from ..models.internal_error import InternalError
from ..models.validation_error import ValidationError

GetStatesErrorBody: TypeAlias = (
    ValidationError | InternalError | AuthenticationError | IdempotencyConflictError | RawError
)


@dataclass(frozen=True, slots=True)
class _GetStatesError:
    def map(self, status_code: int, content: bytes) -> GetStatesErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationError](content)
            case 401:
                return decode_json[InternalError](content)
            case 429:
                return decode_json[AuthenticationError](content)
            case 500:
                return decode_json[IdempotencyConflictError](content)
            case _:
                return RawError(status_code, content)


get_states_error_mapper: Final[ErrorMapper[GetStatesErrorBody]] = _GetStatesError()
