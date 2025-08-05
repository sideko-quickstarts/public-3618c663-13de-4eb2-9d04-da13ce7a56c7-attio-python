import pydantic
import typing

from .v2_webhooks_get_response_data_subscriptions_item_filter_obj0_or_item_obj0 import (
    V2WebhooksGetResponseDataSubscriptionsItemFilterObj0OrItemObj0,
)
from .v2_webhooks_get_response_data_subscriptions_item_filter_obj0_or_item_obj1 import (
    V2WebhooksGetResponseDataSubscriptionsItemFilterObj0OrItemObj1,
)


class V2WebhooksGetResponseDataSubscriptionsItemFilterObj0(pydantic.BaseModel):
    """
    V2WebhooksGetResponseDataSubscriptionsItemFilterObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attr_or: typing.List[
        typing.Union[
            V2WebhooksGetResponseDataSubscriptionsItemFilterObj0OrItemObj0,
            V2WebhooksGetResponseDataSubscriptionsItemFilterObj0OrItemObj1,
        ]
    ] = pydantic.Field(
        alias="$or",
    )
