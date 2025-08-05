import pydantic
import typing

from .v2_workspace_members_list_response_data_item import (
    V2WorkspaceMembersListResponseDataItem,
)


class V2WorkspaceMembersListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[V2WorkspaceMembersListResponseDataItem] = pydantic.Field(
        alias="data",
    )
