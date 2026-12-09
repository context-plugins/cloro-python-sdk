from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .background import Background, BackgroundDict
from .image_showcase_metadata import ImageShowcaseMetadata, ImageShowcaseMetadataDict
from .showcase_slot import ShowcaseSlot, ShowcaseSlotDict


class ShowcaseMetadataVariantHlobdb(SdkBaseModel):
    image: Optional[ImageShowcaseMetadata] = UNSET
    background: Optional[Background] = UNSET
    slots: Optional[dict[str, ShowcaseSlot]] = UNSET
    """Slot map keyed by slot identifier"""

    debug: Optional[dict[str, Any]] = UNSET
    """Free-form debug metadata; opaque to clients"""


class ShowcaseMetadataVariantHlobdbDict(TypedDict):
    image: NotRequired[ImageShowcaseMetadataDict]
    background: NotRequired[BackgroundDict]
    slots: NotRequired[dict[str, ShowcaseSlotDict]]
    debug: NotRequired[dict[str, Any]]
