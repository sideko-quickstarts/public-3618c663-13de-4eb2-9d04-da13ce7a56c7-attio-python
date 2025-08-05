import pydantic
import typing_extensions


class NoteTagsItemObj1(pydantic.BaseModel):
    """
    NoteTagsItemObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    object: str = pydantic.Field(
        alias="object",
    )
    """
    The slug or ID of the object that the tagged record belongs to.
    """
    record_id: str = pydantic.Field(
        alias="record_id",
    )
    """
    The ID of the record that is tagged in the note.
    """
    type_: typing_extensions.Literal["record"] = pydantic.Field(
        alias="type",
    )
    """
    The type of entity tagged in the note. Can be either 'workspace-member' or 'record'
    """
