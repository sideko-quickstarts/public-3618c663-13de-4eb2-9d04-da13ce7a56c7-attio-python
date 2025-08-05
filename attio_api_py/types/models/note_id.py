import pydantic


class NoteId(pydantic.BaseModel):
    """
    NoteId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    note_id: str = pydantic.Field(
        alias="note_id",
    )
    """
    The ID of the note.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace the note belongs to.
    """
