<!-- Generated file — do not edit; regenerated with the SDK. -->

# Countries — operations

Accessor: `client.countries` · Source: `cloro_dev/apis/countries.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.countries.get_countries

- **Route**: `GET /v1/countries`
- **Auth**: `bearer_auth`
- **Signature**: `def get_countries(*, model: ModelGetCountriesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `model` — query
- **Returns (parsed)**: `list[str]`
- **Returns (raw)**: `ApiResult[list[str], GetCountriesErrorBody]`
- **Error**: `GetCountriesErrorBody` — **Case A (typed)**
- **Error arms**: `AuthenticationError` [400] · `InternalError` [401] · `NotFoundError` [404] · `ForbiddenError` [429] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelGetCountriesOrStr` | `cloro_dev/models/enums/model_get_countries.py` |
| `GetCountriesErrorBody` | `cloro_dev/errors/get_countries_error.py` |
| `AuthenticationError` | `cloro_dev/models/authentication_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `NotFoundError` | `cloro_dev/models/not_found_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

