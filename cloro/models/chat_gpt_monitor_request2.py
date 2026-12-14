from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.country_code_variant_cyaska import CountryCodeVariantCyaskaOrStr
from .enums.state_parameter import StateParameterOrStr
from .include_chat_gpt_monitor_request2 import IncludeChatGptMonitorRequest2, IncludeChatGptMonitorRequest2Dict
from .unions.prompt import Prompt, PromptDict


class ChatGptMonitorRequest2(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    prompt: Prompt
    """The prompt to send to ChatGPT, or an array of up to 5 prompts for a multi-turn conversation. With an array,
    ChatGPT answers the prompts in order, in the same conversation, and ``result`` is an array with one response for
    each prompt. Each prompt after the first costs +1 credit (`pricing
    </guides/providers#chatgpt-additional-features>`__)."""

    country: CountryCodeVariantCyaskaOrStr
    """Country/region code for localized response, using ISO 3166-1 alpha-2 country codes."""

    include: Optional[IncludeChatGptMonitorRequest2] = UNSET
    """Optional flags for including additional response formats"""

    legacy: bool = False
    """Serve ChatGPT's legacy desktop interface instead of the default mobile-web one. The legacy interface streams the
    answer as an event stream, so ``result.model``, ``result.searchQueries`` and ``result.mapSearchQueries`` are
    populated. ChatGPT shows ads far more often on this interface. Best-effort and temporary: OpenAI controls which
    interface it serves and can retire the legacy one at any time, so a request can still come back in the mobile-web
    shape. Handle both. Defaults to false."""

    disable_web_search: bool = Field(default=False, alias="disableWebSearch")
    """Do not force ChatGPT's web search. cloro returns the answer ChatGPT gives on its own, which uses web search only
    when ChatGPT decides to, so ``result.sources``, ``result.citationPills`` and ``result.searchQueries`` are often
    empty. Defaults to false: web search is forced on every request."""

    state: Optional[StateParameterOrStr] = UNSET
    """State code for sub-country geo-targeting (e.g., "CA"). Only valid with country "US". Paid add-on: +2 credits, on
    top of the base cost and any other add-on (`pricing </guides/providers#state-level-targeting>`__)."""


class ChatGptMonitorRequest2Dict(TypedDict):
    prompt: PromptDict
    country: CountryCodeVariantCyaskaOrStr
    include: NotRequired[IncludeChatGptMonitorRequest2Dict]
    legacy: NotRequired[bool]
    disable_web_search: NotRequired[bool]
    state: NotRequired[StateParameterOrStr]
