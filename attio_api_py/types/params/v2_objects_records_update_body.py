import pydantic
import typing_extensions

from .v2_objects_records_update_body_data import (
    V2ObjectsRecordsUpdateBodyData,
    _SerializerV2ObjectsRecordsUpdateBodyData,
)


class V2ObjectsRecordsUpdateBody(typing_extensions.TypedDict):
    """
    V2ObjectsRecordsUpdateBody
    """

    data: typing_extensions.Required[V2ObjectsRecordsUpdateBodyData]


class _SerializerV2ObjectsRecordsUpdateBody(pydantic.BaseModel):
    """
    Serializer for V2ObjectsRecordsUpdateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ObjectsRecordsUpdateBodyData = pydantic.Field(
        alias="data",
    )
