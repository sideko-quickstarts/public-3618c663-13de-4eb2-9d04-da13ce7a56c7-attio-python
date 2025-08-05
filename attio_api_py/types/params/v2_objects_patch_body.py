import pydantic
import typing_extensions

from .v2_objects_patch_body_data import (
    V2ObjectsPatchBodyData,
    _SerializerV2ObjectsPatchBodyData,
)


class V2ObjectsPatchBody(typing_extensions.TypedDict):
    """
    V2ObjectsPatchBody
    """

    data: typing_extensions.Required[V2ObjectsPatchBodyData]


class _SerializerV2ObjectsPatchBody(pydantic.BaseModel):
    """
    Serializer for V2ObjectsPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ObjectsPatchBodyData = pydantic.Field(
        alias="data",
    )
