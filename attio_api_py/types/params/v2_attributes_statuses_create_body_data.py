import pydantic
import typing
import typing_extensions


class V2AttributesStatusesCreateBodyData(typing_extensions.TypedDict):
    """
    V2AttributesStatusesCreateBodyData
    """

    celebration_enabled: typing_extensions.NotRequired[bool]
    """
    Whether arriving at this status triggers a celebration effect
    """

    target_time_in_status: typing_extensions.NotRequired[typing.Optional[str]]
    """
    Target time for a record to spend in given status expressed as a ISO-8601 duration string
    """

    title: typing_extensions.Required[str]
    """
    The Title of the status
    """


class _SerializerV2AttributesStatusesCreateBodyData(pydantic.BaseModel):
    """
    Serializer for V2AttributesStatusesCreateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    celebration_enabled: typing.Optional[bool] = pydantic.Field(
        alias="celebration_enabled", default=None
    )
    target_time_in_status: typing.Optional[str] = pydantic.Field(
        alias="target_time_in_status", default=None
    )
    title: str = pydantic.Field(
        alias="title",
    )
