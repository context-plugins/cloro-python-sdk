from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .post import Post, PostDict


class LatestPostsVariantYhkgts(SdkBaseModel):
    title: Optional[str] = UNSET
    """Heading of the block as shown ("Latest posts from Barack Obama"), when it has one"""

    expanded: bool
    """``true`` if the block is open on the page. ``false`` when it is in a closed section that the user opens with a
    tap."""

    posts: list[Post]
    """The posts, in page order"""


class LatestPostsVariantYhkgtsDict(TypedDict):
    title: NotRequired[str]
    expanded: bool
    posts: list[PostDict]
