import pydantic
import typing


class MeetingStartObj0(pydantic.BaseModel):
    """
    MeetingStartObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    datetime: str = pydantic.Field(
        alias="datetime",
    )
    """
    If a non-all day event, a datetime representing when the meeting starts. Datetimes are formatted as UTC if no timezone is available. If a timezone is available, the datetime will offset using the specified timezone.
    """
    timezone: typing.Optional[str] = pydantic.Field(
        alias="timezone",
    )
    """
    The IANA timezone in which the meeting starts, if available.
    """
