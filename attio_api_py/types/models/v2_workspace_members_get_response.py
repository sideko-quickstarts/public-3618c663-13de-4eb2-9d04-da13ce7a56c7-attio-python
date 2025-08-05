import pydantic

from .v2_workspace_members_get_response_data import V2WorkspaceMembersGetResponseData


class V2WorkspaceMembersGetResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2WorkspaceMembersGetResponseData = pydantic.Field(
        alias="data",
    )
