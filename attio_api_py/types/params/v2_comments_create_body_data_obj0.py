import pydantic
import typing
import typing_extensions

from .v2_comments_create_body_data_obj0_author import (
    V2CommentsCreateBodyDataObj0Author,
    _SerializerV2CommentsCreateBodyDataObj0Author,
)


class V2CommentsCreateBodyDataObj0(typing_extensions.TypedDict, total=False):
    """
    V2CommentsCreateBodyDataObj0
    """

    author: typing_extensions.Required[V2CommentsCreateBodyDataObj0Author]
    """
    The workspace member who wrote this comment. Note that other types of actors are not currently supported.
    """

    content: typing_extensions.Required[str]
    """
    The content of the comment itself. Workspace members can be mentioned using their email address, otherwise email addresses will be presented to users as clickable mailto links.
    """

    created_at: typing_extensions.NotRequired[str]
    """
    `created_at` will default to the current time. However, if you wish to backdate a comment for migration or other purposes, you can override with a custom `created_at` value. Note that dates before 1970 or in the future are not allowed.
    """

    format: typing_extensions.Required[typing_extensions.Literal["plaintext"]]
    """
    The format that the comment content is provided in. The `plaintext` format uses the line feed character `\n` to create new lines within the note content. Rich text formatting and links are not supported.
    """

    thread_id: typing_extensions.Required[str]
    """
    If responding to an existing thread, this would be the ID of that thread.
    """


class _SerializerV2CommentsCreateBodyDataObj0(pydantic.BaseModel):
    """
    Serializer for V2CommentsCreateBodyDataObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    author: _SerializerV2CommentsCreateBodyDataObj0Author = pydantic.Field(
        alias="author",
    )
    content: str = pydantic.Field(
        alias="content",
    )
    created_at: typing.Optional[str] = pydantic.Field(alias="created_at", default=None)
    format: typing_extensions.Literal["plaintext"] = pydantic.Field(
        alias="format",
    )
    thread_id: str = pydantic.Field(
        alias="thread_id",
    )
