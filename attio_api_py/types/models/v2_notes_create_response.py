import pydantic

from .note import Note


class V2NotesCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: Note = pydantic.Field(
        alias="data",
    )
