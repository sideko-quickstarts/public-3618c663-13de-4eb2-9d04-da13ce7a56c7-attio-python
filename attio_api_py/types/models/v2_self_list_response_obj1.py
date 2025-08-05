import pydantic
import typing
import typing_extensions


class V2SelfListResponseObj1(pydantic.BaseModel):
    """
    V2SelfListResponseObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    active: bool = pydantic.Field(
        alias="active",
    )
    """
    Whether the token is currently active and usable.
    """
    aud: str = pydantic.Field(
        alias="aud",
    )
    """
    The intended audience for this token, for Bearer tokens this is the same as the client_id.
    """
    authorized_by_workspace_member_id: typing.Optional[str] = pydantic.Field(
        alias="authorized_by_workspace_member_id",
    )
    """
    The ID of the workspace member who authorised this token initially, if known
    """
    client_id: str = pydantic.Field(
        alias="client_id",
    )
    """
    The app ID of the OAuth application that requested this token
    """
    exp: typing.Optional[float] = pydantic.Field(
        alias="exp",
    )
    """
    The time at which this token will expire, if set, as a number of seconds since January 1 1970 UTC.
    """
    iat: float = pydantic.Field(
        alias="iat",
    )
    """
    The time at which this token was issued, as a number of seconds since January 1 1970 UTC.
    """
    iss: typing_extensions.Literal["attio.com"] = pydantic.Field(
        alias="iss",
    )
    """
    The issuer of the token. Always attio.com
    """
    scope: str = pydantic.Field(
        alias="scope",
    )
    """
    A space-separated list of scopes associated with this token
    """
    sub: str = pydantic.Field(
        alias="sub",
    )
    """
    Since Bearer tokens grant Workspace-level permissions, this property contains the workspace_id.
    """
    token_type: typing_extensions.Literal["Bearer"] = pydantic.Field(
        alias="token_type",
    )
    """
    The type of token, always Bearer for tokens acquired via the OAuth 2.0 flow.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace the token is scoped to.
    """
    workspace_logo_url: typing.Optional[str] = pydantic.Field(
        alias="workspace_logo_url",
    )
    """
    The logo URL of the workspace the token is scoped to.
    """
    workspace_name: str = pydantic.Field(
        alias="workspace_name",
    )
    """
    The name of the workspace the token is scoped to.
    """
    workspace_slug: str = pydantic.Field(
        alias="workspace_slug",
    )
    """
    The slug of the workspace the token is scoped to.
    """
