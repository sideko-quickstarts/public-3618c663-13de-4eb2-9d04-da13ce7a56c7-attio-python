import pydantic
import typing_extensions


class NoteTagsItemObj0(pydantic.BaseModel):
    """
    NoteTagsItemObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    type_: typing_extensions.Literal["workspace-member"] = pydantic.Field(
        alias="type",
    )
    """
    The type of entity tagged in the note. Can be either 'workspace-member' or 'record'
    """
    workspace_member_id: str = pydantic.Field(
        alias="workspace_member_id",
    )
    """
    The ID of the workspace member that is tagged in the note.
    """
