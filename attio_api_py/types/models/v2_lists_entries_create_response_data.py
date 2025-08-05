import pydantic

from .v2_lists_entries_create_response_data_entry_values import (
    V2ListsEntriesCreateResponseDataEntryValues,
)
from .v2_lists_entries_create_response_data_id import V2ListsEntriesCreateResponseDataId


class V2ListsEntriesCreateResponseData(pydantic.BaseModel):
    """
    V2ListsEntriesCreateResponseData
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When this entry was created.
    """
    entry_values: V2ListsEntriesCreateResponseDataEntryValues = pydantic.Field(
        alias="entry_values",
    )
    """
    A list of attribute values for the list entry (not attribute values for its parent record).
    """
    id: V2ListsEntriesCreateResponseDataId = pydantic.Field(
        alias="id",
    )
    parent_object: str = pydantic.Field(
        alias="parent_object",
    )
    """
    A UUID or slug identifying the object that the parent record belongs to.
    """
    parent_record_id: str = pydantic.Field(
        alias="parent_record_id",
    )
    """
    A UUID identifying the record that is parent of the list entry.
    """
