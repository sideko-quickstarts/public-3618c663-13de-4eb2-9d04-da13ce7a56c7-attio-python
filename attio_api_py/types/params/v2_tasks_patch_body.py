import pydantic
import typing_extensions

from .v2_tasks_patch_body_data import (
    V2TasksPatchBodyData,
    _SerializerV2TasksPatchBodyData,
)


class V2TasksPatchBody(typing_extensions.TypedDict):
    """
    V2TasksPatchBody
    """

    data: typing_extensions.Required[V2TasksPatchBodyData]


class _SerializerV2TasksPatchBody(pydantic.BaseModel):
    """
    Serializer for V2TasksPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2TasksPatchBodyData = pydantic.Field(
        alias="data",
    )
