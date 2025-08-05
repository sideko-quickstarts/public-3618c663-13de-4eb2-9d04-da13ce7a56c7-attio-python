import pydantic


class MeetingStartObj1(pydantic.BaseModel):
    """
    MeetingStartObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    date: str = pydantic.Field(
        alias="date",
    )
    """
    If an all day event, a date representing when the meeting starts.
    """
