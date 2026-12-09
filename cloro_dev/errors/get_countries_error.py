from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.authentication_error import AuthenticationError
from ..models.forbidden_error import ForbiddenError
from ..models.idempotency_conflict_error import IdempotencyConflictError
from ..models.internal_error import InternalError
from ..models.not_found_error import NotFoundError

GetCountriesErrorBody: TypeAlias = (
    AuthenticationError | InternalError | NotFoundError | ForbiddenError | IdempotencyConflictError | RawError
)


@dataclass(frozen=True, slots=True)
class _GetCountriesError:
    def map(self, status_code: int, content: bytes) -> GetCountriesErrorBody:
        match status_code:
            case 400:
                return decode_json[AuthenticationError](content)
            case 401:
                return decode_json[InternalError](content)
            case 404:
                return decode_json[NotFoundError](content)
            case 429:
                return decode_json[ForbiddenError](content)
            case 500:
                return decode_json[IdempotencyConflictError](content)
            case _:
                return RawError(status_code, content)


get_countries_error_mapper: Final[ErrorMapper[GetCountriesErrorBody]] = _GetCountriesError()
