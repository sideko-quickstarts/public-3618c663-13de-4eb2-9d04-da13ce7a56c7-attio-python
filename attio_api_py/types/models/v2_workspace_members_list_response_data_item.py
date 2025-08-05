import pydantic
import typing
import typing_extensions

from .v2_workspace_members_list_response_data_item_id import (
    V2WorkspaceMembersListResponseDataItemId,
)


class V2WorkspaceMembersListResponseDataItem(pydantic.BaseModel):
    """
    V2WorkspaceMembersListResponseDataItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    access_level: typing_extensions.Literal["admin", "member", "suspended"] = (
        pydantic.Field(
            alias="access_level",
        )
    )
    """
    Whether the workspace member is suspended or not and what level of privileges they have inside the workspace. We do not delete workspace members so that you can successfully attribute past actions to suspended workspace members.
    """
    avatar_url: typing.Optional[str] = pydantic.Field(
        alias="avatar_url",
    )
    """
    A URL to the user's avatar image.
    """
    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When the workspace member was created.
    """
    email_address: str = pydantic.Field(
        alias="email_address",
    )
    """
    The user's email address.
    """
    first_name: str = pydantic.Field(
        alias="first_name",
    )
    """
    The first name of the user.
    """
    id: V2WorkspaceMembersListResponseDataItemId = pydantic.Field(
        alias="id",
    )
    last_name: str = pydantic.Field(
        alias="last_name",
    )
    """
    The last name of the user.
    """
