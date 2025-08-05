import pydantic
import typing
import typing_extensions

from .list_created_by_actor import ListCreatedByActor
from .list_id import ListId
from .list_workspace_member_access_item import ListWorkspaceMemberAccessItem


class List(pydantic.BaseModel):
    """
    List
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    api_slug: str = pydantic.Field(
        alias="api_slug",
    )
    """
    A human-readable slug for use in URLs and responses.
    """
    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When the list was created.
    """
    created_by_actor: ListCreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor which created this list.
    """
    id: ListId = pydantic.Field(
        alias="id",
    )
    name: str = pydantic.Field(
        alias="name",
    )
    """
    The name of the list, as viewed in the UI.
    """
    parent_object: typing.List[str] = pydantic.Field(
        alias="parent_object",
    )
    """
    A UUID or slug to identify the allowed object type for records added to this list. All new Lists are expected to have exactly one parent object. However, some legacy lists may have multiple allowed parents so the return type of this field is an array.
    """
    workspace_access: typing.Optional[
        typing_extensions.Literal["full-access", "read-and-write", "read-only"]
    ] = pydantic.Field(
        alias="workspace_access",
    )
    """
    The level of access granted to all members of the workspace for this list. `null` values represent a private list that only grants access to specific workspace members via the `workspace_member_access` property.
    """
    workspace_member_access: typing.List[ListWorkspaceMemberAccessItem] = (
        pydantic.Field(
            alias="workspace_member_access",
        )
    )
    """
    The level of access granted to specific workspace members for this list. An empty array represents a list that has granted access to no workspace members.
    """
