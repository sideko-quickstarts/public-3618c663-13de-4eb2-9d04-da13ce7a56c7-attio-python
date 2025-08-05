import pydantic
import typing_extensions


class ListWorkspaceMemberAccessItem(pydantic.BaseModel):
    """
    ListWorkspaceMemberAccessItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    level: typing_extensions.Literal["full-access", "read-and-write", "read-only"] = (
        pydantic.Field(
            alias="level",
        )
    )
    """
    The level of access to the list.
    """
    workspace_member_id: str = pydantic.Field(
        alias="workspace_member_id",
    )
    """
    A UUID to identify the workspace member to grant access to.
    """
