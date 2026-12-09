from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..aioverview3 import Aioverview3, Aioverview3Dict

AioverviewInclude5: TypeAlias = Annotated[bool | Aioverview3 | Unknown, Field(union_mode="left_to_right")]
"""Include the AI Overview, Bing's AI summary at the top of the results page, as ``result.aioverview``. ``true``, ``{}``
and ``{"markdown": false}`` return it without ``markdown``. Send ``{"markdown": true}`` to also get
``result.aioverview.markdown``. Paid add-on: +2 credits (`pricing
</guides/providers#provider-list-and-base-costs>`__)."""

AioverviewInclude5Dict: TypeAlias = bool | Aioverview3Dict
