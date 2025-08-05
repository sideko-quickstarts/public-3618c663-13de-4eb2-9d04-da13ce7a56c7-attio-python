import pydantic
import typing_extensions

from .v2_webhooks_create_body_data import (
    V2WebhooksCreateBodyData,
    _SerializerV2WebhooksCreateBodyData,
)


class V2WebhooksCreateBody(typing_extensions.TypedDict):
    """
    V2WebhooksCreateBody
    """

    data: typing_extensions.Required[V2WebhooksCreateBodyData]


class _SerializerV2WebhooksCreateBody(pydantic.BaseModel):
    """
    Serializer for V2WebhooksCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2WebhooksCreateBodyData = pydantic.Field(
        alias="data",
    )
