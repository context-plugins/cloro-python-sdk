from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.country_code6 import CountryCode6OrStr
from .enums.state_parameter import StateParameterOrStr
from .include_bing_ai_mode_monitor_request import IncludeBingAiModeMonitorRequest, IncludeBingAiModeMonitorRequestDict


class BingAiModeMonitorRequest(SdkBaseModel):
    prompt: str
    """The prompt to send to Bing AI Mode. Bing puts the prompt in the page URL, so the limit is 3,500 characters after
    URL encoding. A letter, digit or space counts as 1, most punctuation as 3, an accented or Cyrillic letter as 6, and
    a Chinese, Japanese or Korean character as 9. Thus a CJK prompt can have a maximum of 388 characters. A longer
    prompt returns a 400 error: "Prompt is too long (max 3,500 characters, fewer for non-Latin scripts)". The prompt
    cannot contain ``site:`` or ``url:`` in any letter case, even inside a word such as ``composite:`` or ``Website:``,
    because Bing AI Mode reads them as search operators and does not answer. Such a prompt returns a 400 error: "Prompt
    cannot contain "site:" or "url:", which Bing AI Mode reads as search operators and does not answer. A space before
    the colon ("site :") avoids it."
    """

    country: CountryCode6OrStr
    state: Optional[StateParameterOrStr] = UNSET
    include: Optional[IncludeBingAiModeMonitorRequest] = UNSET


class BingAiModeMonitorRequestDict(TypedDict):
    prompt: str
    country: CountryCode6OrStr
    state: NotRequired[StateParameterOrStr]
    include: NotRequired[IncludeBingAiModeMonitorRequestDict]
