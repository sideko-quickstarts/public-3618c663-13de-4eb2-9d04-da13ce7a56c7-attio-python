import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj11(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj11
    """

    value: typing_extensions.Required[float]
    """
    Numbers are persisted as 64 bit floats.
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj11(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj11 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    value: float = pydantic.Field(
        alias="value",
    )
