import pydantic
import typing_extensions

from .v2_tasks_create_body_data import (
    V2TasksCreateBodyData,
    _SerializerV2TasksCreateBodyData,
)


class V2TasksCreateBody(typing_extensions.TypedDict):
    """
    V2TasksCreateBody
    """

    data: typing_extensions.Required[V2TasksCreateBodyData]


class _SerializerV2TasksCreateBody(pydantic.BaseModel):
    """
    Serializer for V2TasksCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2TasksCreateBodyData = pydantic.Field(
        alias="data",
    )
