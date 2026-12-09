<!-- Generated file — do not edit; regenerated with the SDK. -->

# Monitor — operations

Accessor: `client.monitor` · Source: `cloro_dev/apis/monitor.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.monitor.get_google_product

- **Route**: `POST /v1/monitor/google/product`
- **Auth**: `bearer_auth`
- **Signature**: `def get_google_product(body: GoogleProductRequest | GoogleProductRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GoogleProductResponse`
- **Returns (raw)**: `ApiResult[GoogleProductResponse, GetGoogleProductErrorBody]`
- **Error**: `GetGoogleProductErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ValidationError` [404, 410] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `NotFoundError` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GoogleProductRequest` | `cloro_dev/models/google_product_request.py` |
| `GoogleProductRequestDict` | `cloro_dev/models/google_product_request.py` |
| `GoogleProductResponse` | `cloro_dev/models/google_product_response.py` |
| `GetGoogleProductErrorBody` | `cloro_dev/errors/get_google_product_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ValidationError` | `cloro_dev/models/validation_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |
| `NotFoundError` | `cloro_dev/models/not_found_error.py` |

### client.monitor.monitor_ai_mode

- **Route**: `POST /v1/monitor/aimode`
- **Auth**: `bearer_auth`
- **Signature**: `def monitor_ai_mode(body: V1MonitorAimodeRequest | V1MonitorAimodeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AiModeMonitorResponse`
- **Returns (raw)**: `ApiResult[AiModeMonitorResponse, MonitorAiModeErrorBody]`
- **Error**: `MonitorAiModeErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1MonitorAimodeRequest` | `cloro_dev/models/v1_monitor_aimode_request.py` |
| `V1MonitorAimodeRequestDict` | `cloro_dev/models/v1_monitor_aimode_request.py` |
| `AiModeMonitorResponse` | `cloro_dev/models/ai_mode_monitor_response.py` |
| `MonitorAiModeErrorBody` | `cloro_dev/errors/monitor_ai_mode_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

### client.monitor.monitor_bing

- **Route**: `POST /v1/monitor/bing`
- **Auth**: `bearer_auth`
- **Signature**: `def monitor_bing(body: BingMonitorRequest | BingMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BingMonitorResponse`
- **Returns (raw)**: `ApiResult[BingMonitorResponse, MonitorBingErrorBody]`
- **Error**: `MonitorBingErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BingMonitorRequest` | `cloro_dev/models/bing_monitor_request.py` |
| `BingMonitorRequestDict` | `cloro_dev/models/bing_monitor_request.py` |
| `BingMonitorResponse` | `cloro_dev/models/bing_monitor_response.py` |
| `MonitorBingErrorBody` | `cloro_dev/errors/monitor_bing_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

### client.monitor.monitor_bing_ai_mode

- **Route**: `POST /v1/monitor/bing/aimode`
- **Auth**: `bearer_auth`
- **Signature**: `def monitor_bing_ai_mode(body: BingAiModeMonitorRequest | BingAiModeMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BingAiModeMonitorResponse`
- **Returns (raw)**: `ApiResult[BingAiModeMonitorResponse, MonitorBingAiModeErrorBody]`
- **Error**: `MonitorBingAiModeErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BingAiModeMonitorRequest` | `cloro_dev/models/bing_ai_mode_monitor_request.py` |
| `BingAiModeMonitorRequestDict` | `cloro_dev/models/bing_ai_mode_monitor_request.py` |
| `BingAiModeMonitorResponse` | `cloro_dev/models/bing_ai_mode_monitor_response.py` |
| `MonitorBingAiModeErrorBody` | `cloro_dev/errors/monitor_bing_ai_mode_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

### client.monitor.monitor_chatgpt

- **Route**: `POST /v1/monitor/chatgpt`
- **Auth**: `bearer_auth`
- **Signature**: `def monitor_chatgpt(body: ChatGptMonitorRequest | ChatGptMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ChatGptMonitorResponse`
- **Returns (raw)**: `ApiResult[ChatGptMonitorResponse, MonitorChatgptErrorBody]`
- **Error**: `MonitorChatgptErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ChatGptMonitorRequest` | `cloro_dev/models/chat_gpt_monitor_request.py` |
| `ChatGptMonitorRequestDict` | `cloro_dev/models/chat_gpt_monitor_request.py` |
| `ChatGptMonitorResponse` | `cloro_dev/models/chat_gpt_monitor_response.py` |
| `MonitorChatgptErrorBody` | `cloro_dev/errors/monitor_chatgpt_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

### client.monitor.monitor_gemini

- **Route**: `POST /v1/monitor/gemini`
- **Auth**: `bearer_auth`
- **Signature**: `def monitor_gemini(body: GeminiMonitorRequest | GeminiMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GeminiMonitorResponse`
- **Returns (raw)**: `ApiResult[GeminiMonitorResponse, MonitorGeminiErrorBody]`
- **Error**: `MonitorGeminiErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeminiMonitorRequest` | `cloro_dev/models/gemini_monitor_request.py` |
| `GeminiMonitorRequestDict` | `cloro_dev/models/gemini_monitor_request.py` |
| `GeminiMonitorResponse` | `cloro_dev/models/gemini_monitor_response.py` |
| `MonitorGeminiErrorBody` | `cloro_dev/errors/monitor_gemini_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

### client.monitor.monitor_google

- **Route**: `POST /v1/monitor/google`
- **Auth**: `bearer_auth`
- **Signature**: `def monitor_google(body: V1MonitorGoogleRequest | V1MonitorGoogleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GoogleMonitorResponse`
- **Returns (raw)**: `ApiResult[GoogleMonitorResponse, MonitorGoogleErrorBody]`
- **Error**: `MonitorGoogleErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1MonitorGoogleRequest` | `cloro_dev/models/v1_monitor_google_request.py` |
| `V1MonitorGoogleRequestDict` | `cloro_dev/models/v1_monitor_google_request.py` |
| `GoogleMonitorResponse` | `cloro_dev/models/google_monitor_response.py` |
| `MonitorGoogleErrorBody` | `cloro_dev/errors/monitor_google_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

### client.monitor.monitor_google_news

- **Route**: `POST /v1/monitor/google/news`
- **Auth**: `bearer_auth`
- **Signature**: `def monitor_google_news(body: V1MonitorGoogleNewsRequest | V1MonitorGoogleNewsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GoogleNewsMonitorResponse`
- **Returns (raw)**: `ApiResult[GoogleNewsMonitorResponse, MonitorGoogleNewsErrorBody]`
- **Error**: `MonitorGoogleNewsErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1MonitorGoogleNewsRequest` | `cloro_dev/models/v1_monitor_google_news_request.py` |
| `V1MonitorGoogleNewsRequestDict` | `cloro_dev/models/v1_monitor_google_news_request.py` |
| `GoogleNewsMonitorResponse` | `cloro_dev/models/google_news_monitor_response.py` |
| `MonitorGoogleNewsErrorBody` | `cloro_dev/errors/monitor_google_news_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

### client.monitor.monitor_meta_ai

- **Route**: `POST /v1/monitor/meta-ai`
- **Auth**: `bearer_auth`
- **Signature**: `def monitor_meta_ai(body: MetaAiMonitorRequest | MetaAiMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `MetaAiMonitorResponse`
- **Returns (raw)**: `ApiResult[MetaAiMonitorResponse, MonitorMetaAiErrorBody]`
- **Error**: `MonitorMetaAiErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `ConcurrentLimitError` [429] · `CanceledError` [499] · `IdempotencyConflictError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetaAiMonitorRequest` | `cloro_dev/models/meta_ai_monitor_request.py` |
| `MetaAiMonitorRequestDict` | `cloro_dev/models/meta_ai_monitor_request.py` |
| `MetaAiMonitorResponse` | `cloro_dev/models/meta_ai_monitor_response.py` |
| `MonitorMetaAiErrorBody` | `cloro_dev/errors/monitor_meta_ai_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `ConcurrentLimitError` | `cloro_dev/models/concurrent_limit_error.py` |
| `CanceledError` | `cloro_dev/models/canceled_error.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |

### client.monitor.resolve_google_goto

- **Route**: `POST /v1/monitor/google/goto`
- **Auth**: `bearer_auth`
- **Signature**: `def resolve_google_goto(body: V1MonitorGoogleGotoRequest | V1MonitorGoogleGotoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Webhook`
- **Returns (raw)**: `ApiResult[Webhook, ResolveGoogleGotoErrorBody]`
- **Error**: `ResolveGoogleGotoErrorBody` — **Case A (typed)**
- **Error arms**: `RateLimitError` [400] · `ForbiddenError` [401] · `InternalError` [403] · `RateLimitError1` [429] · `IdempotencyConflictError` [500] · `NotFoundError` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1MonitorGoogleGotoRequest` | `cloro_dev/models/v1_monitor_google_goto_request.py` |
| `V1MonitorGoogleGotoRequestDict` | `cloro_dev/models/v1_monitor_google_goto_request.py` |
| `Webhook` | `cloro_dev/models/webhook.py` |
| `ResolveGoogleGotoErrorBody` | `cloro_dev/errors/resolve_google_goto_error.py` |
| `RateLimitError` | `cloro_dev/models/rate_limit_error.py` |
| `ForbiddenError` | `cloro_dev/models/forbidden_error.py` |
| `InternalError` | `cloro_dev/models/internal_error.py` |
| `RateLimitError1` | `cloro_dev/models/rate_limit_error1.py` |
| `IdempotencyConflictError` | `cloro_dev/models/idempotency_conflict_error.py` |
| `NotFoundError` | `cloro_dev/models/not_found_error.py` |

