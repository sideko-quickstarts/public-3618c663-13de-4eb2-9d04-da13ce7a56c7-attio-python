import pydantic

from .v2_lists_entries_update1_response_data_entry_values import (
    V2ListsEntriesUpdate1ResponseDataEntryValues,
)
from .v2_lists_entries_update1_response_data_id import (
    V2ListsEntriesUpdate1ResponseDataId,
)


class V2ListsEntriesUpdate1ResponseData(pydantic.BaseModel):
    """
    V2ListsEntriesUpdate1ResponseData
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
    entry_values: V2ListsEntriesUpdate1ResponseDataEntryValues = pydantic.Field(
        alias="entry_values",
    )
    """
    A list of attribute values for the list entry (not attribute values for its parent record).
    """
    id: V2ListsEntriesUpdate1ResponseDataId = pydantic.Field(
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
