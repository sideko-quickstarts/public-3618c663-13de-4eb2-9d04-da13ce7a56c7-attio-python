import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj0(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["actor-reference"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    referenced_actor_id: typing.Optional[str] = pydantic.Field(
        alias="referenced_actor_id",
    )
    """
    The ID of the referenced actor.
    """
    referenced_actor_type: typing_extensions.Literal[
        "api-token", "app", "system", "workspace-member"
    ] = pydantic.Field(
        alias="referenced_actor_type",
    )
    """
    The type of the referenced actor. [Read more information on actor types here](/docs/actors).
    """
