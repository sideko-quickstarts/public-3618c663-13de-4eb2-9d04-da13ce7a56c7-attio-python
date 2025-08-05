import pydantic
import typing_extensions

from .v2_notes_create_body_data import (
    V2NotesCreateBodyData,
    _SerializerV2NotesCreateBodyData,
)


class V2NotesCreateBody(typing_extensions.TypedDict):
    """
    V2NotesCreateBody
    """

    data: typing_extensions.Required[V2NotesCreateBodyData]


class _SerializerV2NotesCreateBody(pydantic.BaseModel):
    """
    Serializer for V2NotesCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2NotesCreateBodyData = pydantic.Field(
        alias="data",
    )
