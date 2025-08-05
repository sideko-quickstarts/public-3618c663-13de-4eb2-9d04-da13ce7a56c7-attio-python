import pydantic
import typing_extensions


class V2AttributesOptionsCreateBodyData(typing_extensions.TypedDict):
    """
    V2AttributesOptionsCreateBodyData
    """

    title: typing_extensions.Required[str]
    """
    The Title of the select option
    """


class _SerializerV2AttributesOptionsCreateBodyData(pydantic.BaseModel):
    """
    Serializer for V2AttributesOptionsCreateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    title: str = pydantic.Field(
        alias="title",
    )
