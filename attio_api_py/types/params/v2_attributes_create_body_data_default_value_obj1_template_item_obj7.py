import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj7(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj7
    """

    target_object: typing_extensions.Required[str]
    """
    A UUID or slug to identify the object that the referenced record belongs to.
    """

    target_record_id: typing_extensions.Required[str]
    """
    A UUID to identify the referenced record.
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj7(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj7 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    target_object: str = pydantic.Field(
        alias="target_object",
    )
    target_record_id: str = pydantic.Field(
        alias="target_record_id",
    )
