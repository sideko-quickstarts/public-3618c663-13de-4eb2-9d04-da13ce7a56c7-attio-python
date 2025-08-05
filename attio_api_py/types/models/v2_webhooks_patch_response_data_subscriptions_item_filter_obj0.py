import pydantic
import typing

from .v2_webhooks_patch_response_data_subscriptions_item_filter_obj0_or_item_obj0 import (
    V2WebhooksPatchResponseDataSubscriptionsItemFilterObj0OrItemObj0,
)
from .v2_webhooks_patch_response_data_subscriptions_item_filter_obj0_or_item_obj1 import (
    V2WebhooksPatchResponseDataSubscriptionsItemFilterObj0OrItemObj1,
)


class V2WebhooksPatchResponseDataSubscriptionsItemFilterObj0(pydantic.BaseModel):
    """
    V2WebhooksPatchResponseDataSubscriptionsItemFilterObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attr_or: typing.List[
        typing.Union[
            V2WebhooksPatchResponseDataSubscriptionsItemFilterObj0OrItemObj0,
            V2WebhooksPatchResponseDataSubscriptionsItemFilterObj0OrItemObj1,
        ]
    ] = pydantic.Field(
        alias="$or",
    )
