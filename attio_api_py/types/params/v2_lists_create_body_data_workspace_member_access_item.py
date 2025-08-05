import pydantic
import typing_extensions


class V2ListsCreateBodyDataWorkspaceMemberAccessItem(typing_extensions.TypedDict):
    """
    V2ListsCreateBodyDataWorkspaceMemberAccessItem
    """

    level: typing_extensions.Required[
        typing_extensions.Literal["full-access", "read-and-write", "read-only"]
    ]
    """
    The level of access to the list.
    """

    workspace_member_id: typing_extensions.Required[str]
    """
    A UUID to identify the workspace member to grant access to.
    """


class _SerializerV2ListsCreateBodyDataWorkspaceMemberAccessItem(pydantic.BaseModel):
    """
    Serializer for V2ListsCreateBodyDataWorkspaceMemberAccessItem handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    level: typing_extensions.Literal["full-access", "read-and-write", "read-only"] = (
        pydantic.Field(
            alias="level",
        )
    )
    workspace_member_id: str = pydantic.Field(
        alias="workspace_member_id",
    )
