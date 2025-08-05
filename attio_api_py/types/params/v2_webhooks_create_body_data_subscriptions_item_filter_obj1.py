import pydantic
import typing
import typing_extensions

from .v2_webhooks_create_body_data_subscriptions_item_filter_obj1_and_item_obj0 import (
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1AndItemObj0,
    _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj1AndItemObj0,
)
from .v2_webhooks_create_body_data_subscriptions_item_filter_obj1_and_item_obj1 import (
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1AndItemObj1,
    _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj1AndItemObj1,
)


class V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1(typing_extensions.TypedDict):
    """
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1
    """

    attr_and: typing_extensions.Required[
        typing.List[
            typing.Union[
                V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1AndItemObj0,
                V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1AndItemObj1,
            ]
        ]
    ]


class _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj1(
    pydantic.BaseModel
):
    """
    Serializer for V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    attr_and: typing.List[
        typing.Union[
            _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj1AndItemObj0,
            _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj1AndItemObj1,
        ]
    ] = pydantic.Field(
        alias="$and",
    )
