import pydantic
import typing
import typing_extensions

from .v2_webhooks_create_response_data_subscriptions_item_filter_obj0 import (
    V2WebhooksCreateResponseDataSubscriptionsItemFilterObj0,
)
from .v2_webhooks_create_response_data_subscriptions_item_filter_obj1 import (
    V2WebhooksCreateResponseDataSubscriptionsItemFilterObj1,
)


class V2WebhooksCreateResponseDataSubscriptionsItem(pydantic.BaseModel):
    """
    V2WebhooksCreateResponseDataSubscriptionsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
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
    """
    Type of event the webhook is subscribed to.
    """
    filter: typing.Optional[
        typing.Union[
            V2WebhooksCreateResponseDataSubscriptionsItemFilterObj0,
            V2WebhooksCreateResponseDataSubscriptionsItemFilterObj1,
        ]
    ] = pydantic.Field(
        alias="filter",
    )
    """
    Filters to determine whether the webhook event should be sent. If null, the filter always passes.
    """
