import pydantic
import typing
import typing_extensions


class MeetingParticipantsItem(pydantic.BaseModel):
    """
    MeetingParticipantsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    email_address: typing.Optional[str] = pydantic.Field(
        alias="email_address",
    )
    """
    The normalized email address of the meeting participant.
    """
    is_organizer: bool = pydantic.Field(
        alias="is_organizer",
    )
    """
    Whether or not the participant is the organizer of the meeting.
    """
    status: typing_extensions.Literal[
        "accepted", "declined", "pending", "tentative"
    ] = pydantic.Field(
        alias="status",
    )
    """
    The status of the individual meeting participant.
    """
