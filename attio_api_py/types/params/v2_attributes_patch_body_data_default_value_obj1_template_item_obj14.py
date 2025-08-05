import pydantic
import typing
import typing_extensions


class V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj14(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj14
    """

    status: typing_extensions.Required[str]
    """
    The UUID or status title identifying the selected status.
    """


class _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj14(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj14 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    status: str = pydantic.Field(
        alias="status",
    )
