import pydantic
import typing
import typing_extensions

from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj16_created_by_actor import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj16CreatedByActor,
)


class V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj16(
    pydantic.BaseModel
):
    """
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj16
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
    attribute_type: typing_extensions.Literal["timestamp"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    created_by_actor: V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj16CreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this value.
    """
    value: str = pydantic.Field(
        alias="value",
    )
    """
    A timestamp value represents a single, universal moment in time using an ISO 8601 formatted string. This means that a timestamp consists of a date, a time (with nanosecond precision), and a time zone. Attio will coerce timestamps which do not provide full nanosecond precision and UTC is assumed if no time zone is provided. For example, "2023", "2023-01", "2023-01-02", "2023-01-02T13:00", "2023-01-02T13:00:00", and "2023-01-02T13:00:00.000000000" will all be coerced to "2023-01-02T13:00:00.000000000Z". Timestamps are always returned in UTC. For example, writing a timestamp value using the string "2023-01-02T13:00:00.000000000+02:00" will result in the value "2023-01-02T11:00:00.000000000Z" being returned. The maximum date is "9999-12-31T23:59:59.999999999Z".
    """
