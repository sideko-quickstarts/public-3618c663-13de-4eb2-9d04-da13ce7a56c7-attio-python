import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj3(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj3
    """

    currency_value: typing_extensions.Required[float]
    """
    A numerical representation of the currency value. A decimal with a max of 4 decimal places.
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj3(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj3 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    currency_value: float = pydantic.Field(
        alias="currency_value",
    )
