import pydantic
import typing_extensions

from .v2_lists_entries_update_body_data import (
    V2ListsEntriesUpdateBodyData,
    _SerializerV2ListsEntriesUpdateBodyData,
)


class V2ListsEntriesUpdateBody(typing_extensions.TypedDict):
    """
    V2ListsEntriesUpdateBody
    """

    data: typing_extensions.Required[V2ListsEntriesUpdateBodyData]


class _SerializerV2ListsEntriesUpdateBody(pydantic.BaseModel):
    """
    Serializer for V2ListsEntriesUpdateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ListsEntriesUpdateBodyData = pydantic.Field(
        alias="data",
    )
