import pydantic
import typing
import typing_extensions

from .v2_webhooks_patch_body_data_subscriptions_item_filter_obj0_or_item_obj0 import (
    V2WebhooksPatchBodyDataSubscriptionsItemFilterObj0OrItemObj0,
    _SerializerV2WebhooksPatchBodyDataSubscriptionsItemFilterObj0OrItemObj0,
)
from .v2_webhooks_patch_body_data_subscriptions_item_filter_obj0_or_item_obj1 import (
    V2WebhooksPatchBodyDataSubscriptionsItemFilterObj0OrItemObj1,
    _SerializerV2WebhooksPatchBodyDataSubscriptionsItemFilterObj0OrItemObj1,
)


class V2WebhooksPatchBodyDataSubscriptionsItemFilterObj0(typing_extensions.TypedDict):
    """
    V2WebhooksPatchBodyDataSubscriptionsItemFilterObj0
    """

    attr_or: typing_extensions.Required[
        typing.List[
            typing.Union[
                V2WebhooksPatchBodyDataSubscriptionsItemFilterObj0OrItemObj0,
                V2WebhooksPatchBodyDataSubscriptionsItemFilterObj0OrItemObj1,
            ]
        ]
    ]


class _SerializerV2WebhooksPatchBodyDataSubscriptionsItemFilterObj0(pydantic.BaseModel):
    """
    Serializer for V2WebhooksPatchBodyDataSubscriptionsItemFilterObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    attr_or: typing.List[
        typing.Union[
            _SerializerV2WebhooksPatchBodyDataSubscriptionsItemFilterObj0OrItemObj0,
            _SerializerV2WebhooksPatchBodyDataSubscriptionsItemFilterObj0OrItemObj1,
        ]
    ] = pydantic.Field(
        alias="$or",
    )
