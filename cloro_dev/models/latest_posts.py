from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .post import Post, PostDict


class LatestPosts(SdkBaseModel):
    """Posts of Google's "Latest posts from …" block: the recent posts of the social accounts of a person, a team or an
    organization. Every post the page holds is returned. The field is omitted from ``result`` when the SERP has no
    Latest posts block."""

    title: Optional[str] = UNSET
    """Heading of the block as shown ("Latest posts from Barack Obama"), when it has one"""

    expanded: bool
    """``true`` if the block is open on the page. ``false`` when it is in a closed section that the user opens with a
    tap."""

    posts: list[Post]
    """The posts, in page order"""


class LatestPostsDict(TypedDict):
    title: NotRequired[str]
    expanded: bool
    posts: list[PostDict]
