import pydantic
import typing
import typing_extensions

from .v2_webhooks_create_body_data_subscriptions_item_filter_obj0_or_item_obj0 import (
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj0,
    _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj0,
)
from .v2_webhooks_create_body_data_subscriptions_item_filter_obj0_or_item_obj1 import (
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj1,
    _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj1,
)


class V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0(typing_extensions.TypedDict):
    """
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0
    """

    attr_or: typing_extensions.Required[
        typing.List[
            typing.Union[
                V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj0,
                V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj1,
            ]
        ]
    ]


class _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj0(
    pydantic.BaseModel
):
    """
    Serializer for V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    attr_or: typing.List[
        typing.Union[
            _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj0,
            _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj1,
        ]
    ] = pydantic.Field(
        alias="$or",
    )
