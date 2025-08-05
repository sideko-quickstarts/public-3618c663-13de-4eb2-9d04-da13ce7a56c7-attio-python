import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj2(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj2
    """

    value: typing_extensions.Required[bool]
    """
    A boolean representing whether the checkbox is checked or not. The string values 'true' and 'false' are also accepted.
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj2(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj2 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    value: bool = pydantic.Field(
        alias="value",
    )
