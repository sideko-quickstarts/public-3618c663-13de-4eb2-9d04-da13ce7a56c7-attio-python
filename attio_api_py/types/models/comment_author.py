import pydantic
import typing
import typing_extensions


class CommentAuthor(pydantic.BaseModel):
    """
    Who wrote this comment. Note that the API provides the ability for API tokens to write comments on behalf of other actors.
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    """
    An ID to identify the actor.
    """
    type_: typing.Optional[
        typing_extensions.Literal["api-token", "app", "system", "workspace-member"]
    ] = pydantic.Field(alias="type", default=None)
    """
    The type of actor. [Read more information on actor types here](/docs/actors).
    """
