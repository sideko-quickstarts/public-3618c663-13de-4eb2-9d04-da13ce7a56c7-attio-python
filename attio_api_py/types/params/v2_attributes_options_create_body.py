import pydantic
import typing_extensions

from .v2_attributes_options_create_body_data import (
    V2AttributesOptionsCreateBodyData,
    _SerializerV2AttributesOptionsCreateBodyData,
)


class V2AttributesOptionsCreateBody(typing_extensions.TypedDict):
    """
    V2AttributesOptionsCreateBody
    """

    data: typing_extensions.Required[V2AttributesOptionsCreateBodyData]


class _SerializerV2AttributesOptionsCreateBody(pydantic.BaseModel):
    """
    Serializer for V2AttributesOptionsCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2AttributesOptionsCreateBodyData = pydantic.Field(
        alias="data",
    )
