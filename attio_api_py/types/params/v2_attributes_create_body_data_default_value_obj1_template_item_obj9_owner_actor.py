import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9OwnerActor(
    typing_extensions.TypedDict
):
    """
    The actor that created this value.
    """

    id: typing_extensions.NotRequired[typing.Optional[str]]
    """
    An ID to identify the actor.
    """

    type_: typing_extensions.NotRequired[
        typing.Optional[
            typing_extensions.Literal["api-token", "app", "system", "workspace-member"]
        ]
    ]
    """
    The type of actor. [Read more information on actor types here](/docs/actors).
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9OwnerActor(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9OwnerActor handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    type_: typing.Optional[
        typing_extensions.Literal["api-token", "app", "system", "workspace-member"]
    ] = pydantic.Field(alias="type", default=None)
