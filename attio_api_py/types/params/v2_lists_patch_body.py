import pydantic
import typing_extensions

from .v2_lists_patch_body_data import (
    V2ListsPatchBodyData,
    _SerializerV2ListsPatchBodyData,
)


class V2ListsPatchBody(typing_extensions.TypedDict):
    """
    V2ListsPatchBody
    """

    data: typing_extensions.Required[V2ListsPatchBodyData]


class _SerializerV2ListsPatchBody(pydantic.BaseModel):
    """
    Serializer for V2ListsPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ListsPatchBodyData = pydantic.Field(
        alias="data",
    )
