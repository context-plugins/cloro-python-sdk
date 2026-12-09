from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Include6(SdkBaseModel):
    """Optional flags for including additional response formats"""

    html: bool = False
    """Include a URL to the full HTML of the page that Bing rendered"""

    markdown: bool = False
    """Include the answer formatted in Markdown in the result. ``result.markdown`` is returned only when this is
    ``true``."""

    ads: bool = False
    """Include the sponsored products and text ads that Bing shows above the answer in ``result.ads``. Paid add-on: +1
    credit, also when Bing shows no ads (`pricing </guides/providers#provider-list-and-base-costs>`__)."""


class Include6Dict(TypedDict):
    html: NotRequired[bool]
    markdown: NotRequired[bool]
    ads: NotRequired[bool]
