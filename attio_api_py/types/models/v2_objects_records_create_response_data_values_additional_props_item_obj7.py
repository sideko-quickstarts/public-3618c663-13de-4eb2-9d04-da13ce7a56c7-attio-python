import pydantic
import typing
import typing_extensions

from .v2_objects_records_create_response_data_values_additional_props_item_obj7_created_by_actor import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj7CreatedByActor,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj7_owner_actor import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj7OwnerActor,
)


class V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj7(
    pydantic.BaseModel
):
    """
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj7
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    active_from: str = pydantic.Field(
        alias="active_from",
    )
    """
    The point in time at which this value was made "active". `active_from` can be considered roughly analogous to `created_at`.
    """
    active_until: typing.Optional[str] = pydantic.Field(
        alias="active_until",
    )
    """
    The point in time at which this value was deactivated. If `null`, the value is active.
    """
    attribute_type: typing_extensions.Literal["interaction"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    created_by_actor: V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj7CreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this value.
    """
    interacted_at: str = pydantic.Field(
        alias="interacted_at",
    )
    """
    When the interaction occurred.
    """
    interaction_type: typing_extensions.Literal[
        "calendar-event", "call", "chat-thread", "email", "in-person-meeting", "meeting"
    ] = pydantic.Field(
        alias="interaction_type",
    )
    """
    The type of interaction e.g. calendar or email.
    """
    owner_actor: V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj7OwnerActor = pydantic.Field(
        alias="owner_actor",
    )
    """
    The actor that created this value.
    """
