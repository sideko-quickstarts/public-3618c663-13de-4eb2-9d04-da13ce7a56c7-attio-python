import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj0(typing_extensions.TypedDict):
    """
    V2AttributesCreateBodyDataDefaultValueObj0
    """

    template: typing_extensions.Required[
        typing.Union[typing_extensions.Literal["current-user"], str, str]
    ]

    type_: typing_extensions.Required[typing_extensions.Literal["dynamic"]]


class _SerializerV2AttributesCreateBodyDataDefaultValueObj0(pydantic.BaseModel):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    template: typing.Union[typing_extensions.Literal["current-user"], str, str] = (
        pydantic.Field(
            alias="template",
        )
    )
    type_: typing_extensions.Literal["dynamic"] = pydantic.Field(
        alias="type",
    )
