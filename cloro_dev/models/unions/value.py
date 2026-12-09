from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Value: TypeAlias = Annotated[str | bool | Unknown, Field(union_mode="left_to_right")]
"""The value that the option puts in the follow-up prompt. It can differ from ``label``. ``true`` for a checkbox that
stands alone."""

ValueDict: TypeAlias = str | bool
