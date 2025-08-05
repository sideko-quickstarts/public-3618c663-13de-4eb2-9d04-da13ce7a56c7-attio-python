import pydantic
import typing_extensions

from .v2_lists_entries_patch_body_data import (
    V2ListsEntriesPatchBodyData,
    _SerializerV2ListsEntriesPatchBodyData,
)


class V2ListsEntriesPatchBody(typing_extensions.TypedDict):
    """
    V2ListsEntriesPatchBody
    """

    data: typing_extensions.Required[V2ListsEntriesPatchBodyData]


class _SerializerV2ListsEntriesPatchBody(pydantic.BaseModel):
    """
    Serializer for V2ListsEntriesPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ListsEntriesPatchBodyData = pydantic.Field(
        alias="data",
    )
