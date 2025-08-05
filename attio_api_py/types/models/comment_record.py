import pydantic


class CommentRecord(pydantic.BaseModel):
    """
    The record the comment belongs to.
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    object_id: str = pydantic.Field(
        alias="object_id",
    )
    """
    The ID of the object the record belongs to.
    """
    record_id: str = pydantic.Field(
        alias="record_id",
    )
    """
    The ID of the record the comment belongs to.
    """
