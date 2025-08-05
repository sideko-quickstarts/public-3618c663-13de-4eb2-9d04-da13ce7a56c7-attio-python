import pydantic


class V2ListsEntriesQueryCreateResponseDataItemId(pydantic.BaseModel):
    """
    V2ListsEntriesQueryCreateResponseDataItemId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    entry_id: str = pydantic.Field(
        alias="entry_id",
    )
    """
    A UUID identifying this entry.
    """
    list_id: str = pydantic.Field(
        alias="list_id",
    )
    """
    A UUID identifying the list this entry is in.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    A UUID identifying the workspace this entry belongs to.
    """
