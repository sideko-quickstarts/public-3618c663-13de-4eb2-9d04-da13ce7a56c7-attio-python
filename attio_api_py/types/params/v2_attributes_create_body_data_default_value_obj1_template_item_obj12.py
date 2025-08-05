import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj12(
    typing_extensions.TypedDict
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj12
    """

    first_name: typing_extensions.NotRequired[str]
    """
    The first name.
    """

    full_name: typing_extensions.NotRequired[str]
    """
    The full name.
    """

    last_name: typing_extensions.NotRequired[str]
    """
    The last name.
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj12(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj12 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    first_name: typing.Optional[str] = pydantic.Field(alias="first_name", default=None)
    full_name: typing.Optional[str] = pydantic.Field(alias="full_name", default=None)
    last_name: typing.Optional[str] = pydantic.Field(alias="last_name", default=None)
