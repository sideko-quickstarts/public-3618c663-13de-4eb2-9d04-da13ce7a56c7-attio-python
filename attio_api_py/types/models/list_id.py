import pydantic


class ListId(pydantic.BaseModel):
    """
    ListId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    list_id: str = pydantic.Field(
        alias="list_id",
    )
    """
    A UUID to identify this list.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    A UUID to identify the workspace this list belongs to.
    """
