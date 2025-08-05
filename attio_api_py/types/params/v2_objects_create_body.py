import pydantic
import typing_extensions

from .v2_objects_create_body_data import (
    V2ObjectsCreateBodyData,
    _SerializerV2ObjectsCreateBodyData,
)


class V2ObjectsCreateBody(typing_extensions.TypedDict):
    """
    V2ObjectsCreateBody
    """

    data: typing_extensions.Required[V2ObjectsCreateBodyData]


class _SerializerV2ObjectsCreateBody(pydantic.BaseModel):
    """
    Serializer for V2ObjectsCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ObjectsCreateBodyData = pydantic.Field(
        alias="data",
    )
