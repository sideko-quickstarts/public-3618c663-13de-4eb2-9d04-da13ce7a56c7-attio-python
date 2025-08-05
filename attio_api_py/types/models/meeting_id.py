import pydantic


class MeetingId(pydantic.BaseModel):
    """
    MeetingId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    meeting_id: str = pydantic.Field(
        alias="meeting_id",
    )
    """
    The ID of the Attio meeting.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace the meeting belongs to.
    """
