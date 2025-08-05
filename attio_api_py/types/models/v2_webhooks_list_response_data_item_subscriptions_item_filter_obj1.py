import pydantic
import typing

from .v2_webhooks_list_response_data_item_subscriptions_item_filter_obj1_and_item_obj0 import (
    V2WebhooksListResponseDataItemSubscriptionsItemFilterObj1AndItemObj0,
)
from .v2_webhooks_list_response_data_item_subscriptions_item_filter_obj1_and_item_obj1 import (
    V2WebhooksListResponseDataItemSubscriptionsItemFilterObj1AndItemObj1,
)


class V2WebhooksListResponseDataItemSubscriptionsItemFilterObj1(pydantic.BaseModel):
    """
    V2WebhooksListResponseDataItemSubscriptionsItemFilterObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attr_and: typing.List[
        typing.Union[
            V2WebhooksListResponseDataItemSubscriptionsItemFilterObj1AndItemObj0,
            V2WebhooksListResponseDataItemSubscriptionsItemFilterObj1AndItemObj1,
        ]
    ] = pydantic.Field(
        alias="$and",
    )
