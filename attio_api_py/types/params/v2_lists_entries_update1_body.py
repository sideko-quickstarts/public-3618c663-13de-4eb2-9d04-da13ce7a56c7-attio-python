import pydantic
import typing_extensions

from .v2_lists_entries_update1_body_data import (
    V2ListsEntriesUpdate1BodyData,
    _SerializerV2ListsEntriesUpdate1BodyData,
)


class V2ListsEntriesUpdate1Body(typing_extensions.TypedDict):
    """
    V2ListsEntriesUpdate1Body
    """

    data: typing_extensions.Required[V2ListsEntriesUpdate1BodyData]


class _SerializerV2ListsEntriesUpdate1Body(pydantic.BaseModel):
    """
    Serializer for V2ListsEntriesUpdate1Body handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ListsEntriesUpdate1BodyData = pydantic.Field(
        alias="data",
    )
