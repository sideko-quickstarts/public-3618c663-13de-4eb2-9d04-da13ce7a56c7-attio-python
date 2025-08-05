import pydantic
import typing_extensions

from .v2_attributes_create_body_data import (
    V2AttributesCreateBodyData,
    _SerializerV2AttributesCreateBodyData,
)


class V2AttributesCreateBody(typing_extensions.TypedDict):
    """
    V2AttributesCreateBody
    """

    data: typing_extensions.Required[V2AttributesCreateBodyData]


class _SerializerV2AttributesCreateBody(pydantic.BaseModel):
    """
    Serializer for V2AttributesCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2AttributesCreateBodyData = pydantic.Field(
        alias="data",
    )
