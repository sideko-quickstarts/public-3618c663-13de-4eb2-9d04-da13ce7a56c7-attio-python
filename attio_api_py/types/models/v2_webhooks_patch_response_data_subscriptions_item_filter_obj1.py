import pydantic
import typing

from .v2_webhooks_patch_response_data_subscriptions_item_filter_obj1_and_item_obj0 import (
    V2WebhooksPatchResponseDataSubscriptionsItemFilterObj1AndItemObj0,
)
from .v2_webhooks_patch_response_data_subscriptions_item_filter_obj1_and_item_obj1 import (
    V2WebhooksPatchResponseDataSubscriptionsItemFilterObj1AndItemObj1,
)


class V2WebhooksPatchResponseDataSubscriptionsItemFilterObj1(pydantic.BaseModel):
    """
    V2WebhooksPatchResponseDataSubscriptionsItemFilterObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attr_and: typing.List[
        typing.Union[
            V2WebhooksPatchResponseDataSubscriptionsItemFilterObj1AndItemObj0,
            V2WebhooksPatchResponseDataSubscriptionsItemFilterObj1AndItemObj1,
        ]
    ] = pydantic.Field(
        alias="$and",
    )
