import pydantic


class V2WorkspaceMembersListResponseDataItemId(pydantic.BaseModel):
    """
    V2WorkspaceMembersListResponseDataItemId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace the workspace member belongs to.
    """
    workspace_member_id: str = pydantic.Field(
        alias="workspace_member_id",
    )
    """
    The ID of the workspace member.
    """
