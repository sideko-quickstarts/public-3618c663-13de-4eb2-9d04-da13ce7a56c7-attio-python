import pydantic
import typing_extensions

from .v2_attributes_statuses_create_body_data import (
    V2AttributesStatusesCreateBodyData,
    _SerializerV2AttributesStatusesCreateBodyData,
)


class V2AttributesStatusesCreateBody(typing_extensions.TypedDict):
    """
    V2AttributesStatusesCreateBody
    """

    data: typing_extensions.Required[V2AttributesStatusesCreateBodyData]


class _SerializerV2AttributesStatusesCreateBody(pydantic.BaseModel):
    """
    Serializer for V2AttributesStatusesCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2AttributesStatusesCreateBodyData = pydantic.Field(
        alias="data",
    )
