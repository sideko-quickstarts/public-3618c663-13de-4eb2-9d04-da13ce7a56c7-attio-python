import pydantic
import typing
import typing_extensions

from .v2_webhooks_patch_body_data_subscriptions_item import (
    V2WebhooksPatchBodyDataSubscriptionsItem,
    _SerializerV2WebhooksPatchBodyDataSubscriptionsItem,
)


class V2WebhooksPatchBodyData(typing_extensions.TypedDict):
    """
    V2WebhooksPatchBodyData
    """

    subscriptions: typing_extensions.NotRequired[
        typing.List[V2WebhooksPatchBodyDataSubscriptionsItem]
    ]
    """
    One or more events the webhook is subscribed to.
    """

    target_url: typing_extensions.NotRequired[str]
    """
    URL where the webhook events will be delivered to.
    """


class _SerializerV2WebhooksPatchBodyData(pydantic.BaseModel):
    """
    Serializer for V2WebhooksPatchBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    subscriptions: typing.Optional[
        typing.List[_SerializerV2WebhooksPatchBodyDataSubscriptionsItem]
    ] = pydantic.Field(alias="subscriptions", default=None)
    target_url: typing.Optional[str] = pydantic.Field(alias="target_url", default=None)
