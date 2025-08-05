import pydantic
import typing
import typing_extensions

from .v2_webhooks_create_body_data_subscriptions_item import (
    V2WebhooksCreateBodyDataSubscriptionsItem,
    _SerializerV2WebhooksCreateBodyDataSubscriptionsItem,
)


class V2WebhooksCreateBodyData(typing_extensions.TypedDict):
    """
    V2WebhooksCreateBodyData
    """

    subscriptions: typing_extensions.Required[
        typing.List[V2WebhooksCreateBodyDataSubscriptionsItem]
    ]
    """
    One or more events the webhook is subscribed to.
    """

    target_url: typing_extensions.Required[str]
    """
    URL where the webhook events will be delivered to.
    """


class _SerializerV2WebhooksCreateBodyData(pydantic.BaseModel):
    """
    Serializer for V2WebhooksCreateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    subscriptions: typing.List[_SerializerV2WebhooksCreateBodyDataSubscriptionsItem] = (
        pydantic.Field(
            alias="subscriptions",
        )
    )
    target_url: str = pydantic.Field(
        alias="target_url",
    )
