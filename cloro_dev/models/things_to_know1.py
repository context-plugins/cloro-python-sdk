from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .facet import Facet, FacetDict


class ThingsToKnow1(SdkBaseModel):
    facets: list[Facet]
    """The facets of the block, in order"""


class ThingsToKnow1Dict(TypedDict):
    facets: list[FacetDict]
