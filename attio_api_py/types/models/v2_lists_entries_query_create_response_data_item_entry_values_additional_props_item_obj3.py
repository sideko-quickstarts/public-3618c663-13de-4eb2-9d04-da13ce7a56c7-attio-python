import pydantic
import typing
import typing_extensions

from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj3_created_by_actor import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj3CreatedByActor,
)


class V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj3(
    pydantic.BaseModel
):
    """
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj3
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
    attribute_type: typing_extensions.Literal["date"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    created_by_actor: V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj3CreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this value.
    """
    value: str = pydantic.Field(
        alias="value",
    )
    """
    A date represents a single calendar year, month and day, independent of timezone. If hours, months, seconds or timezones are provided, they will be trimmed. For example, "2023" and "2023-01" will be coerced into "2023-01-01", and "2023-01-02", "2023-01-02T13:00", "2023-01-02T14:00:00", "2023-01-02T15:00:00.000000000", and "2023-01-02T15:00:00.000000000+02:00" will all be coerced to "2023-01-02". If a timezone is provided that would result in a different calendar date in UTC, the date will be coerced to UTC and then the timezone component will be trimmed. For example, the value "2023-01-02T23:00:00-10:00" will be returned as "2023-01-03". The maximum date is "9999-12-31".
    """
