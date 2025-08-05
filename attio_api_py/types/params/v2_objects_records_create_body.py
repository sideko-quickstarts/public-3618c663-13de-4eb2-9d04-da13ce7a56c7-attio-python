import pydantic
import typing_extensions

from .v2_objects_records_create_body_data import (
    V2ObjectsRecordsCreateBodyData,
    _SerializerV2ObjectsRecordsCreateBodyData,
)


class V2ObjectsRecordsCreateBody(typing_extensions.TypedDict):
    """
    V2ObjectsRecordsCreateBody
    """

    data: typing_extensions.Required[V2ObjectsRecordsCreateBodyData]


class _SerializerV2ObjectsRecordsCreateBody(pydantic.BaseModel):
    """
    Serializer for V2ObjectsRecordsCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ObjectsRecordsCreateBodyData = pydantic.Field(
        alias="data",
    )
