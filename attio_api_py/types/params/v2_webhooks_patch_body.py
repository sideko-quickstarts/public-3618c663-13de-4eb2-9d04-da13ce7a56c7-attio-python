import pydantic
import typing_extensions

from .v2_webhooks_patch_body_data import (
    V2WebhooksPatchBodyData,
    _SerializerV2WebhooksPatchBodyData,
)


class V2WebhooksPatchBody(typing_extensions.TypedDict):
    """
    V2WebhooksPatchBody
    """

    data: typing_extensions.Required[V2WebhooksPatchBodyData]


class _SerializerV2WebhooksPatchBody(pydantic.BaseModel):
    """
    Serializer for V2WebhooksPatchBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: _SerializerV2WebhooksPatchBodyData = pydantic.Field(
        alias="data",
    )
