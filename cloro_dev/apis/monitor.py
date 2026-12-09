from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_google_product_error import GetGoogleProductErrorBody, get_google_product_error_mapper
from ..errors.monitor_ai_mode_error import MonitorAiModeErrorBody, monitor_ai_mode_error_mapper
from ..errors.monitor_bing_ai_mode_error import MonitorBingAiModeErrorBody, monitor_bing_ai_mode_error_mapper
from ..errors.monitor_bing_error import MonitorBingErrorBody, monitor_bing_error_mapper
from ..errors.monitor_chatgpt_error import MonitorChatgptErrorBody, monitor_chatgpt_error_mapper
from ..errors.monitor_gemini_error import MonitorGeminiErrorBody, monitor_gemini_error_mapper
from ..errors.monitor_google_error import MonitorGoogleErrorBody, monitor_google_error_mapper
from ..errors.monitor_google_news_error import MonitorGoogleNewsErrorBody, monitor_google_news_error_mapper
from ..errors.monitor_meta_ai_error import MonitorMetaAiErrorBody, monitor_meta_ai_error_mapper
from ..errors.resolve_google_goto_error import ResolveGoogleGotoErrorBody, resolve_google_goto_error_mapper
from ..models.ai_mode_monitor_response import AiModeMonitorResponse
from ..models.bing_ai_mode_monitor_request import BingAiModeMonitorRequest, BingAiModeMonitorRequestDict
from ..models.bing_ai_mode_monitor_response import BingAiModeMonitorResponse
from ..models.bing_monitor_request import BingMonitorRequest, BingMonitorRequestDict
from ..models.bing_monitor_response import BingMonitorResponse
from ..models.chat_gpt_monitor_request import ChatGptMonitorRequest, ChatGptMonitorRequestDict
from ..models.chat_gpt_monitor_response import ChatGptMonitorResponse
from ..models.gemini_monitor_request import GeminiMonitorRequest, GeminiMonitorRequestDict
from ..models.gemini_monitor_response import GeminiMonitorResponse
from ..models.google_monitor_response import GoogleMonitorResponse
from ..models.google_news_monitor_response import GoogleNewsMonitorResponse
from ..models.google_product_request import GoogleProductRequest, GoogleProductRequestDict
from ..models.google_product_response import GoogleProductResponse
from ..models.meta_ai_monitor_request import MetaAiMonitorRequest, MetaAiMonitorRequestDict
from ..models.meta_ai_monitor_response import MetaAiMonitorResponse
from ..models.v1_monitor_aimode_request import V1MonitorAimodeRequest, V1MonitorAimodeRequestDict
from ..models.v1_monitor_google_goto_request import V1MonitorGoogleGotoRequest, V1MonitorGoogleGotoRequestDict
from ..models.v1_monitor_google_news_request import V1MonitorGoogleNewsRequest, V1MonitorGoogleNewsRequestDict
from ..models.v1_monitor_google_request import V1MonitorGoogleRequest, V1MonitorGoogleRequestDict
from ..models.webhook import Webhook
from ..server.server import Server


class Monitor:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MonitorWithRawResponse(client, server, auth)

    def get_google_product(
        self,
        body: GoogleProductRequest | GoogleProductRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GoogleProductResponse:
        """Return the product panel that a Google Search or Google AI Mode product opens: merchant offers, description,
        specifications, reviews, images and related products. Send the ``productResultToken`` from a Google Search
        ``result.shoppingCards`` card or ``result.aioverview.inlineProducts`` entry, or from a Google AI Mode
        ``result.shoppingCards`` or ``result.inlineProducts`` entry.

        Costs 1 credit, plus the 2-credit sync surcharge, and only when the request succeeds. A token expires five
        minutes after the scrape that issued it. If you send the request async, set a high ``priority``, so that the
        token does not expire in the queue.

        Args:
            body: The token from a Google Search shopping card
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The product panel for the token

        Raises:
            ApiError: Bad Request - Invalid parameters Unauthorized - Invalid or missing API key Forbidden -
                Insufficient credits or access denied Not Found - The token is not recognized
                (``error.details.errorType``: ``productResultTokenUnknown``) Gone - The token has expired
                (``error.details.errorType``: ``productResultTokenExpired``). Scrape again for a new token. Too Many
                Requests Client Closed Request - Request was canceled Internal Server Error Bad Gateway - Google
                returned no product data, or a layout cloro cannot parse ``error`` is ``RateLimitError | ForbiddenError
                | InternalError | ValidationError | ConcurrentLimitError | CanceledError | IdempotencyConflictError |
                NotFoundError | RawError``."""
        return unwrap(self._with_raw_response.get_google_product(body, request_options=request_options))

    def monitor_ai_mode(
        self,
        body: V1MonitorAimodeRequest | V1MonitorAimodeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AiModeMonitorResponse:
        """Extract structured data from AI Mode about your brand, products, or any topic across various regions

        Args:
            body: Request parameters for monitoring AI Mode responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful AI Mode monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(self._with_raw_response.monitor_ai_mode(body, request_options=request_options))

    def monitor_bing(
        self, body: BingMonitorRequest | BingMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> BingMonitorResponse:
        """Extract the organic results, the ads and the AI Overview (Bing's AI summary) from a Bing results page
        (bing.com/search), in the country you select. This is not Bing AI Mode: for the AI answer page at
        bing.com/copilotsearch, use ``POST /v1/monitor/bing/aimode``.

        Args:
            body: Request parameters for monitoring Bing search results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Bing Search monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(self._with_raw_response.monitor_bing(body, request_options=request_options))

    def monitor_bing_ai_mode(
        self,
        body: BingAiModeMonitorRequest | BingAiModeMonitorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BingAiModeMonitorResponse:
        """Extract the answer, sources, citation pills, places and ads from Bing AI Mode (bing.com/copilotsearch) for a
        prompt, in the country you select.

        Args:
            body: Request parameters for monitoring Bing AI Mode responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Bing AI Mode monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(self._with_raw_response.monitor_bing_ai_mode(body, request_options=request_options))

    def monitor_chatgpt(
        self,
        body: ChatGptMonitorRequest | ChatGptMonitorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ChatGptMonitorResponse:
        """Extract structured data from ChatGPT — answer text, cited sources, shopping cards, brand entities, and ads —
        for any prompt across supported regions

        Args:
            body: Request parameters for monitoring ChatGPT responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful ChatGPT monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(self._with_raw_response.monitor_chatgpt(body, request_options=request_options))

    def monitor_gemini(
        self,
        body: GeminiMonitorRequest | GeminiMonitorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GeminiMonitorResponse:
        """Extract structured data from Google Gemini — generated answer text and cited sources for any prompt, with
        Markdown and HTML export formats

        Args:
            body: Request parameters for monitoring Gemini responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Gemini monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(self._with_raw_response.monitor_gemini(body, request_options=request_options))

    def monitor_google(
        self,
        body: V1MonitorGoogleRequest | V1MonitorGoogleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GoogleMonitorResponse:
        """Extract structured data from Google Search including organic results, People Also Ask, related searches, and
        optional AI Overview

        Args:
            body: Request parameters for monitoring Google search results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Google monitoring response

        Raises:
            ApiError: Bad Request - Invalid parameters Unauthorized - Invalid or missing API key Forbidden -
                Insufficient credits Too Many Requests Client Closed Request - Request was canceled Internal Server
                Error ``error`` is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError |
                CanceledError | IdempotencyConflictError | RawError``."""
        return unwrap(self._with_raw_response.monitor_google(body, request_options=request_options))

    def monitor_google_news(
        self,
        body: V1MonitorGoogleNewsRequest | V1MonitorGoogleNewsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GoogleNewsMonitorResponse:
        """Extract structured news articles from Google News including titles, links, snippets, sources, dates, and
        thumbnails

        Args:
            body: Request parameters for monitoring Google News results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Google News monitoring response

        Raises:
            ApiError: Bad Request - Invalid parameters Unauthorized - Invalid or missing API key Forbidden -
                Insufficient credits Too Many Requests Client Closed Request - Request was canceled Internal Server
                Error ``error`` is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError |
                CanceledError | IdempotencyConflictError | RawError``."""
        return unwrap(self._with_raw_response.monitor_google_news(body, request_options=request_options))

    def monitor_meta_ai(
        self,
        body: MetaAiMonitorRequest | MetaAiMonitorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MetaAiMonitorResponse:
        """Extract the answer, sources and citation pills from Meta AI (meta.ai, logged out) for a prompt, in the
        country you select.

        Args:
            body: Request parameters for monitoring Meta AI responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Meta AI monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(self._with_raw_response.monitor_meta_ai(body, request_options=request_options))

    def resolve_google_goto(
        self,
        body: V1MonitorGoogleGotoRequest | V1MonitorGoogleGotoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Webhook:
        """Resolve one Google redirect link to its destination URL. Send the ``redirectLink`` that ships beside a link
        on a `Google Search </api-reference/endpoint/monitor-google>`__, `Google News
        </api-reference/endpoint/monitor-google-news>`__, or `AI Mode </api-reference/endpoint/monitor-aimode>`__
        response, and the response gives you the URL it points to.

        Costs 0 credits for paying customers (an active subscription or bought credits), with no sync surcharge. Each
        request resolves one link. If the link does not resolve, the call returns ``502``, and you can retry it later.

        Args:
            body: The Google redirect link to resolve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The destination the redirect link points to

        Raises:
            ApiError: Bad Request - The url is missing, malformed, or is not a google.com /goto or /url link
                Unauthorized - Invalid or missing API key Forbidden - Insufficient credits Too Many Requests Internal
                Server Error Bad Gateway - The link did not resolve. Retry later. ``error`` is ``RateLimitError |
                ForbiddenError | InternalError | RateLimitError1 | IdempotencyConflictError | NotFoundError |
                RawError``."""
        return unwrap(self._with_raw_response.resolve_google_goto(body, request_options=request_options))

    @property
    def with_raw_response(self) -> MonitorWithRawResponse:
        return self._with_raw_response


class AsyncMonitor:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMonitorWithRawResponse(client, server, auth)

    async def get_google_product(
        self,
        body: GoogleProductRequest | GoogleProductRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GoogleProductResponse:
        """Return the product panel that a Google Search or Google AI Mode product opens: merchant offers, description,
        specifications, reviews, images and related products. Send the ``productResultToken`` from a Google Search
        ``result.shoppingCards`` card or ``result.aioverview.inlineProducts`` entry, or from a Google AI Mode
        ``result.shoppingCards`` or ``result.inlineProducts`` entry.

        Costs 1 credit, plus the 2-credit sync surcharge, and only when the request succeeds. A token expires five
        minutes after the scrape that issued it. If you send the request async, set a high ``priority``, so that the
        token does not expire in the queue.

        Args:
            body: The token from a Google Search shopping card
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The product panel for the token

        Raises:
            ApiError: Bad Request - Invalid parameters Unauthorized - Invalid or missing API key Forbidden -
                Insufficient credits or access denied Not Found - The token is not recognized
                (``error.details.errorType``: ``productResultTokenUnknown``) Gone - The token has expired
                (``error.details.errorType``: ``productResultTokenExpired``). Scrape again for a new token. Too Many
                Requests Client Closed Request - Request was canceled Internal Server Error Bad Gateway - Google
                returned no product data, or a layout cloro cannot parse ``error`` is ``RateLimitError | ForbiddenError
                | InternalError | ValidationError | ConcurrentLimitError | CanceledError | IdempotencyConflictError |
                NotFoundError | RawError``."""
        return unwrap(await self._with_raw_response.get_google_product(body, request_options=request_options))

    async def monitor_ai_mode(
        self,
        body: V1MonitorAimodeRequest | V1MonitorAimodeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AiModeMonitorResponse:
        """Extract structured data from AI Mode about your brand, products, or any topic across various regions

        Args:
            body: Request parameters for monitoring AI Mode responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful AI Mode monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(await self._with_raw_response.monitor_ai_mode(body, request_options=request_options))

    async def monitor_bing(
        self,
        body: BingMonitorRequest | BingMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BingMonitorResponse:
        """Extract the organic results, the ads and the AI Overview (Bing's AI summary) from a Bing results page
        (bing.com/search), in the country you select. This is not Bing AI Mode: for the AI answer page at
        bing.com/copilotsearch, use ``POST /v1/monitor/bing/aimode``.

        Args:
            body: Request parameters for monitoring Bing search results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Bing Search monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(await self._with_raw_response.monitor_bing(body, request_options=request_options))

    async def monitor_bing_ai_mode(
        self,
        body: BingAiModeMonitorRequest | BingAiModeMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BingAiModeMonitorResponse:
        """Extract the answer, sources, citation pills, places and ads from Bing AI Mode (bing.com/copilotsearch) for a
        prompt, in the country you select.

        Args:
            body: Request parameters for monitoring Bing AI Mode responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Bing AI Mode monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(await self._with_raw_response.monitor_bing_ai_mode(body, request_options=request_options))

    async def monitor_chatgpt(
        self,
        body: ChatGptMonitorRequest | ChatGptMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ChatGptMonitorResponse:
        """Extract structured data from ChatGPT — answer text, cited sources, shopping cards, brand entities, and ads —
        for any prompt across supported regions

        Args:
            body: Request parameters for monitoring ChatGPT responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful ChatGPT monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(await self._with_raw_response.monitor_chatgpt(body, request_options=request_options))

    async def monitor_gemini(
        self,
        body: GeminiMonitorRequest | GeminiMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GeminiMonitorResponse:
        """Extract structured data from Google Gemini — generated answer text and cited sources for any prompt, with
        Markdown and HTML export formats

        Args:
            body: Request parameters for monitoring Gemini responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Gemini monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(await self._with_raw_response.monitor_gemini(body, request_options=request_options))

    async def monitor_google(
        self,
        body: V1MonitorGoogleRequest | V1MonitorGoogleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GoogleMonitorResponse:
        """Extract structured data from Google Search including organic results, People Also Ask, related searches, and
        optional AI Overview

        Args:
            body: Request parameters for monitoring Google search results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Google monitoring response

        Raises:
            ApiError: Bad Request - Invalid parameters Unauthorized - Invalid or missing API key Forbidden -
                Insufficient credits Too Many Requests Client Closed Request - Request was canceled Internal Server
                Error ``error`` is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError |
                CanceledError | IdempotencyConflictError | RawError``."""
        return unwrap(await self._with_raw_response.monitor_google(body, request_options=request_options))

    async def monitor_google_news(
        self,
        body: V1MonitorGoogleNewsRequest | V1MonitorGoogleNewsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GoogleNewsMonitorResponse:
        """Extract structured news articles from Google News including titles, links, snippets, sources, dates, and
        thumbnails

        Args:
            body: Request parameters for monitoring Google News results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Google News monitoring response

        Raises:
            ApiError: Bad Request - Invalid parameters Unauthorized - Invalid or missing API key Forbidden -
                Insufficient credits Too Many Requests Client Closed Request - Request was canceled Internal Server
                Error ``error`` is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError |
                CanceledError | IdempotencyConflictError | RawError``."""
        return unwrap(await self._with_raw_response.monitor_google_news(body, request_options=request_options))

    async def monitor_meta_ai(
        self,
        body: MetaAiMonitorRequest | MetaAiMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MetaAiMonitorResponse:
        """Extract the answer, sources and citation pills from Meta AI (meta.ai, logged out) for a prompt, in the
        country you select.

        Args:
            body: Request parameters for monitoring Meta AI responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            successful Meta AI monitoring response

        Raises:
            ApiError: Bad Request - Validation error Unauthorized - Authentication error Forbidden - Insufficient
                credits Too Many Requests Client Closed Request - Request was canceled Internal Server Error ``error``
                is ``RateLimitError | ForbiddenError | InternalError | ConcurrentLimitError | CanceledError |
                IdempotencyConflictError | RawError``."""
        return unwrap(await self._with_raw_response.monitor_meta_ai(body, request_options=request_options))

    async def resolve_google_goto(
        self,
        body: V1MonitorGoogleGotoRequest | V1MonitorGoogleGotoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Webhook:
        """Resolve one Google redirect link to its destination URL. Send the ``redirectLink`` that ships beside a link
        on a `Google Search </api-reference/endpoint/monitor-google>`__, `Google News
        </api-reference/endpoint/monitor-google-news>`__, or `AI Mode </api-reference/endpoint/monitor-aimode>`__
        response, and the response gives you the URL it points to.

        Costs 0 credits for paying customers (an active subscription or bought credits), with no sync surcharge. Each
        request resolves one link. If the link does not resolve, the call returns ``502``, and you can retry it later.

        Args:
            body: The Google redirect link to resolve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The destination the redirect link points to

        Raises:
            ApiError: Bad Request - The url is missing, malformed, or is not a google.com /goto or /url link
                Unauthorized - Invalid or missing API key Forbidden - Insufficient credits Too Many Requests Internal
                Server Error Bad Gateway - The link did not resolve. Retry later. ``error`` is ``RateLimitError |
                ForbiddenError | InternalError | RateLimitError1 | IdempotencyConflictError | NotFoundError |
                RawError``."""
        return unwrap(await self._with_raw_response.resolve_google_goto(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMonitorWithRawResponse:
        return self._with_raw_response


class MonitorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_google_product(
        self,
        body: GoogleProductRequest | GoogleProductRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GoogleProductResponse, GetGoogleProductErrorBody]:
        """Return the product panel that a Google Search or Google AI Mode product opens: merchant offers, description,
        specifications, reviews, images and related products. Send the ``productResultToken`` from a Google Search
        ``result.shoppingCards`` card or ``result.aioverview.inlineProducts`` entry, or from a Google AI Mode
        ``result.shoppingCards`` or ``result.inlineProducts`` entry.

        Costs 1 credit, plus the 2-credit sync surcharge, and only when the request succeeds. A token expires five
        minutes after the scrape that issued it. If you send the request async, set a high ``priority``, so that the
        token does not expire in the queue.

        Args:
            body: The token from a Google Search shopping card
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/google/product"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GoogleProductRequest | GoogleProductRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[GoogleProductResponse],
            error_mapper=get_google_product_error_mapper,
            request_options=request_options,
        )

    def monitor_ai_mode(
        self,
        body: V1MonitorAimodeRequest | V1MonitorAimodeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AiModeMonitorResponse, MonitorAiModeErrorBody]:
        """Extract structured data from AI Mode about your brand, products, or any topic across various regions

        Args:
            body: Request parameters for monitoring AI Mode responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/aimode"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1MonitorAimodeRequest | V1MonitorAimodeRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[AiModeMonitorResponse],
            error_mapper=monitor_ai_mode_error_mapper,
            request_options=request_options,
        )

    def monitor_bing(
        self, body: BingMonitorRequest | BingMonitorRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BingMonitorResponse, MonitorBingErrorBody]:
        """Extract the organic results, the ads and the AI Overview (Bing's AI summary) from a Bing results page
        (bing.com/search), in the country you select. This is not Bing AI Mode: for the AI answer page at
        bing.com/copilotsearch, use ``POST /v1/monitor/bing/aimode``.

        Args:
            body: Request parameters for monitoring Bing search results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/bing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BingMonitorRequest | BingMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[BingMonitorResponse],
            error_mapper=monitor_bing_error_mapper,
            request_options=request_options,
        )

    def monitor_bing_ai_mode(
        self,
        body: BingAiModeMonitorRequest | BingAiModeMonitorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BingAiModeMonitorResponse, MonitorBingAiModeErrorBody]:
        """Extract the answer, sources, citation pills, places and ads from Bing AI Mode (bing.com/copilotsearch) for a
        prompt, in the country you select.

        Args:
            body: Request parameters for monitoring Bing AI Mode responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/bing/aimode"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BingAiModeMonitorRequest | BingAiModeMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[BingAiModeMonitorResponse],
            error_mapper=monitor_bing_ai_mode_error_mapper,
            request_options=request_options,
        )

    def monitor_chatgpt(
        self,
        body: ChatGptMonitorRequest | ChatGptMonitorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ChatGptMonitorResponse, MonitorChatgptErrorBody]:
        """Extract structured data from ChatGPT — answer text, cited sources, shopping cards, brand entities, and ads —
        for any prompt across supported regions

        Args:
            body: Request parameters for monitoring ChatGPT responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/chatgpt"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ChatGptMonitorRequest | ChatGptMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ChatGptMonitorResponse],
            error_mapper=monitor_chatgpt_error_mapper,
            request_options=request_options,
        )

    def monitor_gemini(
        self,
        body: GeminiMonitorRequest | GeminiMonitorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GeminiMonitorResponse, MonitorGeminiErrorBody]:
        """Extract structured data from Google Gemini — generated answer text and cited sources for any prompt, with
        Markdown and HTML export formats

        Args:
            body: Request parameters for monitoring Gemini responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/gemini"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GeminiMonitorRequest | GeminiMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[GeminiMonitorResponse],
            error_mapper=monitor_gemini_error_mapper,
            request_options=request_options,
        )

    def monitor_google(
        self,
        body: V1MonitorGoogleRequest | V1MonitorGoogleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GoogleMonitorResponse, MonitorGoogleErrorBody]:
        """Extract structured data from Google Search including organic results, People Also Ask, related searches, and
        optional AI Overview

        Args:
            body: Request parameters for monitoring Google search results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/google"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1MonitorGoogleRequest | V1MonitorGoogleRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[GoogleMonitorResponse],
            error_mapper=monitor_google_error_mapper,
            request_options=request_options,
        )

    def monitor_google_news(
        self,
        body: V1MonitorGoogleNewsRequest | V1MonitorGoogleNewsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GoogleNewsMonitorResponse, MonitorGoogleNewsErrorBody]:
        """Extract structured news articles from Google News including titles, links, snippets, sources, dates, and
        thumbnails

        Args:
            body: Request parameters for monitoring Google News results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/google/news"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1MonitorGoogleNewsRequest | V1MonitorGoogleNewsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[GoogleNewsMonitorResponse],
            error_mapper=monitor_google_news_error_mapper,
            request_options=request_options,
        )

    def monitor_meta_ai(
        self,
        body: MetaAiMonitorRequest | MetaAiMonitorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MetaAiMonitorResponse, MonitorMetaAiErrorBody]:
        """Extract the answer, sources and citation pills from Meta AI (meta.ai, logged out) for a prompt, in the
        country you select.

        Args:
            body: Request parameters for monitoring Meta AI responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/meta-ai"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetaAiMonitorRequest | MetaAiMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[MetaAiMonitorResponse],
            error_mapper=monitor_meta_ai_error_mapper,
            request_options=request_options,
        )

    def resolve_google_goto(
        self,
        body: V1MonitorGoogleGotoRequest | V1MonitorGoogleGotoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Webhook, ResolveGoogleGotoErrorBody]:
        """Resolve one Google redirect link to its destination URL. Send the ``redirectLink`` that ships beside a link
        on a `Google Search </api-reference/endpoint/monitor-google>`__, `Google News
        </api-reference/endpoint/monitor-google-news>`__, or `AI Mode </api-reference/endpoint/monitor-aimode>`__
        response, and the response gives you the URL it points to.

        Costs 0 credits for paying customers (an active subscription or bought credits), with no sync surcharge. Each
        request resolves one link. If the link does not resolve, the call returns ``502``, and you can retry it later.

        Args:
            body: The Google redirect link to resolve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/google/goto"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1MonitorGoogleGotoRequest | V1MonitorGoogleGotoRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Webhook],
            error_mapper=resolve_google_goto_error_mapper,
            request_options=request_options,
        )


class AsyncMonitorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_google_product(
        self,
        body: GoogleProductRequest | GoogleProductRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GoogleProductResponse, GetGoogleProductErrorBody]:
        """Return the product panel that a Google Search or Google AI Mode product opens: merchant offers, description,
        specifications, reviews, images and related products. Send the ``productResultToken`` from a Google Search
        ``result.shoppingCards`` card or ``result.aioverview.inlineProducts`` entry, or from a Google AI Mode
        ``result.shoppingCards`` or ``result.inlineProducts`` entry.

        Costs 1 credit, plus the 2-credit sync surcharge, and only when the request succeeds. A token expires five
        minutes after the scrape that issued it. If you send the request async, set a high ``priority``, so that the
        token does not expire in the queue.

        Args:
            body: The token from a Google Search shopping card
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/google/product"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GoogleProductRequest | GoogleProductRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[GoogleProductResponse],
            error_mapper=get_google_product_error_mapper,
            request_options=request_options,
        )

    async def monitor_ai_mode(
        self,
        body: V1MonitorAimodeRequest | V1MonitorAimodeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AiModeMonitorResponse, MonitorAiModeErrorBody]:
        """Extract structured data from AI Mode about your brand, products, or any topic across various regions

        Args:
            body: Request parameters for monitoring AI Mode responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/aimode"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1MonitorAimodeRequest | V1MonitorAimodeRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[AiModeMonitorResponse],
            error_mapper=monitor_ai_mode_error_mapper,
            request_options=request_options,
        )

    async def monitor_bing(
        self,
        body: BingMonitorRequest | BingMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BingMonitorResponse, MonitorBingErrorBody]:
        """Extract the organic results, the ads and the AI Overview (Bing's AI summary) from a Bing results page
        (bing.com/search), in the country you select. This is not Bing AI Mode: for the AI answer page at
        bing.com/copilotsearch, use ``POST /v1/monitor/bing/aimode``.

        Args:
            body: Request parameters for monitoring Bing search results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/bing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BingMonitorRequest | BingMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[BingMonitorResponse],
            error_mapper=monitor_bing_error_mapper,
            request_options=request_options,
        )

    async def monitor_bing_ai_mode(
        self,
        body: BingAiModeMonitorRequest | BingAiModeMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BingAiModeMonitorResponse, MonitorBingAiModeErrorBody]:
        """Extract the answer, sources, citation pills, places and ads from Bing AI Mode (bing.com/copilotsearch) for a
        prompt, in the country you select.

        Args:
            body: Request parameters for monitoring Bing AI Mode responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/bing/aimode"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BingAiModeMonitorRequest | BingAiModeMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[BingAiModeMonitorResponse],
            error_mapper=monitor_bing_ai_mode_error_mapper,
            request_options=request_options,
        )

    async def monitor_chatgpt(
        self,
        body: ChatGptMonitorRequest | ChatGptMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ChatGptMonitorResponse, MonitorChatgptErrorBody]:
        """Extract structured data from ChatGPT — answer text, cited sources, shopping cards, brand entities, and ads —
        for any prompt across supported regions

        Args:
            body: Request parameters for monitoring ChatGPT responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/chatgpt"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ChatGptMonitorRequest | ChatGptMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ChatGptMonitorResponse],
            error_mapper=monitor_chatgpt_error_mapper,
            request_options=request_options,
        )

    async def monitor_gemini(
        self,
        body: GeminiMonitorRequest | GeminiMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GeminiMonitorResponse, MonitorGeminiErrorBody]:
        """Extract structured data from Google Gemini — generated answer text and cited sources for any prompt, with
        Markdown and HTML export formats

        Args:
            body: Request parameters for monitoring Gemini responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/gemini"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GeminiMonitorRequest | GeminiMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[GeminiMonitorResponse],
            error_mapper=monitor_gemini_error_mapper,
            request_options=request_options,
        )

    async def monitor_google(
        self,
        body: V1MonitorGoogleRequest | V1MonitorGoogleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GoogleMonitorResponse, MonitorGoogleErrorBody]:
        """Extract structured data from Google Search including organic results, People Also Ask, related searches, and
        optional AI Overview

        Args:
            body: Request parameters for monitoring Google search results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/google"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1MonitorGoogleRequest | V1MonitorGoogleRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[GoogleMonitorResponse],
            error_mapper=monitor_google_error_mapper,
            request_options=request_options,
        )

    async def monitor_google_news(
        self,
        body: V1MonitorGoogleNewsRequest | V1MonitorGoogleNewsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GoogleNewsMonitorResponse, MonitorGoogleNewsErrorBody]:
        """Extract structured news articles from Google News including titles, links, snippets, sources, dates, and
        thumbnails

        Args:
            body: Request parameters for monitoring Google News results
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/google/news"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1MonitorGoogleNewsRequest | V1MonitorGoogleNewsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[GoogleNewsMonitorResponse],
            error_mapper=monitor_google_news_error_mapper,
            request_options=request_options,
        )

    async def monitor_meta_ai(
        self,
        body: MetaAiMonitorRequest | MetaAiMonitorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MetaAiMonitorResponse, MonitorMetaAiErrorBody]:
        """Extract the answer, sources and citation pills from Meta AI (meta.ai, logged out) for a prompt, in the
        country you select.

        Args:
            body: Request parameters for monitoring Meta AI responses
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/meta-ai"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetaAiMonitorRequest | MetaAiMonitorRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[MetaAiMonitorResponse],
            error_mapper=monitor_meta_ai_error_mapper,
            request_options=request_options,
        )

    async def resolve_google_goto(
        self,
        body: V1MonitorGoogleGotoRequest | V1MonitorGoogleGotoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Webhook, ResolveGoogleGotoErrorBody]:
        """Resolve one Google redirect link to its destination URL. Send the ``redirectLink`` that ships beside a link
        on a `Google Search </api-reference/endpoint/monitor-google>`__, `Google News
        </api-reference/endpoint/monitor-google-news>`__, or `AI Mode </api-reference/endpoint/monitor-aimode>`__
        response, and the response gives you the URL it points to.

        Costs 0 credits for paying customers (an active subscription or bought credits), with no sync surcharge. Each
        request resolves one link. If the link does not resolve, the call returns ``502``, and you can retry it later.

        Args:
            body: The Google redirect link to resolve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/monitor/google/goto"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1MonitorGoogleGotoRequest | V1MonitorGoogleGotoRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Webhook],
            error_mapper=resolve_google_goto_error_mapper,
            request_options=request_options,
        )
