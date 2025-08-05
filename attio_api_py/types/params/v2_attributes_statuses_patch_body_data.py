import pydantic
import typing
import typing_extensions


class V2AttributesStatusesPatchBodyData(typing_extensions.TypedDict):
    """
    V2AttributesStatusesPatchBodyData
    """

    celebration_enabled: typing_extensions.NotRequired[bool]
    """
    Whether arriving at this status triggers a celebration effect
    """

    is_archived: typing_extensions.NotRequired[bool]
    """
    Whether or not to archive the status. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving.
    """

    target_time_in_status: typing_extensions.NotRequired[typing.Optional[str]]
    """
    Target time for a record to spend in given status expressed as a ISO-8601 duration string
    """

    title: typing_extensions.NotRequired[str]
    """
    The Title of the status
    """


class _SerializerV2AttributesStatusesPatchBodyData(pydantic.BaseModel):
    """
    Serializer for V2AttributesStatusesPatchBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    celebration_enabled: typing.Optional[bool] = pydantic.Field(
        alias="celebration_enabled", default=None
    )
    is_archived: typing.Optional[bool] = pydantic.Field(
        alias="is_archived", default=None
    )
    target_time_in_status: typing.Optional[str] = pydantic.Field(
        alias="target_time_in_status", default=None
    )
    title: typing.Optional[str] = pydantic.Field(alias="title", default=None)
