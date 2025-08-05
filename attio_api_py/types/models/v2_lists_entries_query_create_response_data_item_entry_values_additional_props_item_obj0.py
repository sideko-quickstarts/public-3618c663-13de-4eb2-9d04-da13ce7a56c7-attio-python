import pydantic
import typing
import typing_extensions

from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj0_created_by_actor import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj0CreatedByActor,
)


class V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj0(
    pydantic.BaseModel
):
    """
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj0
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
    attribute_type: typing_extensions.Literal["actor-reference"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    created_by_actor: V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj0CreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this value.
    """
    referenced_actor_id: typing.Optional[str] = pydantic.Field(
        alias="referenced_actor_id",
    )
    """
    The ID of the referenced actor.
    """
    referenced_actor_type: typing_extensions.Literal[
        "api-token", "app", "system", "workspace-member"
    ] = pydantic.Field(
        alias="referenced_actor_type",
    )
    """
    The type of the referenced actor. [Read more information on actor types here](/docs/actors).
    """
