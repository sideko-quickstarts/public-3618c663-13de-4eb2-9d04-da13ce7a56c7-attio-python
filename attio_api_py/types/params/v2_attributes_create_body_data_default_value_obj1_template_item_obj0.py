import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj0(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj0
    """

    referenced_actor_id: typing_extensions.Required[str]
    """
    The ID of the referenced Actor.
    """

    referenced_actor_type: typing_extensions.Required[
        typing_extensions.Literal["workspace-member"]
    ]
    """
    The type of the referenced actor. Currently, only workspace members can be written into actor reference attributes. [Read more information on actor types here](/docs/actors).
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj0(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    referenced_actor_id: str = pydantic.Field(
        alias="referenced_actor_id",
    )
    referenced_actor_type: typing_extensions.Literal["workspace-member"] = (
        pydantic.Field(
            alias="referenced_actor_type",
        )
    )
