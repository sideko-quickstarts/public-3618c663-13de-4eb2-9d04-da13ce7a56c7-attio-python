import pydantic
import typing
import typing_extensions


class V2ListsEntriesUpdateBodyData(typing_extensions.TypedDict):
    """
    V2ListsEntriesUpdateBodyData
    """

    entry_values: typing_extensions.Required[typing.Dict[str, typing.Any]]
    """
    An object with an attribute `api_slug` or `attribute_id` as the key, and a single value (for single-select attributes), or an array of values (for single or multi-select attributes) as the values. For complete documentation on values for all attribute types, please see our [attribute type docs](/docs/attribute-types).
    """

    parent_object: typing_extensions.Required[str]
    """
    A UUID or slug identifying the object that the added parent record belongs to.
    """

    parent_record_id: typing_extensions.Required[str]
    """
    A UUID identifying the record you want to add to the list. The record will become the 'parent' of the created list entry.
    """


class _SerializerV2ListsEntriesUpdateBodyData(pydantic.BaseModel):
    """
    Serializer for V2ListsEntriesUpdateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    entry_values: typing.Dict[str, typing.Any] = pydantic.Field(
        alias="entry_values",
    )
    parent_object: str = pydantic.Field(
        alias="parent_object",
    )
    parent_record_id: str = pydantic.Field(
        alias="parent_record_id",
    )
