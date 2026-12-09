from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item4 import Item4, Item4Dict


class DiscussionsAndForums(SdkBaseModel):
    """Threads from Google's "Discussions and forums" block (Reddit, Quora, Facebook groups and other forums). The field
    is omitted from ``result`` when the SERP has no Discussions and forums block."""

    items: list[Item4]
    """The threads, in page order. Each thread has the answers Google shows when the thread is opened, for open and
    closed threads. Google opens only the first thread. The block's "See more" link is not followed. A post that Google
    also cites in the "What people are saying" block is in both ``peopleAreSaying`` and ``discussionsAndForums``."""


class DiscussionsAndForumsDict(TypedDict):
    items: list[Item4Dict]
