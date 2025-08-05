import pydantic
import typing

from .v2_webhooks_get_response_data_subscriptions_item_filter_obj1_and_item_obj0 import (
    V2WebhooksGetResponseDataSubscriptionsItemFilterObj1AndItemObj0,
)
from .v2_webhooks_get_response_data_subscriptions_item_filter_obj1_and_item_obj1 import (
    V2WebhooksGetResponseDataSubscriptionsItemFilterObj1AndItemObj1,
)


class V2WebhooksGetResponseDataSubscriptionsItemFilterObj1(pydantic.BaseModel):
    """
    V2WebhooksGetResponseDataSubscriptionsItemFilterObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attr_and: typing.List[
        typing.Union[
            V2WebhooksGetResponseDataSubscriptionsItemFilterObj1AndItemObj0,
            V2WebhooksGetResponseDataSubscriptionsItemFilterObj1AndItemObj1,
        ]
    ] = pydantic.Field(
        alias="$and",
    )
