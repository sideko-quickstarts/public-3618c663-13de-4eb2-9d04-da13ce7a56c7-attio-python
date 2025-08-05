import pydantic
import typing
import typing_extensions


class V2TasksCreateBodyDataAssigneesItemObj1(typing_extensions.TypedDict, total=False):
    """
    V2TasksCreateBodyDataAssigneesItemObj1
    """

    workspace_member_email_address: typing_extensions.Required[str]
    """
    Workspace member actors can be referenced by email address as well as actor ID.
    """


class _SerializerV2TasksCreateBodyDataAssigneesItemObj1(pydantic.BaseModel):
    """
    Serializer for V2TasksCreateBodyDataAssigneesItemObj1 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    workspace_member_email_address: str = pydantic.Field(
        alias="workspace_member_email_address",
    )
