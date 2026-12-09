from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .answer_facet import AnswerFacet, AnswerFacetDict


class Facet(SdkBaseModel):
    label: str
    """The facet's label, as shown"""

    question: Optional[str] = UNSET
    """The line under the label, as shown. Usually a question, sometimes a phrase or a list (e.g. "Leatherback sea
    turtle, +9 more"). Absent when Google shows none."""

    search_link: Optional[str] = Field(default=UNSET, alias="searchLink")
    """The Google search for the question, as Google links it. Absent when Google links none."""

    answer: Optional[AnswerFacet] = UNSET


class FacetDict(TypedDict):
    label: str
    question: NotRequired[str]
    search_link: NotRequired[str]
    answer: NotRequired[AnswerFacetDict]
