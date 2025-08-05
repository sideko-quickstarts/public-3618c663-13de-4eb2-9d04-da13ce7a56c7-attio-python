import pydantic


class MeetingLinkedRecordsItem(pydantic.BaseModel):
    """
    MeetingLinkedRecordsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    object_id: str = pydantic.Field(
        alias="object_id",
    )
    """
    The ID of the object the meeting linked record belongs to.
    """
    object_slug: str = pydantic.Field(
        alias="object_slug",
    )
    """
    The slug of the object the meeting linked record belongs to.
    """
    record_id: str = pydantic.Field(
        alias="record_id",
    )
    """
    The ID of the meeting linked record.
    """
