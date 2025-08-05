import pydantic
import typing
import typing_extensions

from .v2_webhooks_create_body_data_subscriptions_item_filter_obj0 import (
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0,
    _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj0,
)
from .v2_webhooks_create_body_data_subscriptions_item_filter_obj1 import (
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1,
    _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj1,
)


class V2WebhooksCreateBodyDataSubscriptionsItem(typing_extensions.TypedDict):
    """
    V2WebhooksCreateBodyDataSubscriptionsItem
    """

    event_type: typing_extensions.Required[
        typing_extensions.Literal[
            "comment.created",
            "comment.deleted",
            "comment.resolved",
            "comment.unresolved",
            "list-attribute.created",
            "list-attribute.updated",
            "list-entry.created",
            "list-entry.deleted",
            "list-entry.updated",
            "list.created",
            "list.deleted",
            "list.updated",
            "note-content.updated",
            "note.created",
            "note.deleted",
            "note.updated",
            "object-attribute.created",
            "object-attribute.updated",
            "record.created",
            "record.deleted",
            "record.merged",
            "record.updated",
            "task.created",
            "task.deleted",
            "task.updated",
            "workspace-member.created",
        ]
    ]
    """
    Type of event the webhook is subscribed to.
    """

    filter: typing_extensions.Required[
        typing.Optional[
            typing.Union[
                V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0,
                V2WebhooksCreateBodyDataSubscriptionsItemFilterObj1,
            ]
        ]
    ]
    """
    Filters to determine whether the webhook event should be sent. If null, the filter always passes.
    """


class _SerializerV2WebhooksCreateBodyDataSubscriptionsItem(pydantic.BaseModel):
    """
    Serializer for V2WebhooksCreateBodyDataSubscriptionsItem handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    event_type: typing_extensions.Literal[
        "comment.created",
        "comment.deleted",
        "comment.resolved",
        "comment.unresolved",
        "list-attribute.created",
        "list-attribute.updated",
        "list-entry.created",
        "list-entry.deleted",
        "list-entry.updated",
        "list.created",
        "list.deleted",
        "list.updated",
        "note-content.updated",
        "note.created",
        "note.deleted",
        "note.updated",
        "object-attribute.created",
        "object-attribute.updated",
        "record.created",
        "record.deleted",
        "record.merged",
        "record.updated",
        "task.created",
        "task.deleted",
        "task.updated",
        "workspace-member.created",
    ] = pydantic.Field(
        alias="event_type",
    )
    filter: typing.Optional[
        typing.Union[
            _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj0,
            _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj1,
        ]
    ] = pydantic.Field(
        alias="filter",
    )
