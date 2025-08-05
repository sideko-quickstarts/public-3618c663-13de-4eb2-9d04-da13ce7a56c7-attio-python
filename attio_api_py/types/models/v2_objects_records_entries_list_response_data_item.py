import pydantic


class V2ObjectsRecordsEntriesListResponseDataItem(pydantic.BaseModel):
    """
    V2ObjectsRecordsEntriesListResponseDataItem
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
    entry_id: str = pydantic.Field(
        alias="entry_id",
    )
    """
    A UUID identifying this entry on the list.
    """
    list_api_slug: str = pydantic.Field(
        alias="list_api_slug",
    )
    """
    A human-readable slug for the list for use in URLs and responses.
    """
    list_id: str = pydantic.Field(
        alias="list_id",
    )
    """
    A UUID identifying the list that this record is in.
    """
