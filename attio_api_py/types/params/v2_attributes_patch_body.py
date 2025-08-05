import pydantic
import typing_extensions

from .v2_attributes_patch_body_data import (
    V2AttributesPatchBodyData,
    _SerializerV2AttributesPatchBodyData,
)


class V2AttributesPatchBody(typing_extensions.TypedDict):
    """
    V2AttributesPatchBody
    """

    data: typing_extensions.Required[V2AttributesPatchBodyData]


class _SerializerV2AttributesPatchBody(pydantic.BaseModel):
    """
    Serializer for V2AttributesPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2AttributesPatchBodyData = pydantic.Field(
        alias="data",
    )
