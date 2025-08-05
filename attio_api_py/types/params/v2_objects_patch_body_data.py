import pydantic
import typing
import typing_extensions


class V2ObjectsPatchBodyData(typing_extensions.TypedDict):
    """
    V2ObjectsPatchBodyData
    """

    api_slug: typing_extensions.NotRequired[str]
    """
    A unique, human-readable slug to access the object through URLs and API calls. Should be formatted in snake case.
    """

    plural_noun: typing_extensions.NotRequired[str]
    """
    The plural form of the object's name.
    """

    singular_noun: typing_extensions.NotRequired[str]
    """
    The singular form of the object's name.
    """


class _SerializerV2ObjectsPatchBodyData(pydantic.BaseModel):
    """
    Serializer for V2ObjectsPatchBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    api_slug: typing.Optional[str] = pydantic.Field(alias="api_slug", default=None)
    plural_noun: typing.Optional[str] = pydantic.Field(
        alias="plural_noun", default=None
    )
    singular_noun: typing.Optional[str] = pydantic.Field(
        alias="singular_noun", default=None
    )
