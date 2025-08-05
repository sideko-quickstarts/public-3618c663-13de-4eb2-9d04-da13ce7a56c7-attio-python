import pydantic
import typing
import typing_extensions

from .v2_webhooks_patch_response_data_id import V2WebhooksPatchResponseDataId
from .v2_webhooks_patch_response_data_subscriptions_item import (
    V2WebhooksPatchResponseDataSubscriptionsItem,
)


class V2WebhooksPatchResponseData(pydantic.BaseModel):
    """
    V2WebhooksPatchResponseData
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When the webhook was created.
    """
    id: V2WebhooksPatchResponseDataId = pydantic.Field(
        alias="id",
    )
    status: typing_extensions.Literal["active", "degraded", "inactive"] = (
        pydantic.Field(
            alias="status",
        )
    )
    """
    The state of the webhook. Webhooks marked as active and degraded will receive events, inactive ones will not. If a webhook remains in the degraded state for 7 days, it will be marked inactive.
    """
    subscriptions: typing.List[V2WebhooksPatchResponseDataSubscriptionsItem] = (
        pydantic.Field(
            alias="subscriptions",
        )
    )
    """
    One or more events the webhook is subscribed to.
    """
    target_url: str = pydantic.Field(
        alias="target_url",
    )
    """
    URL where the webhook events will be delivered to.
    """
