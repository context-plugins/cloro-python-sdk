from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Aioverview2(SdkBaseModel):
    """Include Google AI Overview in the response. ``true``, ``{}`` and ``{"markdown": false}`` return the AI Overview
    without ``markdown``. Send ``{"markdown": true}`` to also get ``result.aioverview.markdown``. Paid add-on: one flat
    +2 credits covers ``aioverview`` and ``paaAioverview``, alone or together (`pricing
    </guides/providers#google-search-multi-page-pricing>`__)."""

    markdown: bool = False
    """Include AI Overview formatted as markdown in ``result.aioverview.markdown``. Only ``true`` turns it on."""

    expand: bool = False
    """Expand the AI Overview in the ``include.html`` page, as if **Show more** were clicked. Desktop only: on phones,
    Show more opens AI Mode. ``result.aioverview`` holds the full answer with or without the flag."""


class Aioverview2Dict(TypedDict):
    markdown: NotRequired[bool]
    expand: NotRequired[bool]
