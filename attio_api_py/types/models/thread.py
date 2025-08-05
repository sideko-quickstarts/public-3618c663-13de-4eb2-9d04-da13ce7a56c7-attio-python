import pydantic
import typing

from .comment import Comment
from .thread_id import ThreadId


class Thread(pydantic.BaseModel):
    """
    Thread
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    comments: typing.List[Comment] = pydantic.Field(
        alias="comments",
    )
    """
    An array of comments in the thread, sorted by `created_at`.
    """
    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When the thread was created.
    """
    id: ThreadId = pydantic.Field(
        alias="id",
    )
