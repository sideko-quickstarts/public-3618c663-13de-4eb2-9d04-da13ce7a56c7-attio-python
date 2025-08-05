import pydantic
import typing

from .comment_author import CommentAuthor
from .comment_entry import CommentEntry
from .comment_id import CommentId
from .comment_record import CommentRecord
from .comment_resolved_by import CommentResolvedBy


class Comment(pydantic.BaseModel):
    """
    Comment
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    author: CommentAuthor = pydantic.Field(
        alias="author",
    )
    """
    Who wrote this comment. Note that the API provides the ability for API tokens to write comments on behalf of other actors.
    """
    content_plaintext: str = pydantic.Field(
        alias="content_plaintext",
    )
    """
    A plaintext representation of the content of the comment. References to workspace members are cast into email addresses, all other stylistic elements are removed.
    """
    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When the note was created.
    """
    entry: typing.Optional[CommentEntry] = pydantic.Field(
        alias="entry",
    )
    """
    The entry the comment belongs to, `null` for comments on records.
    """
    id: CommentId = pydantic.Field(
        alias="id",
    )
    record: CommentRecord = pydantic.Field(
        alias="record",
    )
    """
    The record the comment belongs to.
    """
    resolved_at: typing.Optional[str] = pydantic.Field(
        alias="resolved_at",
    )
    """
    Whether the comment is resolved.
    """
    resolved_by: CommentResolvedBy = pydantic.Field(
        alias="resolved_by",
    )
    """
    The actor that resolved this comment.
    """
    thread_id: str = pydantic.Field(
        alias="thread_id",
    )
    """
    The ID of the thread the comment belongs to.
    """
