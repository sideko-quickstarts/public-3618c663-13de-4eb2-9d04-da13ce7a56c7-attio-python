import pydantic
import typing
import typing_extensions

from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj5_created_by_actor import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj5CreatedByActor,
)


class V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj5(
    pydantic.BaseModel
):
    """
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj5
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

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
    attribute_type: typing_extensions.Literal["email-address"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    created_by_actor: V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj5CreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this value.
    """
    email_address: str = pydantic.Field(
        alias="email_address",
    )
    email_domain: str = pydantic.Field(
        alias="email_domain",
    )
    email_local_specifier: str = pydantic.Field(
        alias="email_local_specifier",
    )
    email_root_domain: str = pydantic.Field(
        alias="email_root_domain",
    )
    original_email_address: str = pydantic.Field(
        alias="original_email_address",
    )
