import pydantic


class CommentEntry(pydantic.BaseModel):
    """
    The entry the comment belongs to, `null` for comments on records.
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    entry_id: str = pydantic.Field(
        alias="entry_id",
    )
    """
    The ID of the entry the comment belongs to.
    """
    list_id: str = pydantic.Field(
        alias="list_id",
    )
    """
    The ID of the list the entry belongs to.
    """
