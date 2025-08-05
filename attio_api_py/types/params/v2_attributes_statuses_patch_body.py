import pydantic
import typing_extensions

from .v2_attributes_statuses_patch_body_data import (
    V2AttributesStatusesPatchBodyData,
    _SerializerV2AttributesStatusesPatchBodyData,
)


class V2AttributesStatusesPatchBody(typing_extensions.TypedDict):
    """
    V2AttributesStatusesPatchBody
    """

    data: typing_extensions.Required[V2AttributesStatusesPatchBodyData]


class _SerializerV2AttributesStatusesPatchBody(pydantic.BaseModel):
    """
    Serializer for V2AttributesStatusesPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2AttributesStatusesPatchBodyData = pydantic.Field(
        alias="data",
    )
