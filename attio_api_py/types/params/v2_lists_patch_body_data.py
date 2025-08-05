import pydantic
import typing
import typing_extensions

from .v2_lists_patch_body_data_workspace_member_access_item import (
    V2ListsPatchBodyDataWorkspaceMemberAccessItem,
    _SerializerV2ListsPatchBodyDataWorkspaceMemberAccessItem,
)


class V2ListsPatchBodyData(typing_extensions.TypedDict):
    """
    V2ListsPatchBodyData
    """

    api_slug: typing_extensions.NotRequired[str]
    """
    A unique, human-readable slug to access the list through API calls. Should be formatted in snake case.
    """

    name: typing_extensions.NotRequired[str]
    """
    The human-readable name of the list.
    """

    workspace_access: typing_extensions.NotRequired[
        typing.Optional[
            typing_extensions.Literal["full-access", "read-and-write", "read-only"]
        ]
    ]
    """
    The level of access granted to all members of the workspace for this list. Pass `null` to keep the list private and only grant access to specific workspace members.
    """

    workspace_member_access: typing_extensions.NotRequired[
        typing.List[V2ListsPatchBodyDataWorkspaceMemberAccessItem]
    ]
    """
    The level of access granted to specific workspace members for this list. Pass an empty array to grant access to no workspace members.
    """


class _SerializerV2ListsPatchBodyData(pydantic.BaseModel):
    """
    Serializer for V2ListsPatchBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    api_slug: typing.Optional[str] = pydantic.Field(alias="api_slug", default=None)
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    workspace_access: typing.Optional[
        typing_extensions.Literal["full-access", "read-and-write", "read-only"]
    ] = pydantic.Field(alias="workspace_access", default=None)
    workspace_member_access: typing.Optional[
        typing.List[_SerializerV2ListsPatchBodyDataWorkspaceMemberAccessItem]
    ] = pydantic.Field(alias="workspace_member_access", default=None)
