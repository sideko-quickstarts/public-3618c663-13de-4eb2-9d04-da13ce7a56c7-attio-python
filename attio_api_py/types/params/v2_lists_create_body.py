import pydantic
import typing_extensions

from .v2_lists_create_body_data import (
    V2ListsCreateBodyData,
    _SerializerV2ListsCreateBodyData,
)


class V2ListsCreateBody(typing_extensions.TypedDict):
    """
    V2ListsCreateBody
    """

    data: typing_extensions.Required[V2ListsCreateBodyData]


class _SerializerV2ListsCreateBody(pydantic.BaseModel):
    """
    Serializer for V2ListsCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2ListsCreateBodyData = pydantic.Field(
        alias="data",
    )
