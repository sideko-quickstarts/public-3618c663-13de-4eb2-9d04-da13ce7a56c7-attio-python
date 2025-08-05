import pydantic
import typing


class MeetingEndObj0(pydantic.BaseModel):
    """
    MeetingEndObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    datetime: str = pydantic.Field(
        alias="datetime",
    )
    """
    A datetime representing when the meeting ends. All day meetings will return a date whereas non-all day meetings will return a datetime. Datetimes do not include timezone information; please refer to `timezone` for timezone information. Following iCalendar RFC 5545, the `end_at` property is exclusive, meaning that the meeting ends before the specified time, not at it. For example, a one day meeting on June 3rd would have an `end_at` of June 4th, not June 3rd; a one hour meeting starting at 14:00 would have an `end_at` of 15:00, not 14:00.
    """
    timezone: typing.Optional[str] = pydantic.Field(
        alias="timezone",
    )
    """
    The IANA timezone in which the meeting ends, if available.
    """
