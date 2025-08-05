import pydantic
import typing

from .meeting_created_by_actor import MeetingCreatedByActor
from .meeting_end_obj0 import MeetingEndObj0
from .meeting_end_obj1 import MeetingEndObj1
from .meeting_id import MeetingId
from .meeting_linked_records_item import MeetingLinkedRecordsItem
from .meeting_participants_item import MeetingParticipantsItem
from .meeting_start_obj0 import MeetingStartObj0
from .meeting_start_obj1 import MeetingStartObj1


class Meeting(pydantic.BaseModel):
    """
    Meeting
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    Timestamp representing when the meeting was created.
    """
    created_by_actor: MeetingCreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this meeting.
    """
    description: str = pydantic.Field(
        alias="description",
    )
    """
    The description of the meeting.
    """
    end: typing.Union[MeetingEndObj0, MeetingEndObj1] = pydantic.Field(
        alias="end",
    )
    id: MeetingId = pydantic.Field(
        alias="id",
    )
    is_all_day: bool = pydantic.Field(
        alias="is_all_day",
    )
    """
    Whether or not the meeting is an all day event. All day events may span multiple days.
    """
    linked_records: typing.List[MeetingLinkedRecordsItem] = pydantic.Field(
        alias="linked_records",
    )
    """
    A list of records that are linked to the meeting. Participants with matching person records are automatically linked to the meeting but other records may also be linked explicitly.
    """
    participants: typing.List[MeetingParticipantsItem] = pydantic.Field(
        alias="participants",
    )
    start: typing.Union[MeetingStartObj0, MeetingStartObj1] = pydantic.Field(
        alias="start",
    )
    title: str = pydantic.Field(
        alias="title",
    )
    """
    The title of the meeting.
    """
