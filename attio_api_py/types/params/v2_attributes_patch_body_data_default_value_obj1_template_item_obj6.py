import pydantic
import typing
import typing_extensions


class V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj6(
    typing_extensions.TypedDict
):
    """
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj6
    """

    email_address: typing_extensions.NotRequired[str]
    """
    An email address string
    """


class _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj6(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj6 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    email_address: typing.Optional[str] = pydantic.Field(
        alias="email_address", default=None
    )
