from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.country_code_variant_cyaska import CountryCodeVariantCyaskaOrStr
from .enums.state_parameter import StateParameterOrStr
from .include_variant_opbiwa import IncludeVariantOpbiwa, IncludeVariantOpbiwaDict


class PerplexityMonitorRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    prompt: str
    """The prompt to send to Perplexity"""

    country: CountryCodeVariantCyaskaOrStr
    """Country/region code for localized response, using ISO 3166-1 alpha-2 country codes."""

    include: Optional[IncludeVariantOpbiwa] = UNSET
    """Optional flags for including additional response formats"""

    state: Optional[StateParameterOrStr] = UNSET
    """State code for sub-country geo-targeting (e.g., "CA"). Only valid with country "US". Paid add-on: +2 credits, on
    top of the base cost and any other add-on (`pricing </guides/providers#state-level-targeting>`__)."""


class PerplexityMonitorRequestDict(TypedDict):
    prompt: str
    country: CountryCodeVariantCyaskaOrStr
    include: NotRequired[IncludeVariantOpbiwaDict]
    state: NotRequired[StateParameterOrStr]
