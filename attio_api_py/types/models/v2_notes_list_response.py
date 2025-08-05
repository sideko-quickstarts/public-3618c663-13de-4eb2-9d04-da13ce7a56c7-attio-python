import pydantic
import typing

from .note import Note


class V2NotesListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[Note] = pydantic.Field(
        alias="data",
    )
