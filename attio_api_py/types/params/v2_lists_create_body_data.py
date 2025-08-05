import pydantic
import typing
import typing_extensions

from .v2_lists_create_body_data_workspace_member_access_item import (
    V2ListsCreateBodyDataWorkspaceMemberAccessItem,
    _SerializerV2ListsCreateBodyDataWorkspaceMemberAccessItem,
)


class V2ListsCreateBodyData(typing_extensions.TypedDict):
    """
    V2ListsCreateBodyData
    """

    api_slug: typing_extensions.Required[str]
    """
    A unique, human-readable slug to access the list through API calls. Should be formatted in snake case.
    """

    name: typing_extensions.Required[str]
    """
    The human-readable name of the list.
    """

    parent_object: typing_extensions.Required[str]
    """
    A UUID or slug to identify the allowed object type for records added to this list.
    """

    workspace_access: typing_extensions.Required[
        typing.Optional[
            typing_extensions.Literal["full-access", "read-and-write", "read-only"]
        ]
    ]
    """
    The level of access granted to all members of the workspace for this list. Pass `null` to keep the list private and only grant access to specific workspace members.
    """

    workspace_member_access: typing_extensions.Required[
        typing.List[V2ListsCreateBodyDataWorkspaceMemberAccessItem]
    ]
    """
    The level of access granted to specific workspace members for this list. Pass an empty array to grant access to no workspace members.
    """


class _SerializerV2ListsCreateBodyData(pydantic.BaseModel):
    """
    Serializer for V2ListsCreateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    api_slug: str = pydantic.Field(
        alias="api_slug",
    )
    name: str = pydantic.Field(
        alias="name",
    )
    parent_object: str = pydantic.Field(
        alias="parent_object",
    )
    workspace_access: typing.Optional[
        typing_extensions.Literal["full-access", "read-and-write", "read-only"]
    ] = pydantic.Field(
        alias="workspace_access",
    )
    workspace_member_access: typing.List[
        _SerializerV2ListsCreateBodyDataWorkspaceMemberAccessItem
    ] = pydantic.Field(
        alias="workspace_member_access",
    )
