import pydantic
import typing_extensions


class V2ObjectsCreateBodyData(typing_extensions.TypedDict):
    """
    V2ObjectsCreateBodyData
    """

    api_slug: typing_extensions.Required[str]
    """
    A unique, human-readable slug to access the object through URLs and API calls. Should be formatted in snake case.
    """

    plural_noun: typing_extensions.Required[str]
    """
    The plural form of the object's name.
    """

    singular_noun: typing_extensions.Required[str]
    """
    The singular form of the object's name.
    """


class _SerializerV2ObjectsCreateBodyData(pydantic.BaseModel):
    """
    Serializer for V2ObjectsCreateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    api_slug: str = pydantic.Field(
        alias="api_slug",
    )
    plural_noun: str = pydantic.Field(
        alias="plural_noun",
    )
    singular_noun: str = pydantic.Field(
        alias="singular_noun",
    )
