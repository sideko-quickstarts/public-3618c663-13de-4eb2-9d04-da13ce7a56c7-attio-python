import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj1(
    typing_extensions.TypedDict
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj1
    """

    email_address: typing_extensions.NotRequired[str]
    """
    An email address string
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj1(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj1 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    email_address: typing.Optional[str] = pydantic.Field(
        alias="email_address", default=None
    )
