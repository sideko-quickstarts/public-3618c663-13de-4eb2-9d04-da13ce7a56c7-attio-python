import pydantic
import typing
import typing_extensions


class V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj4(
    typing_extensions.TypedDict
):
    """
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj4
    """

    value: typing_extensions.NotRequired[str]
    """
    A raw text field. Values are limited to 10MB.
    """


class _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj4(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj4 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    value: typing.Optional[str] = pydantic.Field(alias="value", default=None)
