import pydantic
import typing_extensions

from .v2_objects_records_update1_body_data import (
    V2ObjectsRecordsUpdate1BodyData,
    _SerializerV2ObjectsRecordsUpdate1BodyData,
)


class V2ObjectsRecordsUpdate1Body(typing_extensions.TypedDict):
    """
    V2ObjectsRecordsUpdate1Body
    """

    data: typing_extensions.Required[V2ObjectsRecordsUpdate1BodyData]


class _SerializerV2ObjectsRecordsUpdate1Body(pydantic.BaseModel):
    """
    Serializer for V2ObjectsRecordsUpdate1Body handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ObjectsRecordsUpdate1BodyData = pydantic.Field(
        alias="data",
    )
