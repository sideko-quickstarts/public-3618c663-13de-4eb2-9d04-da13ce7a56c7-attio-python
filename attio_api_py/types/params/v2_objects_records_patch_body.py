import pydantic
import typing_extensions

from .v2_objects_records_patch_body_data import (
    V2ObjectsRecordsPatchBodyData,
    _SerializerV2ObjectsRecordsPatchBodyData,
)


class V2ObjectsRecordsPatchBody(typing_extensions.TypedDict):
    """
    V2ObjectsRecordsPatchBody
    """

    data: typing_extensions.Required[V2ObjectsRecordsPatchBodyData]


class _SerializerV2ObjectsRecordsPatchBody(pydantic.BaseModel):
    """
    Serializer for V2ObjectsRecordsPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ObjectsRecordsPatchBodyData = pydantic.Field(
        alias="data",
    )
