import pydantic
import typing_extensions

from .v2_lists_entries_create_body_data import (
    V2ListsEntriesCreateBodyData,
    _SerializerV2ListsEntriesCreateBodyData,
)


class V2ListsEntriesCreateBody(typing_extensions.TypedDict):
    """
    V2ListsEntriesCreateBody
    """

    data: typing_extensions.Required[V2ListsEntriesCreateBodyData]


class _SerializerV2ListsEntriesCreateBody(pydantic.BaseModel):
    """
    Serializer for V2ListsEntriesCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ListsEntriesCreateBodyData = pydantic.Field(
        alias="data",
    )
