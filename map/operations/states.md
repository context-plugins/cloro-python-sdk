<!-- Generated file — do not edit; regenerated with the SDK. -->

# States — operations

Accessor: `client.states` · Source: `cloro_dev/apis/states.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.states.get_states

- **Route**: `GET /v1/states`
- **Auth**: `bearer_auth`
- **Signature**: `def get_states(country: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `country`
- **Params**: `country` — query
- **Returns (parsed)**: `list[V1StatesResponse]`
- **Returns (raw)**: `ApiResult[list[V1StatesResponse], GetStatesErrorBody]`
- **Error**: `GetStatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationError` [400] · `InternalError` [401] · `AuthenticationError` [429] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1StatesResponse` | `cloro_dev/models/v1_states_response.py` |
| `GetStatesErrorBody` | `cloro_dev/errors/get_states_error.py` |
| `ValidationError` | `cloro_dev/models/validation_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `AuthenticationError` | `cloro_dev/models/authentication_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

