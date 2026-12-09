<!-- Generated file — do not edit; regenerated with the SDK. -->

# CreditsApi — operations

Accessor: `client.credits_api` · Source: `cloro_dev/apis/credits_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.credits_api.get_credits

- **Route**: `GET /v1/credits`
- **Auth**: `bearer_auth`
- **Signature**: `def get_credits(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CreditsResponse`
- **Returns (raw)**: `ApiResult[CreditsResponse, GetCreditsErrorBody]`
- **Error**: `GetCreditsErrorBody` — **Case A (typed)**
- **Error arms**: `InternalError` [401] · `RateLimitError1` [429] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreditsResponse` | `cloro_dev/models/credits_response.py` |
| `GetCreditsErrorBody` | `cloro_dev/errors/get_credits_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `RateLimitError1` | `cloro_dev/models/rate_limit_error1.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

