import pydantic
import typing_extensions

from .v2_attributes_options_patch_body_data import (
    V2AttributesOptionsPatchBodyData,
    _SerializerV2AttributesOptionsPatchBodyData,
)


class V2AttributesOptionsPatchBody(typing_extensions.TypedDict):
    """
    V2AttributesOptionsPatchBody
    """

    data: typing_extensions.Required[V2AttributesOptionsPatchBodyData]


class _SerializerV2AttributesOptionsPatchBody(pydantic.BaseModel):
    """
    Serializer for V2AttributesOptionsPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2AttributesOptionsPatchBodyData = pydantic.Field(
        alias="data",
    )
