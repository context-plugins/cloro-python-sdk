# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [CloroDevClient](cloro_dev/client.py)

## AsyncApi2

> Source: [AsyncApi2](cloro_dev/apis/async_api2.py)

<details>
<summary><code>def clear_async_queue(*, request_options: RequestOptionsOrDict | None = None) -> ClearQueueResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes every task still in the `QUEUED` state for the authenticated organization, letting you drain a pending backlog in one call instead of opening a support request. Tasks that are already `PROCESSING` are in-flight on a worker and are left untouched, as are `COMPLETED` and `FAILED` tasks. Queued tasks have not been charged, so clearing them does not affect your credit balance. The call is safe to repeat — if the queue is already empty it simply returns `cleared: 0`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.async_api2.clear_async_queue()
    # TODO: Handle 'response' of type ClearQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ClearAsyncQueueErrorBody
```

**Async**

```python
try:
    response = await async_client.async_api2.clear_async_queue()
    # TODO: Handle 'response' of type ClearQueueResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ClearAsyncQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ClearQueueResponse](cloro_dev/models/clear_queue_response.py)</code> -- Queue cleared. Returns the number of queued tasks that were removed.

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[ClearAsyncQueueErrorBody](cloro_dev/errors/clear_async_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[AuthenticationError](cloro_dev/models/authentication_error.py)</code> |
| 429 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 500 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_async_task(body: BatchTaskRequest | BatchTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> AsyncTaskCreateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submit an asynchronous task for background processing. Returns a task ID that you can use to poll for results or receive via webhook.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.async_api2.create_async_task(
        BatchTaskRequest(
            task_type=TaskType.CHATGPT,
            payload={"prompt": "What is the weather in New York?", "country": "US"},
            priority=5,
            idempotency_key="your-custom-identifier-123",
            webhook=WebhookBatchTaskRequest(url="https://your-app.com/webhook-handler"),
        ),
    )
    # TODO: Handle 'response' of type AsyncTaskCreateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAsyncTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.async_api2.create_async_task(
        BatchTaskRequest(
            task_type=TaskType.CHATGPT,
            payload={"prompt": "What is the weather in New York?", "country": "US"},
            priority=5,
            idempotency_key="your-custom-identifier-123",
            webhook=WebhookBatchTaskRequest(url="https://your-app.com/webhook-handler"),
        ),
    )
    # TODO: Handle 'response' of type AsyncTaskCreateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAsyncTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchTaskRequest](cloro_dev/models/batch_task_request.py) \| [BatchTaskRequestDict](cloro_dev/models/batch_task_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AsyncTaskCreateResponse](cloro_dev/models/async_task_create_response.py)</code> -- Task created successfully. Returns task ID and initial status.

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[CreateAsyncTaskErrorBody](cloro_dev/errors/create_async_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationError](cloro_dev/models/validation_error.py)</code> |
| 401 | <code>[AuthenticationError](cloro_dev/models/authentication_error.py)</code> |
| 403 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 409 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| 429 | <code>[QueueLimitError](cloro_dev/models/queue_limit_error.py)</code> |
| 500 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_batch_async_tasks(body: list[BatchTaskRequest | BatchTaskRequestDict], *, request_options: RequestOptionsOrDict | None = None) -> BatchTaskResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submit up to 500 async tasks in one request. Each task is validated independently, so one invalid task does not block the rest. Returns per-task results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.async_api2.create_batch_async_tasks(
        [
            BatchTaskRequest(
                task_type=TaskType.CHATGPT,
                payload={"prompt": "What do you know about Acme Corp?", "country": "US"},
                priority=5,
                idempotency_key="batch-chatgpt-001",
                webhook=WebhookBatchTaskRequest(url="https://your-app.com/webhook-handler"),
            ),
            BatchTaskRequest(
                task_type=TaskType.AIMODE,
                payload={"prompt": "Latest news about Acme Corp", "country": "US"},
                priority=3,
                idempotency_key="batch-aimode-001",
            ),
        ],
    )
    # TODO: Handle 'response' of type BatchTaskResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBatchAsyncTasksErrorBody
```

**Async**

```python
try:
    response = await async_client.async_api2.create_batch_async_tasks(
        [
            BatchTaskRequest(
                task_type=TaskType.CHATGPT,
                payload={"prompt": "What do you know about Acme Corp?", "country": "US"},
                priority=5,
                idempotency_key="batch-chatgpt-001",
                webhook=WebhookBatchTaskRequest(url="https://your-app.com/webhook-handler"),
            ),
            BatchTaskRequest(
                task_type=TaskType.AIMODE,
                payload={"prompt": "Latest news about Acme Corp", "country": "US"},
                priority=3,
                idempotency_key="batch-aimode-001",
            ),
        ],
    )
    # TODO: Handle 'response' of type BatchTaskResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBatchAsyncTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>list&#91;[BatchTaskRequest](cloro_dev/models/batch_task_request.py) \| [BatchTaskRequestDict](cloro_dev/models/batch_task_request.py)&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchTaskResponse](cloro_dev/models/batch_task_response.py)</code> -- Batch processed. Check the summary and individual results for per-task success or failure.

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[CreateBatchAsyncTasksErrorBody](cloro_dev/errors/create_batch_async_tasks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationError](cloro_dev/models/validation_error.py)</code> |
| 401 | <code>[AuthenticationError](cloro_dev/models/authentication_error.py)</code> |
| 429 | <code>[QueueLimitError](cloro_dev/models/queue_limit_error.py)</code> |
| 500 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_async_status(*, request_options: RequestOptionsOrDict | None = None) -> AsyncStatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get organization-wide async queue metrics including queued and processing task counts, and concurrency usage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.async_api2.get_async_status()
    # TODO: Handle 'response' of type AsyncStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAsyncStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.async_api2.get_async_status()
    # TODO: Handle 'response' of type AsyncStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAsyncStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AsyncStatusResponse](cloro_dev/models/async_status_response.py)</code> -- Successful response with queue metrics.

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[GetAsyncStatusErrorBody](cloro_dev/errors/get_async_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[AuthenticationError](cloro_dev/models/authentication_error.py)</code> |
| 429 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 500 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_task_status(task_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> TaskStatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Poll the status and result of an asynchronous task by ID. Returns the task state and, once complete, the full structured result payload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.async_api2.get_task_status(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type TaskStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTaskStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.async_api2.get_task_status(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type TaskStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTaskStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>UUID</code> | The ID of the task to fetch. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TaskStatusResponse](cloro_dev/models/task_status_response.py)</code> -- Successful response with the task status and result if completed.

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[GetTaskStatusErrorBody](cloro_dev/errors/get_task_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[AuthenticationError](cloro_dev/models/authentication_error.py)</code> |
| 404 | <code>[NotFoundError](cloro_dev/models/not_found_error.py)</code> |
| 429 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 500 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Countries

> Source: [Countries](cloro_dev/apis/countries.py)

<details>
<summary><code>def get_countries(*, model: ModelGetCountriesOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> list[str]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all supported ISO 3166-1 alpha-2 country codes. Can be filtered by model to get countries available for specific AI providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.countries.get_countries()
    # TODO: Handle 'response' of type list[str]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCountriesErrorBody
```

**Async**

```python
try:
    response = await async_client.countries.get_countries()
    # TODO: Handle 'response' of type list[str]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCountriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>model</code> | <code>[ModelGetCountriesOrStr](cloro_dev/models/enums/model_get_countries.py) \| None</code> | Filter countries available for a specific model. Omit to return all supported countries.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;str&#93;</code> -- List of supported country codes

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[GetCountriesErrorBody](cloro_dev/errors/get_countries_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[AuthenticationError](cloro_dev/models/authentication_error.py)</code> |
| 401 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 404 | <code>[NotFoundError](cloro_dev/models/not_found_error.py)</code> |
| 429 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CreditsApi

> Source: [CreditsApi](cloro_dev/apis/credits_api.py)

<details>
<summary><code>def get_credits(*, request_options: RequestOptionsOrDict | None = None) -> CreditsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Read your organization's current credit balance and billing cycle. Lets you observe your balance programmatically — including from async-only workloads — without making a sync /v1/monitor/* request just to inspect the X-Credits-Remaining header. The balance is cached and can lag by up to 60 seconds. Queued async tasks are re-checked against your live balance when the scheduler picks them up.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.credits_api.get_credits()
    # TODO: Handle 'response' of type CreditsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCreditsErrorBody
```

**Async**

```python
try:
    response = await async_client.credits_api.get_credits()
    # TODO: Handle 'response' of type CreditsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCreditsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreditsResponse](cloro_dev/models/credits_response.py)</code> -- Current credit balance and billing cycle.

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[GetCreditsErrorBody](cloro_dev/errors/get_credits_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[RateLimitError1](cloro_dev/models/rate_limit_error1.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Monitor

> Source: [Monitor](cloro_dev/apis/monitor.py)

<details>
<summary><code>def get_google_product(body: GoogleProductRequest | GoogleProductRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> GoogleProductResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the product panel that a Google Search or Google AI Mode product opens: merchant offers, description, specifications, reviews, images and related products. Send the `productResultToken` from a Google Search `result.shoppingCards` card or `result.aioverview.inlineProducts` entry, or from a Google AI Mode `result.shoppingCards` or `result.inlineProducts` entry.

Costs 1 credit, plus the 2-credit sync surcharge, and only when the request succeeds. A token expires five minutes after the scrape that issued it. If you send the request async, set a high `priority`, so that the token does not expire in the queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.get_google_product(GoogleProductRequest(product_result_token="some example string"))
    # TODO: Handle 'response' of type GoogleProductResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGoogleProductErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.get_google_product(
        GoogleProductRequest(product_result_token="some example string")
    )
    # TODO: Handle 'response' of type GoogleProductResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGoogleProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GoogleProductRequest](cloro_dev/models/google_product_request.py) \| [GoogleProductRequestDict](cloro_dev/models/google_product_request.py)</code> | The token from a Google Search shopping card |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GoogleProductResponse](cloro_dev/models/google_product_response.py)</code> -- The product panel for the token

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[GetGoogleProductErrorBody](cloro_dev/errors/get_google_product_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 404, 410 | <code>[ValidationError](cloro_dev/models/validation_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| 502 | <code>[NotFoundError](cloro_dev/models/not_found_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def monitor_ai_mode(body: V1MonitorAimodeRequest | V1MonitorAimodeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> AiModeMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract structured data from AI Mode about your brand, products, or any topic across various regions

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.monitor_ai_mode(V1MonitorAimodeRequest(country={}, gl="some example string"))
    # TODO: Handle 'response' of type AiModeMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorAiModeErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.monitor_ai_mode(V1MonitorAimodeRequest(country={}, gl="some example string"))
    # TODO: Handle 'response' of type AiModeMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorAiModeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1MonitorAimodeRequest](cloro_dev/models/v1_monitor_aimode_request.py) \| [V1MonitorAimodeRequestDict](cloro_dev/models/v1_monitor_aimode_request.py)</code> | Request parameters for monitoring AI Mode responses |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AiModeMonitorResponse](cloro_dev/models/ai_mode_monitor_response.py)</code> -- successful AI Mode monitoring response

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[MonitorAiModeErrorBody](cloro_dev/errors/monitor_ai_mode_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def monitor_bing(body: BingMonitorRequest | BingMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> BingMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract the organic results, the ads and the AI Overview (Bing's AI summary) from a Bing results page (bing.com/search), in the country you select. This is not Bing AI Mode: for the AI answer page at bing.com/copilotsearch, use `POST /v1/monitor/bing/aimode`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.monitor_bing(
        BingMonitorRequest(
            query="how to remove rust from cast iron",
            country=CountryCode5.US,
            include=IncludeBingMonitorRequest(aioverview=True),
        ),
    )
    # TODO: Handle 'response' of type BingMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorBingErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.monitor_bing(
        BingMonitorRequest(
            query="how to remove rust from cast iron",
            country=CountryCode5.US,
            include=IncludeBingMonitorRequest(aioverview=True),
        ),
    )
    # TODO: Handle 'response' of type BingMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorBingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BingMonitorRequest](cloro_dev/models/bing_monitor_request.py) \| [BingMonitorRequestDict](cloro_dev/models/bing_monitor_request.py)</code> | Request parameters for monitoring Bing search results |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BingMonitorResponse](cloro_dev/models/bing_monitor_response.py)</code> -- successful Bing Search monitoring response

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[MonitorBingErrorBody](cloro_dev/errors/monitor_bing_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def monitor_bing_ai_mode(body: BingAiModeMonitorRequest | BingAiModeMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> BingAiModeMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract the answer, sources, citation pills, places and ads from Bing AI Mode (bing.com/copilotsearch) for a prompt, in the country you select.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.monitor_bing_ai_mode(
        BingAiModeMonitorRequest(prompt="some example string", country=CountryCode6.AD)
    )
    # TODO: Handle 'response' of type BingAiModeMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorBingAiModeErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.monitor_bing_ai_mode(
        BingAiModeMonitorRequest(prompt="some example string", country=CountryCode6.AD)
    )
    # TODO: Handle 'response' of type BingAiModeMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorBingAiModeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BingAiModeMonitorRequest](cloro_dev/models/bing_ai_mode_monitor_request.py) \| [BingAiModeMonitorRequestDict](cloro_dev/models/bing_ai_mode_monitor_request.py)</code> | Request parameters for monitoring Bing AI Mode responses |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BingAiModeMonitorResponse](cloro_dev/models/bing_ai_mode_monitor_response.py)</code> -- successful Bing AI Mode monitoring response

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[MonitorBingAiModeErrorBody](cloro_dev/errors/monitor_bing_ai_mode_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def monitor_chatgpt(body: ChatGptMonitorRequest | ChatGptMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ChatGptMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract structured data from ChatGPT — answer text, cited sources, shopping cards, brand entities, and ads — for any prompt across supported regions

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.monitor_chatgpt(
        ChatGptMonitorRequest(prompt="some example string", country=CountryCode1.AD)
    )
    # TODO: Handle 'response' of type ChatGptMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorChatgptErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.monitor_chatgpt(
        ChatGptMonitorRequest(prompt="some example string", country=CountryCode1.AD)
    )
    # TODO: Handle 'response' of type ChatGptMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorChatgptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ChatGptMonitorRequest](cloro_dev/models/chat_gpt_monitor_request.py) \| [ChatGptMonitorRequestDict](cloro_dev/models/chat_gpt_monitor_request.py)</code> | Request parameters for monitoring ChatGPT responses |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ChatGptMonitorResponse](cloro_dev/models/chat_gpt_monitor_response.py)</code> -- successful ChatGPT monitoring response

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[MonitorChatgptErrorBody](cloro_dev/errors/monitor_chatgpt_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def monitor_gemini(body: GeminiMonitorRequest | GeminiMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> GeminiMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract structured data from Google Gemini — generated answer text and cited sources for any prompt, with Markdown and HTML export formats

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.monitor_gemini(
        GeminiMonitorRequest(prompt="some example string", country=CountryCode1.AD)
    )
    # TODO: Handle 'response' of type GeminiMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorGeminiErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.monitor_gemini(
        GeminiMonitorRequest(prompt="some example string", country=CountryCode1.AD)
    )
    # TODO: Handle 'response' of type GeminiMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorGeminiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GeminiMonitorRequest](cloro_dev/models/gemini_monitor_request.py) \| [GeminiMonitorRequestDict](cloro_dev/models/gemini_monitor_request.py)</code> | Request parameters for monitoring Gemini responses |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GeminiMonitorResponse](cloro_dev/models/gemini_monitor_response.py)</code> -- successful Gemini monitoring response

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[MonitorGeminiErrorBody](cloro_dev/errors/monitor_gemini_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def monitor_google(body: V1MonitorGoogleRequest | V1MonitorGoogleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> GoogleMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract structured data from Google Search including organic results, People Also Ask, related searches, and optional AI Overview

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.monitor_google(
        V1MonitorGoogleRequest(
            query="some example string", url="https://example.com", country={}, gl="some example string"
        ),
    )
    # TODO: Handle 'response' of type GoogleMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorGoogleErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.monitor_google(
        V1MonitorGoogleRequest(
            query="some example string", url="https://example.com", country={}, gl="some example string"
        ),
    )
    # TODO: Handle 'response' of type GoogleMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorGoogleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1MonitorGoogleRequest](cloro_dev/models/v1_monitor_google_request.py) \| [V1MonitorGoogleRequestDict](cloro_dev/models/v1_monitor_google_request.py)</code> | Request parameters for monitoring Google search results |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GoogleMonitorResponse](cloro_dev/models/google_monitor_response.py)</code> -- successful Google monitoring response

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[MonitorGoogleErrorBody](cloro_dev/errors/monitor_google_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def monitor_google_news(body: V1MonitorGoogleNewsRequest | V1MonitorGoogleNewsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> GoogleNewsMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract structured news articles from Google News including titles, links, snippets, sources, dates, and thumbnails

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.monitor_google_news(V1MonitorGoogleNewsRequest(country={}, gl="some example string"))
    # TODO: Handle 'response' of type GoogleNewsMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorGoogleNewsErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.monitor_google_news(
        V1MonitorGoogleNewsRequest(country={}, gl="some example string")
    )
    # TODO: Handle 'response' of type GoogleNewsMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorGoogleNewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1MonitorGoogleNewsRequest](cloro_dev/models/v1_monitor_google_news_request.py) \| [V1MonitorGoogleNewsRequestDict](cloro_dev/models/v1_monitor_google_news_request.py)</code> | Request parameters for monitoring Google News results |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GoogleNewsMonitorResponse](cloro_dev/models/google_news_monitor_response.py)</code> -- successful Google News monitoring response

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[MonitorGoogleNewsErrorBody](cloro_dev/errors/monitor_google_news_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def monitor_meta_ai(body: MetaAiMonitorRequest | MetaAiMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> MetaAiMonitorResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract the answer, sources and citation pills from Meta AI (meta.ai, logged out) for a prompt, in the country you select.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.monitor_meta_ai(
        MetaAiMonitorRequest(prompt="some example string", country=CountryCode7.AD)
    )
    # TODO: Handle 'response' of type MetaAiMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorMetaAiErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.monitor_meta_ai(
        MetaAiMonitorRequest(prompt="some example string", country=CountryCode7.AD)
    )
    # TODO: Handle 'response' of type MetaAiMonitorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MonitorMetaAiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MetaAiMonitorRequest](cloro_dev/models/meta_ai_monitor_request.py) \| [MetaAiMonitorRequestDict](cloro_dev/models/meta_ai_monitor_request.py)</code> | Request parameters for monitoring Meta AI responses |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MetaAiMonitorResponse](cloro_dev/models/meta_ai_monitor_response.py)</code> -- successful Meta AI monitoring response

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[MonitorMetaAiErrorBody](cloro_dev/errors/monitor_meta_ai_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[ConcurrentLimitError](cloro_dev/models/concurrent_limit_error.py)</code> |
| 499 | <code>[CanceledError](cloro_dev/models/canceled_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resolve_google_goto(body: V1MonitorGoogleGotoRequest | V1MonitorGoogleGotoRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Webhook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resolve one Google redirect link to its destination URL. Send the `redirectLink` that ships beside a link on a [Google Search](/api-reference/endpoint/monitor-google), [Google News](/api-reference/endpoint/monitor-google-news), or [AI Mode](/api-reference/endpoint/monitor-aimode) response, and the response gives you the URL it points to.

Costs 0 credits for paying customers (an active subscription or bought credits), with no sync surcharge. Each request resolves one link. If the link does not resolve, the call returns `502`, and you can retry it later.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.monitor.resolve_google_goto(V1MonitorGoogleGotoRequest(url="https://example.com"))
    # TODO: Handle 'response' of type Webhook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResolveGoogleGotoErrorBody
```

**Async**

```python
try:
    response = await async_client.monitor.resolve_google_goto(V1MonitorGoogleGotoRequest(url="https://example.com"))
    # TODO: Handle 'response' of type Webhook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResolveGoogleGotoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1MonitorGoogleGotoRequest](cloro_dev/models/v1_monitor_google_goto_request.py) \| [V1MonitorGoogleGotoRequestDict](cloro_dev/models/v1_monitor_google_goto_request.py)</code> | The Google redirect link to resolve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Webhook](cloro_dev/models/webhook.py)</code> -- The destination the redirect link points to

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[ResolveGoogleGotoErrorBody](cloro_dev/errors/resolve_google_goto_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RateLimitError](cloro_dev/models/rate_limit_error.py)</code> |
| 401 | <code>[ForbiddenError](cloro_dev/models/forbidden_error.py)</code> |
| 403 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[RateLimitError1](cloro_dev/models/rate_limit_error1.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| 502 | <code>[NotFoundError](cloro_dev/models/not_found_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## States

> Source: [States](cloro_dev/apis/states.py)

<details>
<summary><code>def get_states(country: str, *, request_options: RequestOptionsOrDict | None = None) -> list[V1StatesResponse]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of US states supported for state-level geo-targeting. Only US is currently supported — other country values return an empty array.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.states.get_states("US")
    # TODO: Handle 'response' of type list[V1StatesResponse]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStatesErrorBody
```

**Async**

```python
try:
    response = await async_client.states.get_states("US")
    # TODO: Handle 'response' of type list[V1StatesResponse]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>country</code> | <code>str</code> | ISO 3166-1 alpha-2 country code. Only "US" returns results. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](cloro_dev/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[V1StatesResponse](cloro_dev/models/v1_states_response.py)&#93;</code> -- List of supported states

**OnError**: <code>[ApiError](cloro_dev/core/exceptions.py)&#91;[GetStatesErrorBody](cloro_dev/errors/get_states_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationError](cloro_dev/models/validation_error.py)</code> |
| 401 | <code>[InternalError](cloro_dev/models/internal_error.py)</code> |
| 429 | <code>[AuthenticationError](cloro_dev/models/authentication_error.py)</code> |
| 500 | <code>[IdempotencyConflictError](cloro_dev/models/idempotency_conflict_error.py)</code> |
| anything unmapped | <code>[RawError](cloro_dev/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

